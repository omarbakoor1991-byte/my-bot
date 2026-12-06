import os
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً فيك 👋\nابعتلي رابط فيديو من تيك توك / انستا / يوتيوب / فيسبوك وأنا بحملو إلك")

async def download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()
    if "http" not in url:
        await update.message.reply_text("ابعت رابط صحيح ❌")
        return

    msg = await update.message.reply_text("⏳ عم حمل... استنى شوي")
    try:
        ydl_opts = {
            'format': 'mp4/best',
            'outtmpl': 'video.%(ext)s',
            'quiet': True,
            'noplaylist': True,
            'max_filesize': 50000000,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as f:
            await update.message.reply_video(video=f, caption="تم التحميل ✅ @YourBot")

        os.remove(filename)
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f"ما قدرت حمل الفيديو ❌\nجرب رابط تاني")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download))
app.run_polling()
