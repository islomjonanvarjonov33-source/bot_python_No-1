from aiogram import types, filters, Router
rt = Router()

@rt.message()
async def bugun(msg: types.Message):
    if msg.pinned_message:
        user = msg.pinned_message
        n = "pinga ma'lumot qo'yildi!\n"
        n += f"pinga {user.from_user.first_name} ning ma'lumoti qo'yildi!\n"
        n += f"xabar: {user.text}\n"
        n += f"pinga qo'ygan inson: {msg.from_user.first_name}"
        await msg.answer(n)
    elif msg.forward_from_chat:
        print(msg.forward_from_chat)
