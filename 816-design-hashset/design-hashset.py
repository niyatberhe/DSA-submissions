class KeyNotFoundError(Exception):
    pass
class MyHashSet:

    def __init__(self):
        self.data=[]

    def add(self, key: int) -> None:
        if key in self.data:
            pass
        else:
            self.data.append(key)

    def remove(self, key: int) -> None:
        self.data=[val for val in self.data if val!=key]

    def contains(self, key: int) -> bool:
        return key in self.data


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)