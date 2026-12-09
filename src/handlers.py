from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import F, Router

from src.keyboards import keyboard_main, inline

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет. {message.from_user.full_name}\n",
        reply_markup=keyboard_main
    
    )
    print(f"Написал пользователь {message.from_user.first_name}, его ID: {message.from_user.id}, его ник: {message.from_user.username}")
          

# @router.message(Command('help'))
# async def cmd_help(message: Message):
#     await message.answer(
#         '/start - приветствие\n'
#         '/help - список команд',
#         reply_markup=inline,
#     )

# @router.message(F.text.lower()=='пока')
# async def cmd_bye(message: Message):
#     await message.answer(
#         "пока👋🏻"
#     )
# @router.message(Command('about'))
# async def cmd_about(message: Message):
#     await message.answer(
#         "Я Optimus Prime! Меня создала Айзирек."
#     )

@router.message(Command('docs'))
async def cmd_docs(message:Message):
    await message.answer("Choose language",
        reply_markup=inline,
    )

# @router.message(F.text =='Каталог')
# async def cmd_catalog(message: Message):
#     await message.answer("Наш каталог к сожалению пустой")


# @router.callback_query(F.data == 'quiz_start')
# async def quiz_start(callback: CallbackQuery):
#     await callback.answer("Начинаем игру!", show_alert=True)
#     await callback.message.answer('Do you speak English?')



@router.message(F.text == 'Python')
async def info_python(message: Message):
    await message.answer("Python — это высокоуровневый язык программирования общего назначения. Он был создан Гвидо ван Россумом и выпущен в 1991 году.")

@router.message(F.text == 'Java')
async def info_java(message: Message):
    await message.answer("Java — это популярный высокоуровневый язык программирования, созданный Джеймсом Гослингом (James Gosling) в компании Sun Microsystems. Он был официально выпущен в 1995 году. Сегодня Java широко используется в разработке программного обеспечения благодаря своей надёжности, безопасности и возможности работать на разных операционных системах.")

@router.message(F.text =='JavaScript')
async def info_javascriptz(message: Message):
    await message.answer("JavaScript — это популярный высокоуровневый язык программирования, созданный Бренданом Айком (Brendan Eich) в 1995 году. JavaScript позволяет создавать динамические и интерактивные веб-сайты")

@router.message()
async def echo(message: Message):
    await message.answer(f"Ты написал: {message.text}")
