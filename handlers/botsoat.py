from aiogram import Router,filters, types
import datetime
rt = Router()
@rt.message(filters.Command("vaqt"))
async def bot(msg: types.Message):
    print((msg.date + datetime.timedelta(hours=5)).strftime("%d:%H:%M:%S"))