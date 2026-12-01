import json

import requests
from ollama import chat
def make_get_order_detail(token):
    def get_order_detail(order_id: int):
        """ Get the current composition of order
        Args:
            order_id: The id of the order

        Returns:
            The current composition of the order from JSON, in one sentence. Title, quantity, price, etc.
        """
        url = f"http://127.0.0.1:8000/api/orders/{order_id}/"
        head = {"Authorization": f"Bearer {token}"}
        headers = {'Content-Type': 'application/json'}
        response = requests.get(url = url, headers = head, timeout = 10)
        if response.status_code == 404:
            return "Order not found"
        elif not response.ok:
            return "Request failed"
        return json.dumps(response.json())
    return get_order_detail

def make_check_inventory(token):
    def check_inventory(product_id: int):
        """Get the current status of product
        Args:
            product_id: The id of the product

        Returns:
            The current status of the product: name, remainder and price
        """
        url = f"http://127.0.0.1:8000/api/products/{product_id}/"
        head = {"Authorization": f"Bearer {token}"}
        response = requests.get(url = url, headers = head, timeout = 10)
        if response.status_code == 404:
            return "Product not found"
        elif not response.ok:
            return "Bad request"
        return json.dumps(response.json())
    return check_inventory