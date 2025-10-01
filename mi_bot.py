import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


BOT_TOKEN = "7521491804:AAFR4tWOWyo31lQCJCIQ_j2pIYMYK-PMVdc" 


MACRODROID_WEBHOOK_URL = "https://trigger.macrodroid.com/82ca82fc-ef0c-4afc-9fdb-aff860399145/peche"



logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('¡Hola! Soy tu bot de control. Usa /info para pedir datos de tu teléfono.')


async def info_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Esta función se activa con /info, llama al webhook de MacroDroid y avisa al usuario."""
    chat_id = update.message.chat_id
    logger.info(f"Comando /info recibido del chat_id: {chat_id}")

   
    await update.message.reply_text('📞 Pidiendo información a tu teléfono... un momento.')

    
    url_con_parametros = f"{MACRODROID_WEBHOOK_URL}?chatid={chat_id}"

    try:
        
        response = requests.get(url_con_parametros, timeout=10) 
        
 
        if response.status_code == 200:
            logger.info(f"Webhook de MacroDroid activado con éxito para el chat_id: {chat_id}")
     
        else:
            logger.error(f"Error al llamar al webhook. Código: {response.status_code}, Respuesta: {response.text}")
            await update.message.reply_text(f'😕 Hubo un problema al contactar tu teléfono (Código: {response.status_code}).')

    except requests.exceptions.RequestException as e:
        logger.error(f"Excepción al llamar al webhook: {e}")
        await update.message.reply_text('❌ Error de conexión. No se pudo contactar con el teléfono.')


def main() -> None:
    """Inicia el bot."""
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("info", info_command))

    logger.info("Iniciando el bot...")
    application.run_polling()


if __name__ == '__main__':
    main()