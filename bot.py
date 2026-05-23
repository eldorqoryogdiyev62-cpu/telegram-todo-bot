from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

tasks = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("TODO bot started!")

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task = " ".join(context.args)

    if task == "":
        await update.message.reply_text("Write a task!")
        return

    tasks.append(task)

    await update.message.reply_text(f"Added: {task}")

async def list_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not tasks:
        await update.message.reply_text("No tasks!")
        return

    text = "\n".join(tasks)

    await update.message.reply_text(text)

app = ApplicationBuilder().token("8888566790:AAHkrSFGZ7QKhQtS3t4sHUD4wJnDrwHbwtU").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("add", add))
app.add_handler(CommandHandler("list", list_tasks))

print("Bot running...")
app.run_polling()
