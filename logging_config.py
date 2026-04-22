import logging

def setup_logger() -> logging.Logger:
    """Configures logging to write API requests, responses, and errors to a file."""
    logger = logging.getLogger("FuturesBot")
    
    # Prevent adding multiple handlers if logger is called multiple times
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        
        fh = logging.FileHandler("bot.log")
        fh.setLevel(logging.DEBUG)
        
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(name)s | %(message)s')
        fh.setFormatter(formatter)
        logger.addHandler(fh)
        
    return logger