from aiogram  import types, filters, Router
rt = Router()
@rt.message(filters.Command("tekshir"))
async def akssado_hand(msg: types.Message):
    # print(msg.from_user.id)
    await msg.forward(
        chat_id=5570506474
    )
