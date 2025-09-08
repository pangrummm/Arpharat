#!/usr/bin/env python3
from test import Dog

joh = Dog(100, 50, "green", 100)
bob = Dog(10, 20, "red", 100)

print("E-Bob:", bob.energy)
print("E-Joh:", joh.energy)

bob.walk(2)
bob.eat(4)

print("E-Bob:", bob.energy)

joh.eat(5)
print("E-Joh:", joh.energy)

