from aiogram  import types, filters, Router
owl="https://www.google.com/imgres?q=ukki%20rasmi&imgurl=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F1%2F14%2FBubo_bubo_3_%2528Martin_Mecnarowski%2529.jpg%3Futm_source%3Duz.wikipedia.org%26utm_campaign%3Dindex%26utm_content%3Doriginal&imgrefurl=https%3A%2F%2Fuz.wikipedia.org%2Fwiki%2FUkki&docid=pYNFcpWPbA0YcM&tbnid=cyUitHNWLN8PGM&vet=12ahUKEwjSwcSUhdqYAxUWZPEDHZimBHEQnPAOegQIKBAA..i&w=850&h=607&hcb=2&ved=2ahUKEwjSwcSUhdqYAxUWZPEDHZimBHEQnPAOegQIKBAA"
rt = Router()
@rt.message(filters.Command("owl"))
async def start_hand(msg: types.Message):
    await msg.answer_photo(
        photo=owl,
        caption="owl",
    )