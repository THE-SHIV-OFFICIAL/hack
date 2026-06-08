import env
import random
import asyncio
from telethon import events

from Hack import bot
from Hack.helpers import MENU1, KEYBOARD1
from Hack.database import DB


@bot.on(events.NewMessage(pattern="/start"))
async def start(event):
    if not event.is_private:
        return
    
    id = event.sender_id
    first_name = event.sender.first_name if event.sender.first_name else "User"
    mention = f"[{first_name}](tg://user?id={id})"
    
    # ═══ ANIMATION START ═══
    async with bot.action(event.chat_id, 'typing'):
        await asyncio.sleep(1.2)
    
    accha = await event.reply("**Sᴛᴀʀᴛɪɴɢ....🥀**")
    await asyncio.sleep(1.5)
    await accha.delete()
    
    async with bot.action(event.chat_id, 'typing'):
        await asyncio.sleep(1.5)
    
    accha = await event.reply("**I..Aᴍ..Aʟɪᴠe..Bᴀʙʏ..Ready...to...hack.🍫**")
    await asyncio.sleep(1.5)
    await accha.delete()
    
    async with bot.action(event.chat_id, 'typing'):
        await asyncio.sleep(1.2)
    
    accha = await event.reply("**Bᴇᴛᴀ..Bᴏᴛs.....❤️❤️**")
    await asyncio.sleep(1.5)
    await accha.delete()
    # ═══ ANIMATION END ═══
    
    # Main start message
    TEXT = (
        "ʜᴇʏ {}, ɪ ᴀᴍ ᴀ sʜɪᴠ sᴇssɪᴏɴ ʜᴀᴄᴋᴇʀ ʙᴏᴛ sᴜᴘᴘᴏʀᴛɪɴɢ ʙᴏᴛʜ "
        "ᴘʏʀᴏɢʀᴀᴍ ᴀɴᴅ ᴛᴇʟᴇᴛʜᴏɴ sᴇssɪᴏɴ sᴛʀɪɴɢ.\n"
        "ᴛʏᴘᴇ /hack ᴛᴏ sᴇᴇ ᴍᴇɿᴜ\n"
        "Join - @betabot_hub"
    )
    
    # Image URLs
    img_list = [
        "https://files.catbox.moe/4hl7n8.jpg",
        "https://files.catbox.moe/10zwqs.jpg",
    ]
    
    img_url = random.choice(img_list)
    
    # ✅ FIX: Try sending image, if fails send text only
    try:
        await event.reply(
            TEXT.format(mention),
            file=img_url,
            buttons=KEYBOARD1
        )
    except Exception as e:
        # If image fails, send text only
        await event.reply(TEXT.format(mention), buttons=KEYBOARD1)
    
    # Add user to database
    if DB:
        try:
            await DB.add_user(id)
        except:
            pass
    
    # Log to group
    if env.LOG_GROUP_ID:
        try:
            await bot.send_message(
                env.LOG_GROUP_ID,
                f'{mention} Has Just Started The Bot'
            )
        except:
            pass


@bot.on(events.NewMessage(pattern="/hack"))
async def hack(event):
    if not event.is_private:
        return await event.reply("You can't use me in groups.")
    
    await event.reply(MENU1, buttons=KEYBOARD1)
