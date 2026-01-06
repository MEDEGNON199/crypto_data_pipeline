import requests
from logger import logger

URL = "https://api.coingecko.com/api/v3/simple/price"
PARAMS = {
    "ids": "bitcoin",
    "vs_currencies": "usd"
}

def fetch_prices():
    try:
        logger.info("Appel API CoinGecko")

        response = requests.get(URL, params=PARAMS, timeout=5)

        if response.status_code != 200:
            logger.error(f"Erreur API : statut {response.status_code}")
            return None

        data = response.json()

        if "bitcoin" not in data:
            logger.error("Réponse API invalide")
            return None

        logger.info("Données API reçues avec succès")
        return data

    except requests.exceptions.Timeout:
        logger.error("Timeout API")
        return None

    except requests.exceptions.RequestException as e:
        logger.error(f"Erreur réseau API : {e}")
        return None

    except ValueError:
        logger.error("Erreur parsing JSON")
        return None
