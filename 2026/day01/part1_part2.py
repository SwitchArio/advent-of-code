with open('input.txt') as f:
    lines = f.readlines()

list_of_numbers = [int(line.replace('\n','')) for line in lines]

number_of_most_common_ids = 3

counter = dict()
for number in list_of_numbers:
    if counter.get(number) is None: counter[number] = 0
    counter[number] += 1


print(counter)

most_commons = []
least_commons = []
for i in range(number_of_most_common_ids):
    new_best =  max(counter, key=counter.get)
    most_commons.append(new_best)
    counter.pop(new_best)

    new_best = min(counter, key=counter.get)
    least_commons.append(new_best)
    counter.pop(new_best)

most_commons_product = 1
least_commons_product = 1
for (n, m) in zip(most_commons, least_commons):
    most_commons_product *= n
    least_commons_product *= m

print(most_commons,"most commons:",most_commons_product, "least commons:",least_commons_product)
