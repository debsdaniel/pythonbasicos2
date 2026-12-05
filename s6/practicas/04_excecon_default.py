d = 0
r = 100
try:
    r = 45 / d
except ZeroDivisionError:
    print("Error por division entre cero")
finally:
    r = 0

print(r)