from aiogram import Router,filters, types
rt = Router()

@rt.message((filters.Command("from_user")))
async def dars(msg: types.Message):
    print(msg.from_user)
    info = msg.chat
    n = f"id : {msg.from_user.id}\n"
    n += f"ism : {msg.from_user.first_name}\n"
    n += f"familya : {msg.from_user.last_name}\n"
    n += f"user name : {msg.from_user.username}\n"
    await msg.answer(n)