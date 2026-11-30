
# Copyright (c) 2025 devgagan : https://github.com/devgaganin.
# Licensed under the GNU General Public License v3.0.

import asyncio
import importlib
import os

from shared_client import start_client, stop_client


async def load_and_run_plugins():
    await start_client()

    plugin_dir = "plugins"
    plugins = sorted(
        f[:-3]
        for f in os.listdir(plugin_dir)
        if f.endswith(".py") and f != "__init__.py"
    )

    for plugin in plugins:
        importlib.import_module(f"plugins.{plugin}")
        print(f"Loaded {plugin} plugin...")


async def main():
    try:
        await load_and_run_plugins()
        print("All plugins loaded successfully.")

        while True:
            await asyncio.sleep(1)

    finally:
        print("Shutting down clients...")
        await stop_client()
        print("All clients stopped.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped by user.")
    except Exception as e:
        print(f"Bot startup/runtime error: {e}")
