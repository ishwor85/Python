# Question 14 - Temperature List

def temperature_info(temperatures):
    print("First temperature:", temperatures[0])
    print("Last temperature:", temperatures[-1])
    print("Total number of temperature values:", len(temperatures))
    temperatures.append(31)
    print("Updated list:", temperatures)


temperatures = [25, 28, 30, 27, 29]
temperature_info(temperatures)
