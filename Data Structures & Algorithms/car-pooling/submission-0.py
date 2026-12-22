class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []
        for numP, fr, to in trips:
            events.append((fr, numP))
            events.append((to, -numP))
        events.sort()
        passengers = 0
        for _, change in events:
            passengers += change
            if passengers > capacity:
                return False
        return True