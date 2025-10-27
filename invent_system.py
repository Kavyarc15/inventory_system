import json
import logging
from datetime import datetime

# Global variable
stock_data = {}

def addItem(item="default", qty=0, logs=None):
    """Add an item with a specific quantity to the stock."""
    if logs is None:
        logs = []

    # Input validation
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.error("Invalid data types: item must be str and qty must be int")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")

def removeItem(item, qty):
    """Remove quantity of an item from stock."""
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.error("Invalid data types: item must be str and qty must be int")
        return

    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        logging.error(f"Item '{item}' not found in inventory.")

def getQty(item):
    """Get quantity of an item."""
    return stock_data.get(item, None)

def loadData(file="inventory.json"):
    """Load inventory data from a JSON file."""
    global stock_data
    with open(file, "r", encoding="utf-8") as f:
        stock_data = json.loads(f.read())

def saveData(file="inventory.json"):
    """Save inventory data to a JSON file."""
    with open(file, "w", encoding="utf-8") as f:
        f.write(json.dumps(stock_data))

def printData():
    """Prints the inventory items."""
    print("Items Report")
    for i in stock_data:
        print(f"{i} -> {stock_data[i]}")

def checkLowItems(threshold=5):
    """Check and return items below threshold."""
    result = []
    for i in stock_data:
        if stock_data[i] < threshold:
            result.append(i)
    return result

def main():
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        filename="inventory.log",
        filemode="a"
    )

    logging.info("Program started")

    # Testing the functions
    addItem("apple", 10)
    addItem("banana", -2)
    addItem(123, "ten")  # invalid types handled now

    removeItem("apple", 3)
    removeItem("orange", 1)  # handled safely

    print("Apple stock:", getQty("apple"))
    print("Low items:", checkLowItems())

    saveData()
    loadData()
    printData()

if __name__ == "__main__":
    main()
