<div align="center">

<img src="./assets/banner.svg" alt="Blinkit inventory and supply chain dashboard for 10,000 orders across 100 stores" width="100%" />

<br />

[![Live on Vercel](https://img.shields.io/badge/Vercel-Live_Deployment-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://blinkit-supply-chain-amjad.vercel.app/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](#tech-stack)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](#tech-stack)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=111827)](#tech-stack)
[![Stores](https://img.shields.io/badge/Stores-100-148361?style=for-the-badge)](#key-features)

</div>

---

> [!IMPORTANT]
> **[Open the live dashboard on Vercel](https://blinkit-supply-chain-amjad.vercel.app/)**
>
> Choose a store to update all five metrics and both category charts. The dashboard uses a fixed practice dataset.

## Overview

**Blinkit Inventory and Supply Chain Analytics** explores how order value, delivery times and stock levels vary across 100 stores. Start with **All stores** to see the overall figures, then select a store to find which categories account for the most order value and which have the most products due for reorder.

| Orders | Order value | On time | Reorder alerts | Returns |
| ---: | ---: | ---: | ---: | ---: |
| 10,000 | ₹50,14,167 | 20.1% | 262 | 1,000 |

The practice files include Zepto warehouse names. These figures illustrate the analysis and should not be interpreted as either company's operating results.

---

## Color Palette

| Role | Swatch | Usage |
| --- | --- | --- |
| Forest green | ![104e3e](https://img.shields.io/badge/-%23104e3e-104e3e?style=flat-square) | Order count and banner |
| Yellow | ![ffdc46](https://img.shields.io/badge/-%23ffdc46-ffdc46?style=flat-square) | Blinkit label |
| Emerald | ![148361](https://img.shields.io/badge/-%23148361-148361?style=flat-square) | Order value bars |
| Amber | ![efa938](https://img.shields.io/badge/-%23efa938-efa938?style=flat-square) | Reorder alert bars |
| Ivory | ![f5f6ef](https://img.shields.io/badge/-%23f5f6ef-f5f6ef?style=flat-square) | Dashboard background |

## Key Features

| Feature | What it shows |
| --- | --- |
| **Store filter** | Switch between the full dataset and any individual store without reloading. |
| **Order value** | Rank up to ten categories by total order amount before refunds. |
| **Delivery performance** | See the share of orders that arrived by the promised time. |
| **Inventory alerts** | Find the ten categories with the most store and product pairs at or below their reorder levels. |
| **Returns** | Count return records across all processing statuses. |

---

## Runtime Architecture

```mermaid
flowchart LR
    A["Orders, inventory and returns"] --> C["build.py"]
    B["Product categories"] --> C
    C --> D["Store and category totals"]
    D --> F["index.html"]
    E["dashboard.html"] --> F
    F --> G["Store filter"]
    G --> H["Five metrics"]
    G --> I["Category charts"]
    style C fill:#104e3e,color:#fff
    style F fill:#ffdc46,color:#153d32
    style G fill:#148361,color:#fff
```

Python groups the records before deployment. The browser filters the embedded totals locally, so the dashboard works offline and needs no database.

## Project Structure

```text
.
├── assets/banner.svg
├── Blinkit Inventory and Sply chain/
│   ├── build.py                 # Generate the standalone dashboard
│   ├── dashboard.html           # Layout, styles and filtering logic
│   ├── Untitled6.ipynb          # Exploratory analysis
│   ├── Orders.csv
│   ├── Products.csv
│   ├── Inventory.csv
│   ├── Returns.csv
│   ├── Delivery.csv             # Additional delivery data
│   └── Dark_Warehouses.csv      # Additional store data
├── index.html                   # Generated site
└── README.md
```

## Tech Stack

| Layer | Tools |
| --- | --- |
| Data preparation | Python standard library |
| Exploratory analysis | Jupyter, pandas, NumPy, Matplotlib and Seaborn |
| Dashboard | HTML, CSS and JavaScript |
| Hosting | Vercel and GitHub Pages |

## Metric Calculations

- **Order value** sums `TotalAmount` in rupees. Refunds are tracked separately in the source data.
- **On-time rate** divides orders where `ActualDeliveryTime <= ExpectedDeliveryTime` by the order count. Across all stores, 2,010 of 10,000 orders met the deadline.
- **Reorder alerts** count inventory rows where `StockQuantity <= ReorderLevel`. One product can trigger an alert at multiple stores.
- **Returns** counts rows in `Returns.csv`, including every status.

## Local Preview

Open `index.html` directly in a browser. To regenerate it after editing the template or CSVs, run these commands from the repository root with Python 3.9 or later.

```sh
cd "Blinkit Inventory and Sply chain"
python3 build.py
```

To explore the notebook, run the following from the same folder.

```sh
python3 -m pip install notebook numpy pandas matplotlib seaborn
python3 -m notebook Untitled6.ipynb
```

---

## Deployment

Vercel serves only the generated dashboard. To publish a refreshed version from the repository root, sign in to the Vercel CLI and use the existing project.

```sh
site=$(mktemp -d)
cp index.html "$site/"
npx vercel link --cwd "$site" --project blinkit-supply-chain-amjad --yes
npx vercel deploy --cwd "$site" --prod
```

Commit the refreshed `index.html` to `main` to update GitHub Pages. Vercel deployment is a separate manual step.

| Resource | Link |
| --- | --- |
| **Vercel** | [Live dashboard](https://blinkit-supply-chain-amjad.vercel.app/) |
| **GitHub Pages** | [Alternate dashboard](https://amjadazward.github.io/Blinkit-Inventory-Supply-Chain-Analytics-Practice-Python-/) |
| **Notebook** | [Explore the Python analysis](./Blinkit%20Inventory%20and%20Sply%20chain/Untitled6.ipynb) |

---

<div align="center">

[![Powered by Vercel](https://img.shields.io/badge/Deployed_on-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://blinkit-supply-chain-amjad.vercel.app/)

</div>
