class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i: int, delta: int) -> None:
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def query(self, i: int) -> int:
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        ft = FenwickTree(n + 1)
        
        for first, last, seats in bookings:
            # 변화량 기록
            ft.update(first, seats)
            ft.update(last + 1, -seats) 

        # 각 항공편의 예약 좌석 수 계산
        return [ft.query(i) for i in range(1, n + 1)]