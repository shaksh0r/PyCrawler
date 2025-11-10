class temp:
    __slots__ = ('a')
    def __init__(self,a):
        object.__setattr__(self,"a",a)

    def __setattr__(self, key, value):
        raise AttributeError(f"{self.__class__.__name__} is immutable")

    def __eq__(self, other):
        if isinstance(other,temp):
            return self.a == other.a

    def __hash__(self):
        return hash(self.a)


one = temp(1)
two = temp(1)

print(hash(one) == hash(two))