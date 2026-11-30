
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0

        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1

        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return float(total)



cashier = Cashier(3, 50, 
                  [1, 2, 3, 4, 5, 6, 7],
                  [100, 200, 300, 400, 300, 200, 100])

print(cashier.getBill([1, 2], [1, 2]))  # 500.0
print(cashier.getBill([3, 7], [10, 10]))  # 4000.0
print(cashier.getBill([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]))  # 800.0