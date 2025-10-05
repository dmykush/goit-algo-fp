items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

# Жадібний алгоритм
def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories']/x[1]['cost'], reverse=True)
    total_cost = 0
    selected = []
    for name, info in sorted_items:
        if total_cost + info['cost'] <= budget:
            selected.append(name)
            total_cost += info['cost']
    return selected

# Динамічне програмування
def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)
    dp = [[0]*(budget+1) for _ in range(n+1)]
    for i in range(1, n+1):
        cost = items[names[i-1]]['cost']
        calories = items[names[i-1]]['calories']
        for w in range(budget+1):
            if cost <= w:
                if dp[i-1][w] < dp[i-1][w-cost] + calories:
                    dp[i][w] = dp[i-1][w-cost] + calories
                else:
                    dp[i][w] = dp[i-1][w]
            else:
                dp[i][w] = dp[i-1][w]
    # Відновлення вибору
    res = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            res.append(names[i-1])
            w -= items[names[i-1]]['cost']
    return res[::-1]

# Приклад використання для бюджету = 100
budget = 100
print("Greedy:", greedy_algorithm(items, budget))
print("DP:", dynamic_programming(items, budget))
