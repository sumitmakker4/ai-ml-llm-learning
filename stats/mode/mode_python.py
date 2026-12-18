def calculate_mode(data):
    frequency = {}
    for value in data:
        if value in frequency:
            frequency[value] += 1
        else:
            frequency[value] = 1

    max_frequency = max(frequency.values())

    modes = []
    for value, count in frequency.items():
        if max_frequency == count:
            modes.append(value)
    return modes

numbers = [10, 20, 20, 40, 40, 20, 50]

print('Modes :',calculate_mode(numbers))
