def calulate_median(data) :
    sorted_data = sorted(data)

    no_of_salaries = len(sorted_data)

    if no_of_salaries % 2 == 1:
        middle = no_of_salaries // 2
        return sorted_data[middle]
    else:
        first_middle = no_of_salaries // 2 -1
        second_middle = no_of_salaries // 2
        return (sorted_data[first_middle] + sorted_data[second_middle]) / 2


salaries = [20000, 25000, 30000, 35000]

print('Median of salaries is :',calulate_median(salaries))