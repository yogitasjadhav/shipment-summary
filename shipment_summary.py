import csv

# Set the warehouse names and create dictionaries for storing results.
warehouses = ["Chennai", "Madurai", "Pune"]
shipped_revenue = {warehouse: 0.0 for warehouse in warehouses}
pending_orders = {warehouse: 0 for warehouse in warehouses}
cancelled_orders = 0


# Read the CSV file and calculate the order details.
def process_orders(filename):
    global cancelled_orders

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            warehouse = row["warehouse"]
            status = row["status"]
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])

            # Calculate revenue for shipped orders.
            if status == "Shipped":
                revenue = quantity * unit_price

                if warehouse not in shipped_revenue:
                    shipped_revenue[warehouse] = 0.0

                shipped_revenue[warehouse] += revenue

            # Count pending orders for each warehouse.
            elif status == "Pending":
                if warehouse not in pending_orders:
                    pending_orders[warehouse] = 0

                pending_orders[warehouse] += 1

            # Count cancelled orders.
            elif status == "Cancelled":
                cancelled_orders += 1


# Find the warehouse with the most pending orders.
def find_most_pending():
    warehouse = max(
        sorted(pending_orders),
        key=lambda w: pending_orders[w]
    )

    return warehouse, pending_orders[warehouse]


# Calculate the total revenue from all shipped orders.
def calculate_total_revenue():
    return sum(shipped_revenue.values())


# Display the results and save them to a text file.
def display_and_save():
    total_revenue = calculate_total_revenue()
    warehouse, count = find_most_pending()

    # Create the summary lines in the required order.
    lines = ["Shipped revenue by warehouse:"]

    for name in sorted(shipped_revenue):
        lines.append(
            f"{name}: Rs {shipped_revenue[name]:.2f}"
        )

    lines.append(f"Orders cancelled: {cancelled_orders}")

    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    lines.append(f"Total shipped revenue: Rs {total_revenue:.2f}")

    # Print each summary line on the screen.
    for line in lines:
        print(line)

    # Save the same summary lines to summary.txt.
    with open("summary.txt", "w") as file:
        for line in lines:
            file.write(line + "\n")


# Run the program.
if __name__ == "__main__":
    process_orders("orders.csv")
    display_and_save()
