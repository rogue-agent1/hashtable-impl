#!/usr/bin/env python3
"""hash_table - Hash table implementation with chaining and open addressing."""
import sys, time, random

class ChainedHashTable:
    def __init__(self, size=16):
        self.size=size; self.buckets=[[] for _ in range(size)]; self.count=0
    def _hash(self, key): return hash(key) % self.size
    def put(self, key, val):
        idx=self._hash(key)
        for i,(k,v) in enumerate(self.buckets[idx]):
            if k==key: self.buckets[idx][i]=(key,val); return
        self.buckets[idx].append((key,val)); self.count+=1
        if self.count>self.size*0.75: self._resize()
    def get(self, key):
        for k,v in self.buckets[self._hash(key)]:
            if k==key: return v
        return None
    def delete(self, key):
        idx=self._hash(key)
        for i,(k,v) in enumerate(self.buckets[idx]):
            if k==key: self.buckets[idx].pop(i); self.count-=1; return True
        return False
    def _resize(self):
        old=self.buckets; self.size*=2; self.buckets=[[] for _ in range(self.size)]; self.count=0
        for bucket in old:
            for k,v in bucket: self.put(k,v)
    def stats(self):
        lens=[len(b) for b in self.buckets]
        used=sum(1 for b in self.buckets if b)
        return {'size':self.size,'count':self.count,'load':f'{self.count/self.size:.2f}',
                'used_buckets':used,'max_chain':max(lens),'avg_chain':f'{sum(lens)/max(used,1):.2f}'}

def bench(n=100000):
    ht=ChainedHashTable()
    start=time.time()
    for i in range(n): ht.put(f"key_{i}",i)
    ins=time.time()-start
    start=time.time()
    for i in range(n): ht.get(f"key_{random.randint(0,n-1)}")
    look=time.time()-start
    print(f"  {n:,} inserts: {ins*1000:.0f}ms")
    print(f"  {n:,} lookups: {look*1000:.0f}ms")
    import json; print(f"  {json.dumps(ht.stats())}")

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo':
        ht=ChainedHashTable(8)
        for k,v in [('name','Rogue'),('type','AI'),('age',1),('lang','Python')]:
            ht.put(k,v); print(f"  put({k}, {v})")
        print(f"\n  get('name'): {ht.get('name')}")
        print(f"  get('missing'): {ht.get('missing')}")
        import json; print(f"  stats: {json.dumps(ht.stats())}")
    elif args[0]=='bench': bench(int(args[1]) if len(args)>1 else 100000)

if __name__=='__main__': main()
