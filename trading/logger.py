import logging

logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(message)s',
    datefmt='%d/%b/%Y %H:%M:%S'
)

class TradingLogger:
    __logger: 'logging.Logger | None' = None

    @staticmethod
    def instance() -> logging.Logger:
        if(TradingLogger.__logger is None):
            TradingLogger.__logger = logging.getLogger('tradingbot')
        return TradingLogger.__logger
    
    @staticmethod
    def add_handler(handler: logging.Handler):
        TradingLogger.instance().addHandler(handler)