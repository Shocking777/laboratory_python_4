class Stack:
    """
    Реализует стек по принципу LIFO — последний добавленный элемент извлекается первым.
    """
    def __init__(self):
        self.items = []

    def add(self,number):
        return self.items.append(number)

    def delete(self):
        return self.items.pop(-1)

    def last(self):
        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)




