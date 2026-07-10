#!/usr/bin/env python3

integrantes = [
    "Nicolas Quintanilla",
    "Jeremy Velasquez"
]

print("Integrantes del grupo - Examen Transversal DRY7122")
print("-" * 55)

for numero, integrante in enumerate(integrantes, start=1):
    print(f"{numero}. {integrante}")
