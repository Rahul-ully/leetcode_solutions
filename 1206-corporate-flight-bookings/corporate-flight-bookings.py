class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        x=[0]*(n+1)
        for first,last,seats in bookings:
            x[first-1]+=seats
            x[last]-=seats
        for i in range(1,n):
            x[i]+=x[i-1]
        return x[:n]
        