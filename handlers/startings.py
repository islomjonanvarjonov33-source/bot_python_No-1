from aiogram  import types, filters, Router
quyon="https://uz.wikipedia.org/wiki/Quyon_%28hayvon%29"
rt = Router()
@rt.message(filters.Command("quyon"))
async def start_hand(msg: types.Message):
    await msg.answer_photo(
        photo=quyon,
        caption="quyon",
    )
