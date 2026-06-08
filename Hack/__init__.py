import env
import sys
import asyncio
from logger import LOGGER
from telethon import TelegramClient

botname = ""
botusername = ""

bot = TelegramClient('Hack', env.API_ID, env.API_HASH)

async def initiate_bot():
    global botname, botusername
    LOGGER(__name__).info('STARTING BOT')
    
    try:
        await bot.start(bot_token=env.BOT_TOKEN)
    except Exception as e:
        LOGGER(__name__).error(f'❌ Failed to start: {e}')
        sys.exit(0)
    
    getme = await bot.get_me()
    botusername = (getme.username).lower()
    if getme.last_name:
        botname = getme.first_name + " " + getme.last_name
    else:
        botname = getme.first_name
        
    LOGGER(__name__).info(f'✅ Bot started: {botname}')
    
    if env.LOG_GROUP_ID:
        try:
            await bot.send_message(env.LOG_GROUP_ID, f'✅ {botname} started')
        except Exception as e:
            LOGGER(__name__).warning(f'Log group error: {e}')
    
    # Run bot with explicit connection check
    while True:
        try:
            LOGGER(__name__).info('Bot is running...')
            
            # This will run until disconnected
            await bot.run_until_disconnected()
            
        except Exception as e:
            LOGGER(__name__).error(f'Disconnected: {e}')
            
        LOGGER(__name__).info('Trying to reconnect...')
        
        # Try to reconnect
        try:
            await bot.connect()
            if await bot.get_me():
                LOGGER(__name__).info('✅ Reconnected')
                continue
        except Exception as re:
            LOGGER(__name__).error(f'Reconnect failed: {re}')
            await asyncio.sleep(5)

if __name__ == "__main__":
    try:
        asyncio.run(initiate_bot())
    except KeyboardInterrupt:
        LOGGER(__name__).info('Stopped')
        sys.exit(0)
