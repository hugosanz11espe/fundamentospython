horas_trabajadas = float(input("Introduce las horas trabajadas: "))
tarifa_hora = float(input("Introduce cuánto cobras por hora (€): "))

if horas_trabajadas > 36:
    horas_normales = 36
    horas_extra = horas_trabajadas - 36
    importe_total = (horas_normales * tarifa_hora) + (horas_extra * (tarifa_hora + 2))
else:
    horas_extra = 0
    importe_total = horas_trabajadas * tarifa_hora

print("\n--- Resumen del pago ---")
print(f"Horas trabajadas: {horas_trabajadas}")
print(f"Horas extra realizadas: {horas_extra}")
print(f"Importe total a cobrar: {importe_total:.2f} €")
