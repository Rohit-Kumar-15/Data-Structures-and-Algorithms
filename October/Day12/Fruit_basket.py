from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        start = 0
        max_len = 0
        fruit_count = defaultdict(int)

        for end in range(len(fruits)):
            fruit_count[fruits[end]] += 1

            while len(fruit_count) > 2:
                fruit_count[fruits[start]] -= 1
                if fruit_count[fruits[start]] == 0:
                    del fruit_count[fruits[start]]
                start += 1

            max_len = max(max_len, end - start + 1)

        return max_len

    def totalFruit(self, fruits: list[int]) -> int:
        basket = {}
        l = 0
        maxi = 0
        for r in range(len(fruits)):
            if fruits[r] not in basket:
                basket[fruits[r]] = 1
            else:
                basket[fruits[r]] += 1
            
            while len(basket) > 2:
                basket[fruits[l]] -= 1
                if basket[fruits[l]] == 0:
                    del basket[fruits[l]]
                l += 1
            
            maxi = max(maxi, r-l+1)
        return maxi