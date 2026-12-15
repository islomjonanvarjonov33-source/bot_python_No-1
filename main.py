import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import rt as start
from handlers.help import rt as help
dp = Dispatcher()

async def main():
    bot = Bot(token)
    dp.include_routers(
        start,
        help,
    )
    await dp.start_polling()

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())