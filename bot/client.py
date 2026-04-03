import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.exceptions import APIError
from bot.logging_config import logger
from dotenv import load_dotenv

class BinanceFuturesTestnetClient:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.client = None
    
    def get_client(self):
        if not self.client:
            if not self.api_key or not self.api_secret:
                logger.error("API keys missing from environment variables.")
                raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
            try:
                # Setting testnet=True initializes the testnet URLs natively in python-binance
                self.client = Client(self.api_key, self.api_secret, testnet=True)
                logger.info("Initialized Binance Futures Testnet client.")
            except Exception as e:
                logger.error(f"Failed to initialize client: {str(e)}")
                raise APIError(f"Client initialization failed: {str(e)}")
        return self.client

    def handle_api_call(self, func, *args, **kwargs):
        try:
            logger.info(f"Sending API Request: {func.__name__} with kwargs: {kwargs}")
            response = func(*args, **kwargs)
            logger.info(f"API Response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            raise APIError(f"Binance API Error: {e.message}")
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            raise APIError(f"Binance Request Error: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected Error during API call: {str(e)}")
            raise APIError(f"Unexpected Error: {str(e)}")

binance_client = BinanceFuturesTestnetClient()
