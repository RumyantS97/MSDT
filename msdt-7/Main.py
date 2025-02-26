import asyncio
import datetime
import logging
import sys
from datetime import datetime

import config as cfg
import menu
import Inline_menu as imenu
import Exc_list as exc
import database_work as dbw

from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.types import ReplyKeyboardRemove
from aiogram import F

# Токен бота
token = cfg.bot_token
bot = Bot(token, parse_mode=ParseMode.MARKDOWN)
dp = Dispatcher()
exc_id = 0


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    dbw.adding_user(message.from_user.id)
    await message.answer(f"*Добрый день, {message.from_user.full_name}!*\nЭто бот с экскурсиями по Самаре.\n"
                         f"Здесь вы можете выбрать понравившуюся вам экскурсию и узнать ее стоимость",
                         reply_markup=menu.menu, parse_mode="Markdown")


@dp.message()
async def bot_msg(message: Message):
    # ----Меню выбора----
    if message.text == 'Выбор экскурсии:':
        await message.answer(
            "Помните! Экскурсии покупаются на определенное время, так что будьте уверены что сможете на нее успеть.",
            reply_markup=ReplyKeyboardRemove())
        await message.answer(
            "На данный момент в боте предоставлены пять разных экскурсий. Вы можете выбрать любую подходящую вам:",
            reply_markup=imenu.categories)
    # ----Кнопка поддержки----
    elif message.text == 'Поддержка':
        await message.answer("Если у вас возникли какие-то проблемы при пользовании нашим ботом или "
                             "у вас есть пожелания  по его улучшению.\n Вы можете связаться с "
                             "нами по этому контакту @CheuChun", reply_markup=menu.menu)
    # ----Просмотр купленных экскурсий----
    elif message.text == 'Мои экскурсии':
        await message.answer('Вот список купленных вами экскурсий:', reply_markup=menu.exc_check(message.from_user.id))

    # ----Возврат в меню со страницы экскурсий----
    elif message.text == 'Назад':
        await message.answer(f"*Добрый день, {message.from_user.full_name}!*\nЭто бот с экскурсиями по "
                             f"Самаре.\n"
                             f"Здесь вы можете выбрать понравившуюся вам экскурсию и узнать ее стоимость",
                             reply_markup=menu.menu, parse_mode="Markdown")
        await bot.delete_message(chat_id=message.from_user.id, message_id=message.message_id)
        await bot.delete_message(chat_id=message.from_user.id, message_id=message.message_id - 1)
    # ----Обработка успешной оплаты----
    elif message.content_type == types.ContentType.SUCCESSFUL_PAYMENT:
        dbw.adding_buyer(message.from_user.id, exc_id)
        await bot.send_message(chat_id=message.chat.id,
                               text='*Оплата прошла успешно.*\n\nКупленные экскурсии вы можете посмотреть в разделе '
                                    '"Мои экскурсии"',
                               reply_markup=menu.menu, parse_mode='MARKDOWN')


@dp.callback_query(F.data == 'choose_exc')
async def retun_to_start(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer('На данный момент в боте предоставлены пять разных экскурсий.\nВы можете выбрать '
                                  'любую подходящую вам:', reply_markup=imenu.categories)
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'start')
async def retun_to_start(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(f"*Добрый день, {callback.from_user.full_name}!*\nЭто бот с экскурсиями по "
                                  f"Самаре.\n"
                                  f"Здесь вы можете выбрать понравившуюся вам экскурсию и узнать ее стоимость",
                                  reply_markup=menu.menu, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'back')
async def retun_to_start(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer("На данный момент в боте предоставлены пять разных экскурсий:",
                                  reply_markup=imenu.categories)
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'exc1')
async def retun_to_start(callback: types.CallbackQuery):
    file_path = './Excursions/bars.jpg'
    global exc_id
    exc_id = 1
    await callback.answer()
    await callback.message.answer_photo(photo=types.FSInputFile(file_path),
                                        caption=exc.exc_captions[0],
                                        reply_markup=imenu.excursions, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'exc2')
async def retun_to_start(callback: types.CallbackQuery):
    file_path = './Excursions/piter.jpg'
    global exc_id
    exc_id = 2
    await callback.answer()
    await callback.message.answer_photo(photo=types.FSInputFile(file_path),
                                        caption=exc.exc_captions[1],
                                        reply_markup=imenu.excursions, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'exc3')
async def retun_to_start(callback: types.CallbackQuery):
    file_path = './Excursions/naba.jpg'
    global exc_id
    exc_id = 3
    await callback.answer()
    await callback.message.answer_photo(photo=types.FSInputFile(file_path),
                                        caption=exc.exc_captions[2],
                                        reply_markup=imenu.excursions, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'exc4')
async def retun_to_start(callback: types.CallbackQuery):
    file_path = './Excursions/green.jpg'
    global exc_id
    exc_id = 4
    await callback.answer()
    await callback.message.answer_photo(photo=types.FSInputFile(file_path),
                                        caption=exc.exc_captions[3],
                                        reply_markup=imenu.excursions, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'exc5')
async def retun_to_start(callback: types.CallbackQuery):
    file_path = './Excursions/famous.jpg'
    global exc_id
    exc_id = 5
    await callback.answer()
    await callback.message.answer_photo(photo=types.FSInputFile(file_path),
                                        caption=exc.exc_captions[4],
                                        reply_markup=imenu.excursions, parse_mode="Markdown")
    await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)


@dp.callback_query(F.data == 'want')
async def retun_to_start(callback: types.CallbackQuery):
    price = types.LabeledPrice(label=exc.exc_name[exc_id - 1], amount=exc.exc_price[exc_id - 1])
    await callback.answer()
    await bot.send_invoice(
        chat_id=callback.message.chat.id,
        title=exc.exc_name[exc_id - 1],
        description='Покупка экскурсии',
        provider_token=cfg.pay_token,
        currency='rub',
        photo_url='https://nuichebar.ru/wp-content/uploads/2021/08/FTKdoNlLZZw.jpg',
        photo_height=512,  # !=0/None, иначе изображение не покажется
        photo_width=512,
        photo_size=512,
        is_flexible=False,  # True если конечная цена зависит от способа доставки
        prices=[price],
        start_parameter='Excursion',
        payload='Оплата экскурсии',
        protect_content=True,
        request_timeout=3600
    )


@dp.pre_checkout_query()
async def process_pre_checkout_query(pre_checkout_query: types.PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
