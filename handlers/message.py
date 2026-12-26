from aiogram import filters, types, Router
import datetime
router = Router()
@router.message()
async def message_handler(msg: types.Message):
    if msg.forward_from:
        taym = msg.forward_date + datetime.timedelta(hours=5)
        n = "ushbu habar telegramga:\n"
        n += f"{taym.hour:02}:{taym.minute:02}:{taym.second:02}\n"

        await msg.answer(n)
