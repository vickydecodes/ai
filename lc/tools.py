import json

from langchain.tools import tool

# fake database
orders = {
    "1000": {"status": "shipped", "total": 499, "customer": "Asha"},
    "1002": {"status": "delivered", "total": 1299, "customer": "Ravi"},
}


def _not_found(order_id: str) -> str:
    return f"No order found with ID {order_id}. Ask the user to confirm the order ID."



@tool
def get_order(order_id: str) -> str:
    """Look up an order by its ID and return its status, total, and customer name.
    Use this whenever the user asks about an order's details or progress."""
    order = orders.get(order_id)
    if order is None:
        return f"No order found with ID {order_id}. Ask the user to confirm the order ID."
    return json.dumps(order)


@tool
def mark_delivered(order_id: str) -> str:
    """Mark an order as delivered. This CHANGES the order's status and cannot be undone.
    Only use this when the user explicitly asks to mark or close the order as delivered.
    Never use it just to check an order's status; use get_order for that."""
    order = orders.get(order_id)
    if order is None:
        return _not_found(order_id)
    if order["status"] == "delivered":
        return f"Order {order_id} is already delivered. No change made."
    order["status"] = "delivered"
    return json.dumps(order)


if __name__ == "__main__":
    print(get_order.invoke({"order_id": "1001"}))
    print(get_order.invoke({"order_id": "9999"}))