from typing import Any, Sequence, cast

from api.utils import http_error
from api.db import async_engine

from api.log import logger


from sqlalchemy.dialects.postgresql import insert

from funcy import project  # type: ignore

from api.base_model import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import status
from sqlalchemy import select, Select, func
from sqlalchemy.orm import selectinload


class BaseRepository[T: BaseModel]:
    model: type[T]

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_or_none(
        self, id: str | int, model: type[T] | None = None
    ) -> T | None:
        return await self.session.get(model or self.model, id)

    async def get(self, id: int | str, model: type[T] | None = None) -> T | BaseModel:
        assert id
        model = model or self.model
        obj = await self.get_or_none(id, model)
        if not obj:
            http_error(
                f"Record not found in {model.__tablename__} - {id} ",
                status_code=status.HTTP_404_NOT_FOUND,
                input=id,
                type="database",
            )
        return obj

    async def select_one_or_none(self, query: Select[Any]) -> T | None:
        obj = await self.session.execute(query)
        return obj.scalar_one_or_none()

    async def select_one(self, query: Select[Any]) -> T:
        obj = await self.select_one_or_none(query)
        if not obj:
            logger.error(
                f"Record not found",
                query=query.compile(
                    async_engine, compile_kwargs={"literal_binds": True}
                ),
            )
            http_error(
                "Record not found",
                status_code=status.HTTP_404_NOT_FOUND,
                type="database",
            )
        return obj

    async def get_by_field_or_none(
        self, fld: str, value, model: type[T] | None = None
    ) -> T | None:
        assert fld
        model = model or self.model
        stmt = cast(Select[Any], select(model).where(getattr(model, fld) == value))
        return await self.select_one_or_none(stmt)

    async def get_list(
        self,
        filters: dict | None = None,
        order_by: Sequence | None = None,
        offset: int = 0,
        limit: int | None = None,
        model: type[T] | None = None,
    ) -> list[T]:
        """
        Получение списка объектов с опциональными фильтрами и сортировкой.
        """
        model = model or self.model
        query = select(model)

        if filters:
            for field, value in filters.items():
                query = query.where(getattr(model, field) == value)

        if order_by:
            query = query.order_by(*order_by)
        if offset:
            query = query.offset(offset)
        if limit:
            query = query.limit(limit)

        result = await self.session.execute(query)
        return cast(list[T], result.scalars().all())

    async def update(
        self, id: int, data: dict[Any, Any], model: type[T] | None = None
    ) -> T | BaseModel:
        model = model or self.model
        obj = await self.get(id, model=model)
        for k, v in data.items():
            setattr(obj, k, v)
        await self.session.flush()
        return obj

    async def delete(self, id: int, model: type[T] | None = None) -> None:
        model = model or self.model
        obj = await self.get(id, model=model)
        await self.session.delete(obj)

    async def get_by_field(self, fld: str, value, model: type[T] | None = None) -> T:
        assert fld
        model = model or self.model
        return await self.select_one(select(model).where(getattr(model, fld) == value))

    async def upsert(self, keys: dict, values: dict, model: type[T] | None = None) -> T:
        model = model or self.model
        values = project(values, model.model_fields.keys() - keys.keys())
        obj = await self.session.execute(
            insert(model)
            .values(**keys, **values)
            .on_conflict_do_update(index_elements=list(keys.keys()), set_=values)
            .returning(model)
        )
        return obj.scalar_one()

    async def get_next_sequential_number(
        self, filter_clause=None, field_name: str = "number"
    ) -> int:
        """
        Get the next sequential number for a field
        """
        query = select(func.max(getattr(self.model, field_name)))
        if filter_clause is not None:
            query = query.where(filter_clause)

        result = await self.session.execute(query)
        max_number = result.scalar_one_or_none()
        return (max_number or 0) + 1

    async def load_relations(self, obj: T, *fields: Any) -> T:
        """
        Load object relations and nested relations.
        """
        model: type[T] = type(obj)
        load_options: list[Any] = []

        for fld_group in fields:
            if not isinstance(fld_group, list):
                fld_group = [fld_group]

            load = None
            for fld in fld_group:
                load = load.selectinload(fld) if load else selectinload(fld)

            load_options.append(load)

        stmt = (
            select(model)
            .options(*load_options)
            .filter_by(id=obj.id)
            .execution_options(populate_existing=True)
        )

        res = await self.session.execute(stmt)
        return res.scalar_one()

    async def create(self, **kwargs) -> T:
        obj = self.model(**kwargs)
        self.session.add(obj)
        await self.session.flush()
        return obj
