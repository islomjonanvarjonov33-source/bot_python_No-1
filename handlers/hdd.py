from aiogram import types, Router,filters

router = Router()
@router.message()
async def hello_world(msg: types.Message):
    n = f"ism {msg.forward_from.first_name}\n"
    if msg.forward_from.last_name:
        n += f"familya {msg.forward_from.last_name}\n"
    else:
         n += f"faimlya mavjud emas\n"
    n += f"id {msg.forward_from.id}\n"
    await msg.answer(n)
