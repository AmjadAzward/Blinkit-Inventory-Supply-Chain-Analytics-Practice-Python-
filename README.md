# Blinkit inventory and supply chain analytics

[Open the live dashboard](https://amjadazward.github.io/Blinkit-Inventory-Supply-Chain-Analytics-Practice-Python-/)

Explore 10,000 orders across 100 stores in a quick-commerce practice dataset. Select a store to compare order value, delivery performance, inventory alerts and returns. The charts rank up to ten categories by order value and reorder alerts.

## Run locally

Open `index.html` in a browser. The dashboard works offline with no dependencies.

To refresh the dashboard after changing the CSV files or template, run these commands from the repository root with Python 3.9 or later.

```sh
cd "Blinkit Inventory and Sply chain"
python3 build.py
```

Commit the regenerated `index.html` along with any source changes. GitHub Pages can serve the repository root from the main branch.

## Reading the metrics

- Order value sums TotalAmount in rupees before refunds.
- On-time delivery counts orders that arrived at or before ExpectedDeliveryTime and divides by all orders.
- Each alert represents one store and product pair with StockQuantity at or below ReorderLevel in Inventory.csv.
- Returns counts records in Returns.csv across all statuses.

The dashboard embeds aggregates from Orders, Products, Inventory and Returns. Delivery and Dark_Warehouses are available for further analysis. The figures reflect a fixed practice dataset. Warehouse names use Zepto branding, so the results should not be treated as company performance data.

## Notebook

To explore the Python analysis, run the following from the folder containing the CSV files.

```sh
python3 -m pip install notebook numpy pandas matplotlib seaborn
python3 -m notebook Untitled6.ipynb
```
