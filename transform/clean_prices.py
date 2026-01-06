from logger import logger
from datetime import datetime

def transform_data(data):
    logger.info("Transformation des données")

    transformed = {
        "crypto": "bitcoin",
        "price_usd": data["bitcoin"]["usd"],
        "date": datetime.now()
    }

    logger.info(f"Donnée transformée : {transformed}")
    return transformed
