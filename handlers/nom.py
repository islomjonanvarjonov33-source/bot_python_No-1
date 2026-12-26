from aiogram  import types, filters, Router
rt = Router()
@rt.message(filters.Command("jpg_sozlar"))
async def start_hand(msg: types.Message):
    await msg.answer("fayl osiridagi 3 ta sozdan iborat soz "
                     "apk xavfli "
                     "jpg vidio "
                     "jpeg u ham vidio")