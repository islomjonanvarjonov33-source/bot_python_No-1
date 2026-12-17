from aiogram  import types, filters, Router
bori="https://www.google.com/imgres?q=wolf%20photo&imgurl=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F3%2F3b%2FEastern_wolf_in_Algonquin_Provincial_Park_01.jpg%3Futm_source%3Den.wikipedia.org%26utm_campaign%3Dindex%26utm_content%3Doriginal&imgrefurl=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FEastern_wolf&docid=Ex-AkK6eyez1_M&tbnid=TcQqKquiVeeYqM&vet=12ahUKEwiZu_74ldWYAxXnQvEDHUb3Bk0QnPAOegQIJxAA..i&w=871&h=1549&hcb=2&ved=2ahUKEwiZu_74ldWYAxXnQvEDHUb3Bk0QnPAOegQIJxAA"
rt = Router()
@rt.message(filters.Command("wolf"))
async def start_hand(msg: types.Message):
    await msg.answer_photo(
        photo=bori,
        caption="Wolf",
    )
