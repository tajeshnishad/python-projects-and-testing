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
poss_results = range(1,die.num_sides+1)
for values in poss_results:
    frequency = number_appeared.count(values)
    frequencies.append(frequency)

print(frequencies)