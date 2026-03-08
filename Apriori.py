#SOLOMON, RUBY JEAN B.
#BSCS-3A
#APRIORI ALGORITHM

from itertools import combinations


def get_frequent_itemsets(transactions, min_support):
    items = set().union(*transactions)
    freq_itemsets = {}

    for i in range(1, len(items)+1):
        for combo in combinations(items, i):
            count = sum(1 for t in transactions if set(combo).issubset(t))
            if count >= min_support:
                freq_itemsets[combo] = count

    return freq_itemsets


# -------------------------------
# EXAMPLE 1: Grocery Store
# -------------------------------

print("=" * 50)
print("EXAMPLE 1: Grocery Store Basket Analysis")
print("=" * 50)

transactions1 = [
    {'milk', 'bread', 'butter'},
    {'bread', 'butter'},
    {'milk', 'bread'},
    {'milk', 'butter'},
    {'bread', 'butter'}
]

min_support = 2

result1 = get_frequent_itemsets(transactions1, min_support)

for itemset, support in result1.items():
    print(itemset, ":", support)


# -------------------------------
# EXAMPLE 2: Bouquet Shop Purchases
# -------------------------------

print("\n" + "=" * 50)
print("EXAMPLE 2: Bouquet Shop Purchases")
print("=" * 50)

transactions2 = [
    {'roses', 'tulips', 'baby_breath'},
    {'roses', 'sunflowers'},
    {'tulips', 'baby_breath'},
    {'roses', 'tulips'},
    {'sunflowers', 'baby_breath'},
    {'roses', 'baby_breath'},
    {'roses', 'tulips', 'baby_breath'}
]

result2 = get_frequent_itemsets(transactions2, min_support)

for itemset, support in result2.items():
    print(itemset, ":", support)