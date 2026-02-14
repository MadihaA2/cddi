# Example: T(n) = T(n-1) + 1

def recurrence(n):
    if n == 0:
        return 0
    return recurrence(n-1) + 1

print(recurrence(5))
