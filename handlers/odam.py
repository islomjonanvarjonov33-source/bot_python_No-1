from aiogram import types, filters, Router
import datetime
rt = Router()
@rt.message(filters.Command("soat"))
async def odam_hand(msg: types.Message):
        xabar = msg.chat
        n = ""
        time = msg.date + datetime.timedelta(hours=5)
        n += f"soat {time.hour}\n"
        n += f"minut {time.minute}\n"
        n += f"second {time.second}\n"
        await msg.answer(n)










