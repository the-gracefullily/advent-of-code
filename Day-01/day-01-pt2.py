from collections import Counter
input_list = []

def leastFrequencyElement(inputList):
    # Get frequency count of all elements
    frequency_counter = Counter(inputList)
    
    # Find minimum frequency
    minimumCount = min(frequency_counter.values())
    
    # Return element with minimum frequency
    for element, count in frequency_counter.items():
        if count == minimumCount:
            return element
        
with open("./input","r") as file:
    #convert everything from the input file into a list variable
    for line in file:
        input_list.append(int(line))

minmode1 = leastFrequencyElement(input_list)
input_list = [i for i in input_list if i != minmode1]
minmode2 = leastFrequencyElement(input_list)
input_list = [i for i in input_list if i != minmode2]
minmode3 = leastFrequencyElement(input_list)

multiplied_minmodes = minmode1*minmode2*minmode3

print(f"""The bottom three anti-modes(?) are:
    {minmode1}, {minmode2}, and {minmode3}
    when multiplied, we get {multiplied_minmodes}""")
