
import asyncio
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaVideo
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# ==========================================
#              EDIT EVERYTHING HERE
# ==========================================

BOT_TOKEN = "9198686892:AAGK8zXQK-7PFSILvh8gEFQxbwSGbjIxaag"

START_IMAGE = "https://ibb.co/hRGFrQ71"
START_CAPTION = "𝙅𝙄𝙎 𝙋𝙇𝘼𝙉 𝙆𝘼 𝘿𝙀𝙈𝙊 𝘿𝙀𝙆𝙃𝙉𝘼 𝙃𝘼𝙄 𝙑𝙊 𝙎𝙀𝙇𝙀𝘾𝙏 𝙆𝘼𝙍𝙊 ❤️👇"

# Add or remove packs as required.
# Each pack can have multiple demo URLs.

PACKS = [
    {
        "name": "𝗜𝗡𝗦𝗧𝗚𝗥𝗔𝗠 𝗠𝗠𝗦 𝗔𝗟𝗟 😍🔥",
        "price": 50,
        "demos": [
            "https://example.com/demo1.mp4",
            "https://example.com/demo2.mp4"
        ],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 2",
        "price": 149,
        "demos": [
            "https://example.com/demo3.mp4",
            "https://example.com/demo4.mp4"
        ],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 3",
        "price": 199,
        "demos": [
            "https://example.com/demo5.mp4"
        ],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 4",
        "price": 249,
        "demos": ["https://example.com/demo6.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 5",
        "price": 299,
        "demos": ["https://example.com/demo7.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 6",
        "price": 349,
        "demos": ["https://example.com/demo8.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 7",
        "price": 399,
        "demos": ["https://example.com/demo9.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 8",
        "price": 449,
        "demos": ["https://example.com/demo10.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 9",
        "price": 499,
        "demos": ["https://example.com/demo11.mp4"],
        "buy_url": "https://t.me/yourusername"
    },
    {
        "name": "Premium Pack 10",
        "price": 599,
        "demos": ["https://example.com/demo12.mp4"],
        "buy_url": "https://t.me/yourusername"
    }
]

# ==========================================
#              BOT FUNCTIONS
# ==========================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = []

    for index, pack in enumerate(PACKS):
        keyboard.append([
            InlineKeyboardButton(
                text=f"DEMO - {pack['name']}",
                callback_data=f"demo_{index}"
            )
        ])

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_photo(
        photo=START_IMAGE,
        caption=START_CAPTION,
        reply_markup=reply_markup
    )


async def demo_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query
    await query.answer()

    index = int(query.data.split("_")[1])

    if index < 0 or index >= len(PACKS):
        return

    pack = PACKS[index]
    demos = pack["demos"]

    if not demos:
        await query.message.reply_text("No demos available.")
        return

    # Telegram media groups support up to 10 items.
    # Send in batches if a pack has more than 10 demos.

    for i in range(0, len(demos), 10):

        batch = demos[i:i + 10]

        media = [
            InputMediaVideo(media=url)
            for url in batch
        ]

        await context.bot.send_media_group(
            chat_id=query.message.chat_id,
            media=media
        )

    # Purchase message after all demos

    purchase_text = (
        f"If you want to buy {pack['name']} "
        f"for only ₹{pack['price']}, "
        f"then click on the below button."
    )

    buy_keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                text="YES, I WANT TO BUY",
                url=pack["buy_url"]
            )
        ]
    ])

    await context.bot.send_message(
        chat_id=query.message.chat_id,
        text=purchase_text,
        reply_markup=buy_keyboard
    )


# ==========================================
#              RUN BOT
# ==========================================

def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        CallbackQueryHandler(
            demo_callback,
            pattern=r"^demo_\d+$"
        )
    )

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
