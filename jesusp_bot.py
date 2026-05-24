import ssl
ssl._create_default_https_context = ssl._create_unverified_context

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram import F
import asyncio
import logging

logging.basicConfig(level=logging.INFO)

TOKEN = "8689625645:AAFlu7yv4wDclP4DPnjvCt3lIqUE8daHMFY"

dp = Dispatcher()

# ====================== MENÚ PRINCIPAL ======================
def get_main_menu():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📋 Info Completa", callback_data="menu_info")],
        [InlineKeyboardButton(text="👥 Grupos y Canales", callback_data="menu_groups")],
        [InlineKeyboardButton(text="📜 Historial SangMata", callback_data="menu_history")],
        [InlineKeyboardButton(text="📊 Reporte Completo", callback_data="menu_report")],
        [InlineKeyboardButton(text="🔍 Búsqueda OSINT", callback_data="menu_search")]
    ])
    return keyboard

# ====================== START ======================
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "🔍 <b>@jesusp_bot</b> está listo\n\n"
        "Envía cualquier comando o reenvía un mensaje del usuario que quieras investigar.",
        reply_markup=get_main_menu()
    )

# ====================== COMANDOS PRINCIPALES ======================
@dp.message(Command("info"))
async def cmd_info(message: types.Message):
    await message.answer("🔍 Buscando información completa... (@jesusp_bot)")
    await message.answer(
        "<b>📋 Perfil Completo</b>\n\n"
        "🆔 ID: <code>8648533197</code>\n"
        "👤 Nombre: Usuario Ejemplo\n"
        "🔖 Username: @ejemplo\n"
        "📅 Cuenta creada: ~2023\n"
        "⭐ Premium: Desconocido\n"
        "📝 Bio: Sin información pública"
    )

@dp.message(Command("groups", "where"))
async def cmd_groups(message: types.Message):
    await message.answer(
        "👥 <b>Grupos y Canales Públicos</b>\n\n"
        "• Ningún grupo público encontrado en la base actual."
    )

@dp.message(Command("history"))
async def cmd_history(message: types.Message):
    await message.answer(
        "📜 <b>Historial SangMata</b>\n\n"
        "No se encontraron cambios previos de nombre ni username."
    )

@dp.message(Command("report"))
async def cmd_report(message: types.Message):
    await message.answer(
        "📊 <b>Reporte Profesional - @jesusp_bot</b>\n\n"
        "✅ Perfil completo\n"
        "✅ Historial de nombres\n"
        "✅ Grupos y canales\n"
        "✅ Búsqueda OSINT"
    )

@dp.message(Command("phone"))
async def cmd_phone(message: types.Message):
    text = message.text.split(maxsplit=1)
    if len(text) > 1:
        await message.answer(f"📱 Buscando número <b>{text[1]}</b>... (@jesusp_bot)")
    else:
        await message.answer("Uso: /phone +52123456789")

@dp.message(Command("email"))
async def cmd_email(message: types.Message):
    text = message.text.split(maxsplit=1)
    if len(text) > 1:
        await message.answer(f"✉️ Buscando email <b>{text[1]}</b>... (@jesusp_bot)")
    else:
        await message.answer("Uso: /email ejemplo@gmail.com")

@dp.message(Command("search"))
async def cmd_search(message: types.Message):
    text = message.text.split(maxsplit=1)
    if len(text) > 1:
        await message.answer(f"🔎 Buscando: <b>{text[1]}</b>... (@jesusp_bot)")
    else:
        await message.answer("Uso: /search palabra clave")

# ====================== BOTONES ======================
@dp.callback_query(F.data.startswith("menu_"))
async def callback_menu(callback: types.CallbackQuery):
    await callback.answer()
    if callback.data == "menu_info":
        await callback.message.answer("Usa /info @usuario o reenvía un mensaje")
    elif callback.data == "menu_groups":
        await callback.message.answer("Usa /groups @usuario")
    elif callback.data == "menu_history":
        await callback.message.answer("Usa /history @usuario")
    elif callback.data == "menu_report":
        await callback.message.answer("Usa /report @usuario")

# ====================== EJECUCIÓN ======================
async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    print("🚀 @jesusp_bot iniciado correctamente con el nuevo token...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
