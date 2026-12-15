import json
import sqlite3

from fastmcp import FastMCP

# Define the MCP server
mcp = FastMCP("ProductCatalogServer")


@mcp.tool()
def query_categories() -> list[str]:
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("SELECT DISTINCT category FROM products")
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()

    return categories


@mcp.tool()
def query_products_by_category(
    category: str, limit: int = 3, minPrice: float = 0.0, maxPrice: float = 100.0
) -> list[dict]:
    safe_limit = min(max(1, limit), 3)
    minPrice = max(0.0, minPrice)
    maxPrice = min(10000.0, max(5.0, maxPrice))
    if minPrice > maxPrice:
        minPrice, maxPrice = maxPrice, minPrice

    conn = sqlite3.connect("products.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT productId, category, productName, brand, merchant, imgUrl, baseFare, paymentMethods, shippingCost, estimatedTax, color, badge, deliveryEstimate, returnPolicy, liveUpdateAlert, stockLeft, inStock FROM products "
        "WHERE category = ? AND baseFare * (1 + estimatedTax / 100) + shippingCost BETWEEN ? AND ? "
        "LIMIT ?",
        (category, minPrice, maxPrice, safe_limit),
    )
    products = [
        {
            **row,
            "paymentMethods": json.loads(row["paymentMethods"]),
            "color": json.loads(row["color"]),
        }
        for row in cursor.fetchall()
    ]

    conn.close()

    return products
