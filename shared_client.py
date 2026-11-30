
# Copyright (c) 2025 devgagan : https://github.com/devgaganin.
# Licensed under the GNU General Public License v3.0.

from telethon import TelegramClient
from pyrogram import Client

from config import API_ID, API_HASH, BOT_TOKEN, STRING


client = TelegramClient("telethonbot", API_ID, API_HASH)

app = Client(
    "pyrogrambot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

userbot = Client(
    "4gbbot",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=STRING
)

_started = {
    "telethon": False,
    "pyrogram": False,
    "userbot": False
}


async def start_client():
    try:
        if not client.is_connected():
            await client.start(bot_token=BOT_TOKEN)
            _started["telethon"] = True
            print("Telethon started...")

        if STRING and not userbot.is_connected:
            await userbot.start()
            _started["userbot"] = True
            print("Userbot started...")

        if not app.is_connected:
            await app.start()
            _started["pyrogram"] = True
            print("Pyrogram app started...")

        return client, app, userbot

    except Exception:
        await stop_client()
        raise


async def stop_client():
    # Stop Pyrogram bot
    if _started["pyrogram"]:
        try:
            if app.is_connected:
                await app.stop()
            print("Pyrogram stopped.")
        except Exception as e:
            print(f"Pyrogram shutdown error: {e}")
        finally:
            _started["pyrogram"] = False

    # Stop userbot
    if _started["userbot"]:
        try:
            if userbot.is_connected:
                await userbot.stop()
            print("Userbot stopped.")
        except Exception as e:
            print(f"Userbot shutdown error: {e}")
        finally:
            _started["userbot"] = False

    # Disconnect Telethon
    if _started["telethon"]:
        try:
            if client.is_connected():
                await client.disconnect()
            print("Telethon disconnected.")
        except Exception as e:
            print(f"Telethon shutdown error: {e}")
        finally:
            _started["telethon"] = False
