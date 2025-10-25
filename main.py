import asyncio
import logging
from logging import getLogger
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.types import Message, CallbackQuery, FSInputFile, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).parent
ENV_FILE = ROOT_DIR / ".env"

logger = getLogger(__name__)

if not ENV_FILE.exists():
    raise FileNotFoundError(f".env file not found at: {ENV_FILE}")


class Config(BaseSettings):
    TOKEN_BOT: SecretStr

    NEW_USERNAME_LINK: str = "https://t.me/Vastik_Manager_bot"

    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - [%(levelname)s] - %(name)s: %(message)s"
    LOG_DATE_FORMAT: str = "%d.%m.%Y %H:%M:%S"
    LOG_FILE: Path = ROOT_DIR / f"bot.log"

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8"
    )


class ColorFormatter(logging.Formatter):
        GREEN = '\033[92m'
        RED = '\033[91m'
        YELLOW = '\033[93m'
        MAGENTA = '\033[95m'
        RESET = '\033[0m'
        
        def format(self, record):
            color = self.RESET
            if record.levelno == logging.INFO:
                color = self.GREEN
            elif record.levelno == logging.ERROR:
                color = self.RED
            elif record.levelno == logging.WARNING:
                color = self.YELLOW
            elif record.levelno == logging.DEBUG:
                color = self.MAGENTA
            
            record.levelname = f"{color}{record.levelname}{self.RESET}"
            record.msg = f"{color}{record.msg}{self.RESET}"
            return super().format(record)


config = Config()
bot = Bot(
    token=config.TOKEN_BOT.get_secret_value(),
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)
dp = Dispatcher()


@dp.message()
@dp.callback_query()
async def echo_handler(message: Message | CallbackQuery) -> None:
    new_username_link = config.NEW_USERNAME_LINK
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    full_name = message.from_user.mention_html(
        f"{first_name} {last_name}"
        if last_name else first_name
    )

    photo = FSInputFile(ROOT_DIR / "hello.jpg")
    msg = (
        f"Привет {full_name}, На связи менеджер Вастик! 🐾\n\n"
        "К сожалению, я переехал на другой юзер-нейм, так как меня обновили до версии 2.0.1-beta ⚡.\n"
        "Новая версия на этом юзер-нейме работает нестабильно или может выдавать ошибки при запуске ⚠️.\n"
        f"Вот ссылка на новую версию: <a href=\"{new_username_link}\">*тык*</a>\n\n"
        "Спасибо за понимание! 🙏💛"
    )
    reply_markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Открыть новую версию Вастика", url=new_username_link)]
    ])

    if isinstance(message, CallbackQuery):
        await message.message.answer(text=msg, photo=photo, reply_markup=reply_markup)
        return await message.answer()
    await message.reply(text=msg, photo=photo, reply_markup=reply_markup)


def setup_logging() -> None:
    color_formatter = ColorFormatter(
        fmt=config.LOG_FORMAT,
        datefmt=config.LOG_DATE_FORMAT
    )
    
    logging.basicConfig(
        level=config.LOG_LEVEL,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(config.LOG_FILE, encoding='utf-8')
        ]
    )
    
    root_logger = logging.getLogger()
    for handler in root_logger.handlers:
        if isinstance(handler, logging.StreamHandler):
            handler.setFormatter(color_formatter)


async def main() -> None:    
    try:
        await bot.delete_webhook()
        await dp.start_polling(bot)
    except asyncio.CancelledError:
        logger.info("Бот остановлен")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    setup_logging()

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен")
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}")