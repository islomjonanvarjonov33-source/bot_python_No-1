from aiogram  import types, filters, Router
rt = Router()
@rt.message(filters.Command("dasturlash"))
async def start_hand(msg: types.Message):
    await msg.answer("dasturlash bu pycharmda cod yozish "
                           "masalan [print(123)]"
                           "ekranga shiqadi 123")