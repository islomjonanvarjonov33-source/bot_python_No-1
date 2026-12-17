from aiogram  import types, filters, Router
pycharm="https://www.google.com/imgres?q=pycharm%20photo%20wikipedia&imgurl=https%3A%2F%2Fthumb.wikimedia.org%2Fwikipedia%2Fcommons%2Fthumb%2F5%2F5d%2FJetBrains_PyCharm_Product_Logo.svg%2F330px-JetBrains_PyCharm_Product_Logo.svg.png%3Futm_source%3Den.wikipedia.org%26utm_campaign%3Dparser%26utm_content%3Dthumbnail&imgrefurl=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FPyCharm&docid=Ea2oGl8IbTGKjM&tbnid=IWCSuIFMDwU8kM&vet=12ahUKEwjI3efIidqYAxWoVfEDHdRfK30QnPAOegQIaRAA..i&w=330&h=99&hcb=2&ved=2ahUKEwjI3efIidqYAxWoVfEDHdRfK30QnPAOegQIaRAA"
rt = Router()
@rt.message(filters.Command("pycharm"))
async def start_hand(msg: types.Message):
    await msg.answer_photo(
        photo=pycharm,
        caption="pycharm",
    )