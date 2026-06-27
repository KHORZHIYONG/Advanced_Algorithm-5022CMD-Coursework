import time


# 2. Entity Class for Pharmacy Products
class Medicine:
    def __init__(self, item_id, name, item_type, price):
        self.item_id = item_id
        self.name = name
        self.item_type = item_type
        self.price = price

    def __str__(self):
        return f"ID: {self.item_id} | Name: {self.name} | Type: {self.item_type} | Price: ${self.price:.2f}"


# 1. Hash Table with Linear Probing
class HashTable:
    def __init__(self, size):
        self.size = size
        # Array-based bucket structure initialized with None
        self.table = [None] * size
        self.keys = [None] * size

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, data):
        index = self.hash_function(key)

        # Linear Probing for collision resolution
        while self.table[index] is not None:
            if self.keys[index] == key:
                # Update existing
                self.table[index] = data
                return
            index = (index + 1) % self.size

        self.keys[index] = key
        self.table[index] = data

    def search(self, key):
        index = self.hash_function(key)
        start_index = index

        while self.table[index] is not None:
            if self.keys[index] == key:
                return self.table[index]
            index = (index + 1) % self.size
            if index == start_index:  # Full loop check
                break
        return None

    def display(self):
        print("\n--- Current Inventory ---")
        for i in range(self.size):
            if self.table[i] is not None:
                print(f"Bucket {i}: {self.table[i]}")


# 4. Performance Comparison
def performance_comparison(hash_table, array_list):
    search_keys = [101, 105, 110, 999]  # 999 is non-existing

    print("\n--- Performance Comparison ---")

    # Hash Table Search Time
    start_ht = time.perf_counter_ns()
    for key in search_keys:
        hash_table.search(key)
    end_ht = time.perf_counter_ns()

    # Array Search Time
    start_arr = time.perf_counter_ns()
    for key in search_keys:
        for item in array_list:
            if item.item_id == key:
                break
    end_arr = time.perf_counter_ns()

    print(f"Hash Table Search Time: {end_ht - start_ht} ns")
    print(f"1D Array Search Time: {end_arr - start_arr} ns")


# 3. Command-Line Pharmacy Inventory System
def main():
    ht = HashTable(20)  # Defined size of hash table
    array_list = []

    # Predefined sample records
    samples = [
        Medicine(101, "Paracetamol", "Tablets", 5.99),
        Medicine(102, "Cough Syrup X", "Syrup", 8.50),
        Medicine(103, "Vitamin C", "Supplements", 15.00),
        Medicine(104, "Ibuprofen", "Tablets", 7.20),
        Medicine(105, "Iron Pills", "Supplements", 12.30)
    ]

    for med in samples:
        ht.insert(med.item_id, med)
        array_list.append(med)

    while True:
        print("\n=== Pharmacy Inventory System ===")
        print("1. Display Inventory")
        print("2. Insert New Medicine")
        print("3. Search Medicine")
        print("4. Run Performance Comparison")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            ht.display()
        elif choice == '2':
            try:
                m_id = int(input("Enter ID: "))
                name = input("Enter Name: ")
                m_type = input("Enter Type (e.g., Tablets, Syrup): ")
                price = float(input("Enter Price: "))
                new_med = Medicine(m_id, name, m_type, price)
                ht.insert(m_id, new_med)
                array_list.append(new_med)
                print("Inserted successfully!")
            except ValueError:
                print("Invalid input. Try again.")
        elif choice == '3':
            try:
                s_id = int(input("Enter ID to search: "))
                result = ht.search(s_id)
                if result:
                    print("Found:", result)
                else:
                    print("Medicine not found.")
            except ValueError:
                print("Invalid ID.")
        elif choice == '4':
            performance_comparison(ht, array_list)
        elif choice == '5':
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()