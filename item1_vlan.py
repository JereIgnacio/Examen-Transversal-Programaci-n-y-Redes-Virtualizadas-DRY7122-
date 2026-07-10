#!/usr/bin/env python3

def clasificar_vlan(vlan: int) -> str:
    if 1 <= vlan <= 1005:
        return "VLAN de rango normal"
    elif 1006 <= vlan <= 4094:
        return "VLAN de rango extendido"
    elif vlan == 0 or vlan == 4095:
        return "VLAN reservada, no utilizable para configuración normal"
    else:
        return "Número fuera del rango válido de VLAN"

try:
    vlan = int(input("Ingrese el número de VLAN: "))
    print(f"Resultado: {clasificar_vlan(vlan)}")
except ValueError:
    print("Error: debe ingresar un número entero.")
