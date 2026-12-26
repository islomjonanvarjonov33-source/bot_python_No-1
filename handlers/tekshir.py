from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("tekshir"))
async def tekshir_hand(msg: types.Message):
    if msg.chat:
        xabar = msg.chat
        n = ""
        if msg.chat.type == "private":
            n += "siz lichkada yozdingiz!\n"
            n += f"ism: {xabar.first_name}\n"
            if xabar.last_name:
                n += f"familya: {xabar.last_name}\n"
            else:
                n += f"familya: mavjud emas!\n"
        else:
            n += "siz guruhdasiz!\n"
            n += f"guruh nomi: {xabar.title}\n"
        n += f"username: @{xabar.username}\n"
        n += f"id: {xabar.id}\n"
        await msg.answer(n)
