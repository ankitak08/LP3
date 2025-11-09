# Fractional Knapsack Problem using Greedy Method

def fractional_knapsack(values, weights, capacity):
    n = len(values)
    items = []
    
    # Step 1: Calculate value/weight ratio
    for i in range(n):
        ratio = values[i] / weights[i]
        items.append((ratio, values[i], weights[i]))
    
    # Step 2: Sort items by ratio (descending)
    items.sort(reverse=True)
    
    total_value = 0.0
    remaining_capacity = capacity
    
    # Step 3: Pick items greedily
    for ratio, value, weight in items:
        if remaining_capacity >= weight:
            # Take the whole item
            total_value += value
            remaining_capacity -= weight
        else:
            # Take the fractional part
            fraction = remaining_capacity / weight
            total_value += value * fraction
            remaining_capacity = 0
            break  # Knapsack is full
    
    return total_value


# ---- Main Program ----
n = int(input("Enter number of items: "))
values = []
weights = []

for i in range(n):
    val = float(input(f"Enter value of item {i+1}: "))
    wt = float(input(f"Enter weight of item {i+1}: "))
    values.append(val)
    weights.append(wt)

capacity = float(input("Enter capacity of knapsack: "))

max_value = fractional_knapsack(values, weights, capacity)
print("\nMaximum total value in Knapsack =", round(max_value, 2))
