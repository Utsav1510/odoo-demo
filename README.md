# Odoo API demo

A small Python script that talks to an Odoo ERP database through Odoo's JSON API.

It does three things:

1. Reads stock on hand from internal warehouse locations
2. Lists the latest sales orders with customer and total
3. Creates a new sales order for a customer and product, then reads it back

## Run it

```bash
pip install requests python-dotenv
```

Add a `.env` file with:

```
ODOO_URL=https://your-instance.odoo.com
ODOO_DB=your-database
ODOO_KEY=your-api-key
```

Then run:

```bash
python demo.py
```

The script prints lines starting with `STOCK`, `ORDER` and `CREATED`.

Built with Python and `requests`, with help from Claude Code.
