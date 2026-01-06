from logger import logger
from extract.fetch_prices import fetch_prices
from transform.clean_prices import transform_data
from load.load_db import load_to_db

logger.info("Démarrage du pipeline")

try:
    logger.info(" Extraction des données")
    raw_data = fetch_prices()
    
    if raw_data is None:
        logger.error("Arrêt du pipeline : échec extraction API")
        exit(1)

    logger.info(" Transformation des données")
    clean_data = transform_data(raw_data)

    logger.info(" Chargement en base")
    load_to_db(clean_data)

    logger.info(" Pipeline terminé avec succès")

except Exception as e:
    logger.error(f" Erreur dans le pipeline : {e}")
