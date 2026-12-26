from aiogram  import types, filters, Router
rt = Router()
@rt.message()
async def salom_hand(msg: types.Message):
    print(msg.text)
    print()