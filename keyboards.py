from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

subjects = [
    "Математика",
    "Русский язык",
    "Физика",
    "Химия",
    "Информатика",
    "Биология",
    "История",
    "Обществознание",
    "Литература",
    "Английский язык",
]


def get_subjects_keyboard():
    keyboard = []
    for i in range(0, len(subjects), 2):
        row = []
        if i < len(subjects):
            row.append(KeyboardButton(text=subjects[i]))
        if i + 1 < len(subjects):
            row.append(KeyboardButton(text=subjects[i + 1]))
        keyboard.append(row)
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)
