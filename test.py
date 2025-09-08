#!/usr/bin/env python3

class Dog:
    def __init__(self, a, s, c, e):
        self.age = a
        self.size = s
        self.color = c
        self.energy = e  # แก้จาก self.engergy → self.energy

    def walk(self, step):
        self.energy = self.energy - step

    def eat(self, unit):
        self.energy = self.energy + unit


