class TwoSum:
    def __init__(self):
        self.counts = {}
        self.sums = set()

    def add(self, number: int) -> None:
        for x in self.counts:
            self.sums.add(x + number)
        if number in self.counts:
            self.sums.add(number * 2)
        self.counts[number] = self.counts.get(number, 0) + 1    
    
    def find(self, value: int) -> bool:
        return value in self.sums
