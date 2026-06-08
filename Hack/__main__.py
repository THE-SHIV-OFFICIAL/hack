import importlib
import asyncio

from Hack import bot, botname, initiate_bot  # Don't redefine initiate_bot here!
from logger import LOGGER
from Hack.plugins import ALL_MODULES


# ✅ ALL async code must be inside a function
async def main():
    LOGGER(__name__).info('IMPORTING MODULES')
    for all_module in ALL_MODULES:
        importlib.import_module("Hack.plugins." + all_module)
    LOGGER(__name__).info('MODULES IMPORTED SUCCESSFULLY')
    
    # Call the initiate_bot from Hack/__init__.py
    await bot.start(bot_token=env.BOT_TOKEN)
    getme = await bot.get_me()
    
    # Set botname globally
    global botname, botusername
    botusername = (getme.username).lower()
    if getme.last_name:
        botname = getme.first_name + " " + getme.last_name
    else:
        botname = getme.first_name
    
    if env.LOG_GROUP_ID:
        try:
            await bot.send_message(env.LOG_GROUP_ID, f'✅ {botname} has started')
        except:
            pass
    
    LOGGER(__name__).info('BOT STARTED - RUNNING')
    
    # Keep the bot running
    await bot.run_until_disconnected()


# ✅ This is the ONLY code outside functions
if __name__ == '__main__':
    import env
    try:
        asyncio.run(main())  # Use asyncio.run() for Telethon 2.x
    except KeyboardInterrupt:
        LOGGER(__name__).info(f'{botname} IS STOPPED')
