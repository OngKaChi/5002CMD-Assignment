# inventory_system.py

import time
from Baby_Product import inventory, BabyProduct, products
from Hash_Table import HashTable

def menu():
    print("\n======================================")
    print("===== Baby Shop Inventory System =====")
    print("======================================")
    print("1. Insert Product")
    print("2. Search Product")
    print("3. Edit Product")
    print("4. Delete Product")
    print("5. Compare Performance (Hash Table vs Array)")
    print("6. Average Performance Test (20, 50, 100)")
    print("7. Exit")
    print("======================================")

def display_product(product):
    print("\nProduct Details:")
    print("======================================")
    print(f"  ID: {product.product_id}")
    print(f"  Name: {product.name}")
    print(f"  Category: {product.category}")
    print(f"  Price: RM{product.price:.2f}")
    print(f"  Stock: {product.stock}")
    print("======================================")

def performance_test(sample_size):
    """Helper function to test average search times for Hash Table vs Array."""
    table = HashTable(10)
    array = []

    # Insert all products into both structures
    for p in products:
        table.insert(p.product_id, p)
        array.append(p)

    total_hash_time = 0
    total_array_time = 0

    # Use only the first N products as test targets
    test_data = products[:sample_size]

    for p in test_data:
        # Hash Table Search
        start_time = time.time()
        _ = table.search(p.product_id)
        total_hash_time += (time.time() - start_time) * 1000  # milliseconds

        # Array Search
        start_time = time.time()
        for item in array:
            if item.product_id == p.product_id:
                break
        total_array_time += (time.time() - start_time) * 1000

    avg_hash = total_hash_time / sample_size
    avg_array = total_array_time / sample_size

    print(f"\n--- Average Search Time for {sample_size} Products ---")
    print(f"Hash Table Average: {avg_hash:.6f} ms")
    print(f"Array Average:      {avg_array:.6f} ms")
    print("--------------------------------------------")

    if avg_hash < avg_array:
        print("Hash Table is faster on average.\n")
    else:
        print("Array search is faster this time.\n")

def main():
    choice = 0
    while choice != '7':
        menu()
        choice = input("Enter choice: ")

        # INSERT
        if choice == '1':
            print("\n======================================")
            pid = int(input("Enter Product ID: "))
            name = input("Enter Name: ")
            category = input("Enter Category: ")
            price = float(input("Enter Price (RM): "))
            stock = int(input("Enter Stock Quantity: "))
            print("======================================")

            product = BabyProduct(pid, name, category, price, stock)
            inventory.insert(pid, product, allow_update=False)

        # SEARCH
        elif choice == '2':
            pid = int(input("\nEnter Product ID to search: "))
            result = inventory.search(pid)
            if result:
                print("Product Found:")
                display_product(result)
            else:
                print("Product not found.")

        # EDIT
        elif choice == '3':
            pid = int(input("Enter Product ID to edit: "))
            result = inventory.search(pid)
            if result:
                print("Current details:")
                display_product(result)

                print("\nEnter new details (press Enter to skip a field):")
                new_name = input(f"Name [{result.name}]: ") or result.name
                new_category = input(f"Category [{result.category}]: ") or result.category
                new_price = input(f"Price [{result.price}]: ")
                new_stock = input(f"Stock [{result.stock}]: ")

                # Keep old value if user pressed Enter
                result.name = new_name
                result.category = new_category
                result.price = float(new_price) if new_price else result.price
                result.stock = int(new_stock) if new_stock else result.stock

                inventory.insert(pid, result, allow_update=True)  # re-insert (update)
            else:
                print("Product not found.")

        # DELETE
        elif choice == '4':
            pid = int(input("Enter Product ID to delete: "))
            result = inventory.search(pid)
            if result:
                confirm = input(f"Are you sure you want to delete '{result.name}'? (y/n): ").lower()
                if confirm == 'y':
                    inventory.delete(pid)
                    print("Product deleted successfully.")
                else:
                    print("Deletion cancelled.")
            else:
                print("Product not found.")

        # INDIVIDUAL PERFORMANCE COMPARISON
        elif choice == '5':
            print("\nRunning performance comparison...")

            # Create test data
            table = HashTable(10)
            array = []

            for p in products:
                table.insert(p.product_id, p)
                array.append(p)

            target = int(input("Enter Product ID to test search (1-100): "))

            # Hash Table Search
            start_time = time.time()
            result1 = table.search(target)
            hash_time = (time.time() - start_time) * 1000  # milliseconds

            # Array Search
            start_time = time.time()
            result2 = None
            for item in array:
                if item.product_id == target:
                    result2 = item
                    break
            array_time = (time.time() - start_time) * 1000

            print(f"\nHash Table Search Time: {hash_time:.6f} ms | Found: {result1}")
            print(f"Array Search Time: {array_time:.6f} ms | Found: {result2}")

            print("\nResult:")
            if hash_time < array_time:
                print("The Hash Table was faster this time.")
            elif hash_time > array_time:
                print("The Array Table was faster this time.")
            else:
                print("Both getting the same search time.")

        elif choice == '6':
            print("\nRunning average performance test...")
            performance_test(20)
            performance_test(50)
            performance_test(100)

        # EXIT
        elif choice == '7':
            print("Exiting System. Goodbye!")

        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()