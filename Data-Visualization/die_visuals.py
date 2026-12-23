from rolling_dice import Die

die = Die()
number_appeared = []
flag = True

while flag is not False:
    if len(number_appeared) < 1000:
        number = die.roll_die()
        number_appeared.append(number)
    else:
        flag = False

frequencies = []
posi_results = range(1,die.num_sides+1)

for result in posi_results:
    frequency = number_appeared.count(result)
    frequencies.append(frequency)

print(frequencies)