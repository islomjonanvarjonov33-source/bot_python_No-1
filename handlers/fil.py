from aiogram  import types, filters, Router
fil="https://uz.wikipedia.org/wiki/Fil"
rt = Router()
@rt.message(filters.Command("fil"))
async def start_hand(msg: types.Message):
    await msg.answer_photo(
        photo=fil,
        caption="fil",
    )