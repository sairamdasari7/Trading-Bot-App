
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

logger = setup_logger()

class OrderService:
    def __init__(self, client):
        self.client = client

    def create_order(self, symbol, side, order_type, quantity, price=None):
        validate_inputs(symbol, side, order_type, quantity, price)

        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order_data.update({
                "price": price,
                "timeInForce": "GTC"
            })

        logger.info(f"Order Request: {order_data}")
        response = self.client.place_order(**order_data)
        logger.info(f"Order Response: {response}")
        return response
