#!/usr/bin/env python3
"""hash_table — Hash table with separate chaining, from scratch. Zero deps."""

class HashTable:
    def __init__(self, capacity=16, load_factor=0.75):
        self.capacity = capacity
        self.load_factor = load_factor
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _hash(self, key):
        h = 0
        for ch in str(key):
            h = (h * 31 + ord(ch)) & 0xFFFFFFFF
        return h % self.capacity

    def put(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, value)
                return
        self.buckets[idx].append((key, value))
        self.size += 1
        if self.size > self.capacity * self.load_factor:
            self._resize()

    def get(self, key, default=None):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return default

    def delete(self, key):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx].pop(i)
                self.size -= 1
                return True
        return False

    def _resize(self):
        old = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old:
            for k, v in bucket:
                self.put(k, v)

    def keys(self):
        return [k for b in self.buckets for k, v in b]

    def __contains__(self, key):
        return self.get(key) is not None

    def __len__(self):
        return self.size

def main():
    ht = HashTable(4)
    data = {"apple": 1, "banana": 2, "cherry": 3, "date": 4, "elderberry": 5, "fig": 6}
    for k, v in data.items():
        ht.put(k, v)
    print(f"HashTable (size={len(ht)}, capacity={ht.capacity}):")
    for k in sorted(ht.keys()):
        print(f"  {k}: {ht.get(k)}")
    ht.delete("cherry")
    print(f"\nAfter delete('cherry'): 'cherry' in ht = {'cherry' in ht}")
    print(f"Bucket distribution: {[len(b) for b in ht.buckets]}")

if __name__ == "__main__":
    main()
