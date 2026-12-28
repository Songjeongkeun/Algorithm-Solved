import sys


LIMIT = 1_000_000_001


def minimum_cost(market, recipes):
    costs = market.copy()

    for _ in range(len(recipes)):
        changed = False

        for product, ingredients in recipes:
            candidate = 0

            for amount, ingredient in ingredients:
                price = costs.get(ingredient)
                if price is None:
                    break
                candidate = min(LIMIT, candidate + amount * price)
            else:
                if candidate < costs.get(product, LIMIT + 1):
                    costs[product] = candidate
                    changed = True

        if not changed:
            break

    return costs.get("LOVE", -1)


def solve():
    tokens = iter(sys.stdin.read().split())
    n = int(next(tokens))
    m = int(next(tokens))
    market = {}

    for _ in range(n):
        name = next(tokens)
        market[name] = int(next(tokens))

    recipes = []
    for _ in range(m):
        product, expression = next(tokens).split("=")
        ingredients = [
            (int(term[0]), term[1:])
            for term in expression.split("+")
        ]
        recipes.append((product, ingredients))

    print(minimum_cost(market, recipes))


if __name__ == "__main__":
    solve()
