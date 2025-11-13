import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from .settings import settings
from .keyboards import get_subjects_keyboard, subjects
from .client import APIClient


# Включаем логирование, чтобы не пропустить важные сообщения
logging.basicConfig(level=logging.INFO)
# Объект бота
bot = Bot(token=settings.TG_TOKEN)
# Клиент
api_client = APIClient(settings.API_BASE_URL)
# Диспетчер
dp = Dispatcher()


# Состояния для FSM
class RegistrationStates(StatesGroup):
    waiting_for_first_name = State()
    waiting_for_last_name = State()


class ScoreEntryStates(StatesGroup):
    waiting_for_subject = State()
    waiting_for_score = State()


# Хэндлер на команду /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    welcome_text = (
        "Добро пожаловать в сервис учета баллов ЕГЭ!\n\n"
        "Доступные команды:\n"
        "/register - Зарегистрироваться\n"
        "/enter_scores - Ввести баллы\n"
        "/view_scores - Посмотреть баллы\n\n"
        "Выберите действие:"
    )
    await message.answer(welcome_text)


# Хэндлер на команду /register
@dp.message(Command("register"))
async def cmd_register(message: types.Message, state: FSMContext):
    await message.answer("Введите ваше имя:")
    await state.set_state(RegistrationStates.waiting_for_first_name)


@dp.message(RegistrationStates.waiting_for_first_name)
async def process_first_name(message: types.Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await message.answer("Введите вашу фамилию:")
    await state.set_state(RegistrationStates.waiting_for_last_name)


@dp.message(RegistrationStates.waiting_for_last_name)
async def process_last_name(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    first_name = user_data["first_name"]
    last_name = message.text

    try:
        # Отправляем данные в API
        result = await api_client.register_student(first_name, last_name)

        if "id" in result:
            await message.answer(
                f"Регистрация завершена!\n"
                f"Студент: {first_name} {last_name}\n"
                f"Теперь можно вводить баллы ЕГЭ."
            )
        else:
            await message.answer("Ошибка при регистрации")

    except Exception as e:
        logging.error(f"Registration error: {e}")
        await message.answer("Ошибка соединения с сервером")

    await state.clear()


# Хэндлер на команду /enter_scores
@dp.message(Command("enter_scores"))
async def cmd_enter_scores(message: types.Message, state: FSMContext):
    await message.answer("Выберите предмет для ввода баллов:", reply_markup=get_subjects_keyboard())
    await state.set_state(ScoreEntryStates.waiting_for_subject)


@dp.message(ScoreEntryStates.waiting_for_subject)
async def process_subject(message: types.Message, state: FSMContext):
    if message.text not in subjects:
        await message.answer("Выберите предмет из списка:")
        return

    await state.update_data(subject=message.text)
    await message.answer(
        f"Введите балл по предмету {message.text}:",
        reply_markup=types.ReplyKeyboardRemove(),
    )
    await state.set_state(ScoreEntryStates.waiting_for_score)


@dp.message(ScoreEntryStates.waiting_for_score)
async def process_score(message: types.Message, state: FSMContext):
    try:
        score = int(message.text)
        if score < 0 or score > 100:
            await message.answer("Балл должен быть от 0 до 100. Введите корректный балл:")
            return
    except ValueError:
        await message.answer("Введите число от 0 до 100:")
        return

    user_data = await state.get_data()
    subject = user_data["subject"]

    # В реальном приложении здесь нужно получить student_id пользователя
    student_id = 1  # Заглушка

    try:
        result = await api_client.add_score(student_id, subject, score)

        if "id" in result:
            await message.answer(f"Балл сохранен!\nПредмет: {subject}\nБалл: {score}")
        else:
            await message.answer("Ошибка при сохранении балла. Попробуйте позже.")

    except Exception as e:
        logging.error(f"Score save error: {e}")
        await message.answer("Ошибка соединения с сервером. Попробуйте позже.")

    await state.clear()


# Хэндлер на команду /view_scores
@dp.message(Command("view_scores"))
async def cmd_view_scores(message: types.Message):
    # В реальном приложении здесь нужно получить student_id пользователя
    student_id = 1  # Заглушка

    try:
        result = await api_client.get_scores(student_id)

        if "scores" in result and result["scores"]:
            scores_text = "Ваши баллы ЕГЭ:\n\n"
            for score_item in result["scores"]:
                scores_text += f"{score_item['subject']}: {score_item['score']} баллов\n"

            total = sum(score_item["score"] for score_item in result["scores"])
            scores_text += f"\nСумма баллов: {total}"

            await message.answer(scores_text)
        else:
            await message.answer(
                "У вас пока нет сохраненных баллов. Используйте /enter_scores для добавления."
            )

    except Exception as e:
        logging.error(f"Get scores error: {e}")
        await message.answer("Ошибка загрузки баллов")


# Запуск процесса поллинга новых апдейтов
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
