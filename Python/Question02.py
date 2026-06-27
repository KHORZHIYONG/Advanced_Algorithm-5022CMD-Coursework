import time


# 2. Transaction Entity Class
class Transaction:
    def __init__(self, transactionID, customerName, productName, amount, transactionDate):
        self.transactionID = transactionID
        self.customerName = customerName
        self.productName = productName
        self.amount = amount
        self.transactionDate = transactionDate

    def __str__(self):
        return f"[{self.transactionID}] {self.customerName} bought {self.productName} for ${self.amount:.2f} on {self.transactionDate}"


# 1. Divide and Conquer: Merge Sort
def merge_sort(arr):
    if len(arr) > 1:
        # Divide step
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Conquer step (recursive)
        merge_sort(left_half)
        merge_sort(right_half)

        # Combine step
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i].transactionID < right_half[j].transactionID:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


# 1. Divide and Conquer: Binary Search
def binary_search(arr, target_id):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid].transactionID == target_id:
            return arr[mid]
        elif arr[mid].transactionID < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


# Linear Search for Comparison
def linear_search(arr, target_id):
    for item in arr:
        if item.transactionID == target_id:
            return item
    return None


def main():
    # 3. Minimum 10 unsorted records
    dataset = [
        Transaction(502, "Alice", "Laptop", 1200.00, "2026-06-01"),
        Transaction(105, "Bob", "Mouse", 25.50, "2026-06-02"),
        Transaction(991, "Charlie", "Keyboard", 75.00, "2026-06-03"),
        Transaction(234, "Diana", "Monitor", 300.00, "2026-06-04"),
        Transaction(777, "Eve", "Webcam", 60.00, "2026-06-05"),
        Transaction(111, "Frank", "Headset", 45.00, "2026-06-06"),
        Transaction(456, "Grace", "Microphone", 110.00, "2026-06-07"),
        Transaction(888, "Heidi", "Desk", 250.00, "2026-06-08"),
        Transaction(333, "Ivan", "Chair", 150.00, "2026-06-09"),
        Transaction(605, "Judy", "Cable", 15.00, "2026-06-10")
    ]

    is_sorted = False

    # 5. Menu-driven program
    while True:
        print("\n=== Transaction Management System ===")
        print("1. Display all transactions")
        print("2. Sort transactions (Merge Sort)")
        print("3. Search transaction (Binary Search)")
        print("4. Search transaction (Linear Search)")
        print("5. Performance Comparison (Merge Sort vs Binary Search)")
        print("6. Exit")
        choice = input("Enter choice (1-6): ")

        if choice == '1':
            print("\n--- All Transactions ---")
            for t in dataset:
                print(t)

        elif choice == '2':
            print("\n--- Before Sorting ---")
            for t in dataset:
                print(t)

            merge_sort(dataset)
            is_sorted = True

            print("\n--- After Sorting ---")
            for t in dataset:
                print(t)

        elif choice == '3':
            if not is_sorted:
                print("\nPlease sort the data first (Option 2) before using Binary Search.")
                continue
            try:
                t_id = int(input("Enter Transaction ID to search: "))
                result = binary_search(dataset, t_id)
                if result:
                    print("Transaction Found:", result)
                else:
                    print("Transaction not found. (Non-existing transaction)")
            except ValueError:
                print("Invalid ID format.")

        elif choice == '4':
            try:
                t_id = int(input("Enter Transaction ID to search: "))
                result = linear_search(dataset, t_id)
                if result:
                    print("Transaction Found:", result)
                else:
                    print("Transaction not found.")
            except ValueError:
                print("Invalid ID format.")

        elif choice == '5':
            # Creating dummy data for testing execution time
            dummy_data = dataset.copy()

            # Measure Merge Sort
            start_ms = time.perf_counter_ns()
            merge_sort(dummy_data)
            end_ms = time.perf_counter_ns()

            # Measure Binary Search (requires sorted data)
            target = dummy_data[-1].transactionID
            start_bs = time.perf_counter_ns()
            binary_search(dummy_data, target)
            end_bs = time.perf_counter_ns()

            print(f"\nMerge Sort Execution Time: {end_ms - start_ms} ns")
            print(f"Binary Search Execution Time: {end_bs - start_bs} ns")
            print(
                "Note: Sorting processes the whole array, while Binary Search halves it, making sorting naturally take longer.")

        elif choice == '6':
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()