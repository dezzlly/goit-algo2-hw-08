
import random
import time

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.order = []
    
    def get(self, key):
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.capacity:
            oldest = self.order.pop(0)
            del self.cache[oldest]
        
        self.cache[key] = value
        self.order.append(key)
    
    def keys(self):
        return list(self.cache.keys())
    
    def remove(self, key):
        if key in self.cache:
            del self.cache[key]
            self.order.remove(key)

cache = LRUCache(1000)

def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% запитів — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:                             # 5% — випадкові діапазони
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries

def range_sum_no_cache(array, left, right):
    return sum(array[left:right+1])

def update_no_cache(array, index, value):
    array[index] = value

def range_sum_with_cache(array, left, right):
    key = (left, right)
    result = cache.get(key)
    if result == -1:
        result = sum(array[left:right+1])
        cache.put(key, result)
    return result

def update_with_cache(array, index, value):
    array[index] = value
    keys_to_remove = []
    for key in cache.keys():
        left, right = key
        if left <= index <= right:
            keys_to_remove.append(key)
    for key in keys_to_remove:
        cache.remove(key)

if __name__ == "__main__":
    n = 100000
    q = 50000
    
    array = [random.randint(1, 100) for _ in range(n)]
    queries = make_queries(n, q)
    
    # Без кешу
    array1 = array.copy()
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(array1, query[1], query[2])
        else:
            update_no_cache(array1, query[1], query[2])
    time_no_cache = time.time() - start
    
    # З кешем
    array2 = array.copy()
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_with_cache(array2, query[1], query[2])
        else:
            update_with_cache(array2, query[1], query[2])
    time_with_cache = time.time() - start
    
    speedup = time_no_cache / time_with_cache
    print(f"Без кешу :  {time_no_cache:5.2f} c")
    print(f"LRU-кеш  :  {time_with_cache:5.2f} c  (прискорення ×{speedup:.1f})")
