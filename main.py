import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers import tekshir
from handlers.start import rt as start
from handlers.help import rt as help
from handlers.startings import rt as startings
from handlers.wolf import rt as wolf
from handlers.fil import rt as fil
from handlers.akksado import rt as akksado
from handlers.nik import rt as owl
from handlers.namename import rt as pycharm
from handlers.tekshir import rt as tekshir
from handlers.odam import rt as soat
from handlers.dars import rt as from_user
from handlers.profil import rt as dasturlash
from handlers.nom import rt as jpg_sozlar
from handlers.rtrt import rt as python
from handlers.ssd import rt as bugun
from handlers.message import router as forward_date
from handlers.hdd import router as ass
dp = Dispatcher()

async def main():
    bot = Bot(token)
    dp.include_routers(
        start,
        help,
        startings,
        wolf,
        fil,
        owl,
        pycharm,
        tekshir,
        soat,
        from_user,
        dasturlash,
        jpg_sozlar,
        python,
        # bugun,
        # forward_date,
        ass,


        akksado,
    )
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())