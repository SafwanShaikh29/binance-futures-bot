import logging
from binance.client import Client

def get_binance_client(api_key: str, api_secret: str, logger: logging.Logger) -> Client:
    """Initializes and returns the Binance Client pointed at the Testnet."""
    logger.info("Initializing Binance Futures Testnet Client...")
    try:
        # testnet=True automatically routes to https://testnet.binancefuture.com
        client = Client(api_key, api_secret, testnet=True)
        logger.info("Client initialized successfully.")
        return client
    except Exception as e:
        logger.critical(f"Failed to initialize client: {e}")
        raise