import os
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def get_client():
    """
    Create Binance Futures client.
    Works with Demo/Testnet environments.
    """

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        raise ValueError(
            "API_KEY and API_SECRET must be set in the .env file"
        )

    try:
        client = Client(
            api_key=api_key,
            api_secret=api_secret
        )

        # Use Futures endpoint
        client.FUTURES_URL = "https://demo.binance.com/fapi"

        # Initialize futures account (important)
        client.futures_account()

        return client

    except Exception as e:
        raise RuntimeError(
            f"Failed to initialize Binance client: {str(e)}"
        )