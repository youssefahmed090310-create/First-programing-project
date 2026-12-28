import json

file_path = "products_2.json"

while True:
    print("\n" + "#" * 55)
    print("          >>> PRICE COMPARISON SYSTEM <<<")
    print("#" * 55)
    print("1. Store / Register Products")
    print("2. Compare Prices")
    print("3. Search Products")
    print("4. View All Products")
    print("5. Update / Delete Product")
    print("6. Exit")
    print("-" * 55)

    main_choice = input("Choose an option (1-6): ").strip()

    # Load latest data from JSON at the start of each action
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            data = []
    except (FileNotFoundError, json.JSONDecodeError):
        data = []

    # 1. Store / Register Products
    if main_choice == "1":
        print("\n" + "#" * 55)
        print("          >>> PRODUCT REGISTRATION <<<")
        print("#" * 55)
        print("=" * 45)
        print("\n>>> Let us add your products <<<")

        num = int(input("Enter the number of products: "))
        while num < 0:
            print("Number of products must be greater than zero ")
            num = int(input("Enter the number of products: "))

        allowed_categories = []
        for item in data:
            cat = str(item.get("category", "")).strip().lower()
            if cat and cat not in allowed_categories:
                allowed_categories.append(cat)

        cat_count = int(input("Enter number of new categories to register: "))
        while cat_count < 0:
            print("Number of categories must be greater than zero ")
            cat_count = int(input("Enter number of new categories to register: "))

        for c in range(cat_count):
            cat_name = input(f"Enter category {c + 1} name: ").strip().lower()
            while cat_name == "" or cat_name in allowed_categories:
                if cat_name == "":
                    print("Category name cannot be empty")
                else:
                    print("This category already exists")
                cat_name = input("Enter another category name: ").strip().lower()
            allowed_categories.append(cat_name)

        product_names = []
        product_codes = []
        product_prices = []
        product_stores = []
        product_quantities = []
        product_categories = []

        for x in range(num):
            print("\n" + "-" * 40)
            print(f"          PRODUCT {x + 1}")
            print("-" * 40)

            item_name = input("Please enter the product's name: ").strip()
            while item_name == "":
                print("please enter item name ")
                item_name = input("Please enter the product's name: ").strip()

            item_code = input("Please enter the code of the product: ").strip()
            while item_code == "":
                print("Product code cannot be empty")
                item_code = input("Please enter another code: ").strip()

            item_price = float(input("Please enter the price of the product: "))
            while item_price < 0:
                print("Price can't be a negative value")
                item_price = float(input("Please enter the price again: "))

            store_name = input("Enter store name: ").strip()
            while store_name == "":
                print("Store name cannot be empty")
                store_name = input("Enter store name again: ").strip()

            # Prevent duplicate (code + store) in current session or existing JSON
            duplicate = False
            for i in range(len(product_codes)):
                if product_codes[i].lower() == item_code.lower() and product_stores[i].lower() == store_name.lower():
                    duplicate = True
                    break
            for item in data:
                if str(item.get("code", "")).lower() == item_code.lower() and str(item.get("store", "")).lower() == store_name.lower():
                    duplicate = True
                    break

            while duplicate:
                print("This product code already exists for this store.")
                item_code = input("Enter another code: ").strip()
                while item_code == "":
                    print("Product code cannot be empty")
                    item_code = input("Enter another code: ").strip()
                store_name = input("Enter store name (or same store with new code): ").strip()
                while store_name == "":
                    print("Store name cannot be empty")
                    store_name = input("Enter store name again: ").strip()

                duplicate = False
                for i in range(len(product_codes)):
                    if product_codes[i].lower() == item_code.lower() and product_stores[i].lower() == store_name.lower():
                        duplicate = True
                        break
                for item in data:
                    if str(item.get("code", "")).lower() == item_code.lower() and str(item.get("store", "")).lower() == store_name.lower():
                        duplicate = True
                        break

            quantity = int(input("Enter quantity: "))
            while quantity < 0:
                print("Quantity can't be a negative value")
                quantity = int(input("Enter quantity again: "))

            if allowed_categories:
                print("Available categories:", ", ".join(allowed_categories))
            add_new_cat = input("Add a new category? (y/n): ").strip().lower()
            if add_new_cat == "y" or not allowed_categories:
                new_cat = input("Enter new category name: ").strip().lower()
                while new_cat == "" or new_cat in allowed_categories:
                    if new_cat == "":
                        print("Category name cannot be empty")
                    else:
                        print("This category already exists")
                    new_cat = input("Enter another category name: ").strip().lower()
                allowed_categories.append(new_cat)
                category = new_cat
            else:
                category = input("Enter category: ").strip().lower()
                while category not in allowed_categories:
                    print("Invalid category. Choose from:", ", ".join(allowed_categories))
                    category = input("Enter category again: ").strip().lower()

            product_names.append(item_name)
            product_codes.append(item_code)
            product_prices.append(item_price)
            product_stores.append(store_name)
            product_quantities.append(quantity)
            product_categories.append(category)

            print(
                f"Product: {item_name} | Code: {item_code} | Price: {item_price} | "
                f"Store: {store_name} | Qty: {quantity} | Type: {category}"
            )
            print("+" * 40)

        print("\n" + "*" * 45)
        print("             ALL PRODUCTS")
        print("*" * 45)

        for x in range(len(product_names)):
            print(
                f"Product: {product_names[x]} | Code: {product_codes[x]} | Price: {product_prices[x]} | "
                f"Store: {product_stores[x]} | Qty: {product_quantities[x]} | Type: {product_categories[x]}"
            )
        print("~" * 45)

        products = []
        print("\n" + "=" * 45)
        print("       >>> BUILDING PRODUCTS DICT <<<")
        print("=" * 45)

        for x in range(len(product_names)):
            print("\n" + "-" * 40)
            print(f"          PRODUCT {x + 1} DICT")
            print("-" * 40)
            product = {
                "name": product_names[x],
                "code": product_codes[x],
                "price": product_prices[x],
                "store": product_stores[x],
                "quantity": product_quantities[x],
                "category": product_categories[x]
            }
            products.append(product)
            print(f"Added dict: {product}")
            print("+" * 40)

        data.extend(products)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print("\n" + "*" * 45)
        print("          Final product summary")
        print("*" * 45)
        for p in products:
            print(
                f"Name: {p['name']} | Code: {p['code']} | Price: {p['price']} | "
                f"Store: {p['store']} | Qty: {p['quantity']} | Type: {p['category']}"
            )
        print("~" * 45)

    # 2. Compare Prices
    elif main_choice == "2":
        print("\n" + "=" * 45)
        print("          >>> COMPARE PRICES <<<")
        print("=" * 45)

        if not data:
            print("No products found in products.json.")
            continue

        query = input("Enter product code or name to compare: ").strip().lower()
        matches = []
        for item in data:
            if str(item.get("code", "")).lower() == query or query in str(item.get("name", "")).lower():
                matches.append(item)

        if not matches:
            print("No matching products found.")
        else:
            matches_sorted = sorted(matches, key=lambda x: x["price"])
            print("-" * 45)
            for m in matches_sorted:
                print(f"Store: {m['store']} | Name: {m['name']} | Code: {m['code']} | Price: {m['price']} | Qty: {m['quantity']}")
            print("-" * 45)

            cheapest = matches_sorted[0]
            priciest = matches_sorted[-1]
            total = 0
            for m in matches_sorted:
                total += m["price"]
            avg_price = total / len(matches_sorted)
            diff = priciest["price"] - cheapest["price"]

            print(f"Cheapest : {cheapest['store']} ({cheapest['price']})")
            print(f"Most Exp.: {priciest['store']} ({priciest['price']})")
            print(f"Average  : {avg_price:.2f}")
            print(f"Price Gap: {diff:.2f}")
        print("~" * 45)

    # 3. Search Products
    elif main_choice == "3":
        print("\n" + "=" * 45)
        print("          >>> SEARCH PRODUCTS <<<")
        print("=" * 45)

        if not data:
            print("No products found in products.json.")
            continue

        print("Search by: 1) Name  2) Code  3) Category")
        s_choice = input("Choose (1-3): ").strip()
        keyword = input("Enter search keyword: ").strip().lower()

        results = []
        for item in data:
            if s_choice == "1" and keyword in str(item.get("name", "")).lower():
                results.append(item)
            elif s_choice == "2" and keyword == str(item.get("code", "")).lower():
                results.append(item)
            elif s_choice == "3" and keyword in str(item.get("category", "")).lower():
                results.append(item)

        if not results:
            print("No results found.")
        else:
            print(f"Found {len(results)} item(s):")
            for r in results:
                print(
                    f"Code: {r['code']} | Name: {r['name']} | Store: {r['store']} | "
                    f"Price: {r['price']} | Qty: {r['quantity']} | Category: {r['category']}"
                )
        print("~" * 45)

    # 4. View All Products
    elif main_choice == "4":
        print("\n" + "*" * 45)
        print("          ALL SAVED PRODUCTS")
        print("*" * 45)

        if not data:
            print("No products saved yet.")
        else:
            for idx, item in enumerate(data, start=1):
                print(
                    f"{idx}. Name: {item['name']} | Code: {item['code']} | Price: {item['price']} | "
                    f"Store: {item['store']} | Qty: {item['quantity']} | Type: {item['category']}"
                )
        print("~" * 45)

    # 5. Update / Delete Product
    elif main_choice == "5":
        print("\n" + "=" * 45)
        print("        >>> UPDATE / DELETE PRODUCT <<<")
        print("=" * 45)

        if not data:
            print("No products saved yet.")
            continue

        code_target = input("Enter product code: ").strip().lower()
        store_target = input("Enter store name: ").strip().lower()

        found_index = -1
        for i in range(len(data)):
            if str(data[i].get("code", "")).lower() == code_target and str(data[i].get("store", "")).lower() == store_target:
                found_index = i
                break

        if found_index == -1:
            print("Record not found.")
        else:
            print("1. Update price & quantity")
            print("2. Delete record")
            action = input("Choose (1-2): ").strip()

            if action == "1":
                new_price = float(input("Enter new price: "))
                while new_price < 0:
                    print("Price can't be a negative value")
                    new_price = float(input("Enter new price again: "))

                new_qty = int(input("Enter new quantity: "))
                while new_qty < 0:
                    print("Quantity can't be a negative value")
                    new_qty = int(input("Enter new quantity again: "))

                data[found_index]["price"] = new_price
                data[found_index]["quantity"] = new_qty

                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4)
                print("Record updated successfully.")

            elif action == "2":
                removed = data.pop(found_index)
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4)
                print(f"Deleted: {removed['name']} ({removed['store']})")
            else:
                print("Invalid action.")
        print("~" * 45)

    # 6. Exit
    elif main_choice == "6":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1 to 6.")