def calculate_salary():
    basic_salary =int(input("Enter the basic_salary: "))
    HRA = 0.2 * basic_salary
    DA = 0.1 * basic_salary

    grass_salary = basic_salary + HRA + DA

    if grass_salary>=50000:
        bonus = 0.05 * grass_salary
    else:
        bonus = 0.02 * grass_salary

    final_salary = grass_salary + bonus
    print(f"basic_salary = {basic_salary}")
    print(f"grass_salary = {grass_salary}")
    print(f"bonus = {bonus}")
    print(f"final_salary = {final_salary}")

calculate_salary()