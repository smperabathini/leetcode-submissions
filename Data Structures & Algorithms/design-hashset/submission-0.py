class MyHashSet:
    def __init__(self):
        self.arr = [[] for i in range(100)]
    def add(self, key: int) -> None:
        temp = self.arr[key % len(self.arr)]
        if key in temp:
            return
        self.arr[key % len(self.arr)].append(key)

    def remove(self, key: int) -> None:
        temp = self.arr[key % len(self.arr)]
        for i in range(len(temp)):
            if temp[i] == key:
                del self.arr[key % len(self.arr)][i]    
                return  

    def contains(self, key: int) -> bool:
        temp = self.arr[key % len(self.arr)]
        for i in range(len(temp)):
            if temp[i] == key:
                return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)