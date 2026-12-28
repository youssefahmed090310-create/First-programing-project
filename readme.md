# Price Comparison System

A command-line Python application for registering products, comparing prices across stores, searching, viewing, and updating or deleting records using JSON file storage.

## Features
* **Store / Register Products:** Add multiple products with validation for name, code, price, store, quantity, and dynamic categories (with duplicate prevention against both the current session and saved JSON data).
* **Compare Prices:** Compare prices for a product across stores, displaying the cheapest option, most expensive option, average price, and price gap.
* **Search Products:** Search saved products by name, code, or category.
* **View All Products:** Display all records stored in the JSON file.
* **Update / Delete Product:** Update price and quantity or delete a record by product code and store name.
* **Exit:** Cleanly exit the application.

## Project Files
* `Price comparson system.py` — Main CLI script (configured to read/write `products_2.json`; renaming to `price_comparison_system.py` is recommended for GitHub).
* `products_2.json` — Initial empty JSON array (`[]`) used for local storage.

## How to Run
```bash
python "Price comparson system.py"
```

## Notes for GitHub
* Keep `products_2.json` initialized as `[]` if you want a clean starting template.
* Add a `.gitignore` file if you later add local caches or temporary files (e.g., `__pycache__/`).