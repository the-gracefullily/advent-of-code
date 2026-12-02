from statistics import mode
input_list = []

with open("./input","r") as file:
    #convert everything from the input file into a list variable
    for line in file:
        input_list.append(int(line))

mode1 = mode(input_list)
input_list = [i for i in input_list if i != mode1]
mode2 = mode(input_list)
input_list = [i for i in input_list if i != mode2]
mode3 = mode(input_list)

multiplied_modes = mode1*mode2*mode3

print(f"""The top three modes are:
    {mode1}, {mode2}, and {mode3}
    when multiplied, we get {multiplied_modes}""")