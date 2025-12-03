print("a. Work Done = Force × Distance                         (W = F × d)")
print("b. Power = Work / Time                                  (P = W / t)")
print("c. Pressure = Force / Area                              (P = F / A)")
print("d. Density = Mass / Volume                              (ρ = m / V)")
print("e. Frequency = 1 / Period                               (f = 1 / T)")

selected_formula = input("\nWhich formula would you like to use?\nEnter a letter between a–e: ")

if selected_formula.lower() == 'a':
    force = float(input("Enter force (N): "))
    distance = float(input("Enter distance (m): "))
    work = force * distance
    print("Work Done =", str(work) + " J")

elif selected_formula.lower() == 'b':
    work = float(input("Enter work done (J): "))
    time = float(input("Enter time (s): "))
    power = work / time
    print("Power =", str(power) + " W")

elif selected_formula.lower() == 'c':
    force = float(input("Enter force (N): "))
    area = float(input("Enter area (m²): "))
    pressure = force / area
    print("Pressure =", str(pressure) + " Pa")

elif selected_formula.lower() == 'd':
    mass = float(input("Enter mass (kg): "))
    volume = float(input("Enter volume (m³): "))
    density = mass / volume
    print("Density =", str(density) + " kg/m³")

elif selected_formula.lower() == 'e':
    period = float(input("Enter period (s): "))
    frequency = 1 / period
    print("Frequency =", str(frequency) + " Hz")

else:
    print("Invalid choice!\nPlease enter a letter between a and e.")