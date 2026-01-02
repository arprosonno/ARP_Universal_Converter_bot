import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "temp")
os.makedirs(TEMP_DIR, exist_ok=True)
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from config import BOT_TOKEN, TEMP_DIR, SUPPORTED_FORMATS
from converters import image_converter, pdf_converter, docx_converter, txt_converter, pptx_converter

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

user_files = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Welcome to Universal Format Converter Bot!\n'
        'Upload any file and use /convert <target_format> to convert it.\n'
        'Supported formats: ' + ', '.join(SUPPORTED_FORMATS)
    )

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    doc = update.message.document or (update.message.photo[-1] if update.message.photo else None)
    if not doc:
        await update.message.reply_text('Please upload a valid file or image.')
        return

    file = await doc.get_file()
    filename = doc.file_name if hasattr(doc,'file_name') else 'photo.png'
    temp_path = os.path.join(TEMP_DIR, filename)
    await file.download_to_drive(custom_path=temp_path)

    chat_id = update.message.chat_id
    if chat_id not in user_files:
        user_files[chat_id] = []
    user_files[chat_id].append(temp_path)

    await update.message.reply_text(f'Saved file: {filename}\nNow use /convert <format>')

async def convert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id not in user_files or not user_files[chat_id]:
        await update.message.reply_text('No files uploaded yet. Upload first.')
        return
    if not context.args:
        await update.message.reply_text('Specify target format. Example: /convert pdf')
        return

    target_format = context.args[0].lower()
    uploaded_files = user_files[chat_id]
    output_file = os.path.join(TEMP_DIR, f'converted.{target_format}')

    try:
        if target_format == 'pdf':
            img_files = [f for f in uploaded_files if f.lower().endswith(('.png','.jpg','.jpeg'))]
            if img_files:
                image_converter.images_to_pdf(img_files, output_file)
            docx_files = [f for f in uploaded_files if f.lower().endswith('.docx')]
            for f in docx_files:
                docx_converter.docx_to_pdf(f, output_file)
            txt_files = [f for f in uploaded_files if f.lower().endswith('.txt')]
            for f in txt_files:
                txt_converter.txt_to_pdf(f, output_file)
            pptx_files = [f for f in uploaded_files if f.lower().endswith('.pptx')]
            for f in pptx_files:
                pptx_converter.pptx_to_pdf(f, output_file)
        elif target_format in ('png','jpg','jpeg') and uploaded_files[0].lower().endswith('.pdf'):
            pdf_converter.pdf_to_images(uploaded_files[0], TEMP_DIR, image_format=target_format)
            await update.message.reply_text('PDF pages converted to images in temp folder.')
            return
        else:
            await update.message.reply_text('Format not supported yet.')
            return

        if os.path.exists(output_file):
            await update.message.reply_document(document=open(output_file,'rb'), filename=os.path.basename(output_file))

    except Exception as e:
        await update.message.reply_text(f'Error during conversion: {e}')

    finally:
        for f in uploaded_files:
            if os.path.exists(f): os.remove(f)
        if os.path.exists(output_file): os.remove(output_file)
        user_files[chat_id] = []

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('convert', convert))
    app.add_handler(MessageHandler(filters.Document.ALL | filters.PHOTO, handle_file))
    print('Bot started...')
    app.run_polling()

if __name__ == '__main__':
    main()
