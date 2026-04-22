import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

def place_futures_order(
    client: Client, 
    logger: logging.Logger, 
    symbol: str, 
    side: str, 
    order_type: str, 
    quantity: float, 
    price: float = None
) -> dict:
    """Builds and sends the order payload to the exchange."""
    logger.info(f"Preparing {order_type} {side} order for {quantity} {symbol}.")
    
    # Base parameters required for all orders
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    
    # Add LIMIT-specific parameters
    if order_type == 'LIMIT':
        params['price'] = price
        params['timeInForce'] = 'GTC'

    try:
        logger.debug(f"Outbound API Request Payload: {params}")
        response = client.futures_create_order(**params)
        logger.info(f"API Response Received: {response}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception [{e.status_code}]: {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network Request Exception: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during order execution: {e}")
        raise