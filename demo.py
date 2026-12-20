import os, requests
from dotenv import load_dotenv

load_dotenv()
BASE = os.environ["ODOO_URL"] + "/json/2"
HEADERS = {
    "Authorization": "bearer " + os.environ["ODOO_KEY"],
    "X-Odoo-Database": os.environ["ODOO_DB"],
    "Content-Type": "application/json",
    "User-Agent": "odoo-demo",
}

def call(model, method, **params):
    r = requests.post(f"{BASE}/{model}/{method}", headers=HEADERS, json=params)
    r.raise_for_status()
    return r.json()

# 1. Stock on hand
for q in call("stock.quant", "search_read",
              domain=[["location_id.usage", "=", "internal"]],
              fields=["product_id", "quantity"], limit=10):
    print("STOCK", q["product_id"][1], q["quantity"])

# 2. Latest sales orders
for o in call("sale.order", "search_read",
              fields=["name", "partner_id", "amount_total"], limit=5):
    print("ORDER", o["name"], o["partner_id"][1], o["amount_total"])

# 3. Create one sales order
customer = call("res.partner", "search_read", domain=[["is_company", "=", True]], fields=["name"], limit=1)[0]
product = call("product.product", "search_read", domain=[["sale_ok", "=", True]], fields=["name"], limit=1)[0]
new_ids = call("sale.order", "create", vals_list=[{
    "partner_id": customer["id"],
    "order_line": [[0, 0, {"product_id": product["id"], "product_uom_qty": 2}]],
}])
print("CREATED", call("sale.order", "read", ids=new_ids, fields=["name", "amount_total"]))