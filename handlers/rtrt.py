from aiogram  import types, filters, Router
rt = Router()
@rt.message(filters.Command("python"))
async def start_hand(msg: types.Message):
    await msg.answer("python,pycharm")