import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import rt as start
from handlers.help import rt as help
from handlers.startings import rt as startings
from handlers.wolf import rt as wolf
from handlers.fil import rt as fil
from handlers.akksado import rt as akksado
from handlers.nik import rt as owl
from handlers.namename import rt as pycharm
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

        akksado,
    )
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())