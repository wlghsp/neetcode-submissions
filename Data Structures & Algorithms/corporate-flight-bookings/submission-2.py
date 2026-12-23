class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        limit = 20000
        diff = [0] * (limit + 2)
        for first, last, seats in bookings:
            for i in range(first, last + 1):
                diff[i] += seats
        return [seats for seats in diff[1: n + 1]]
