# Read in input and toss into dict
freqs = {}
with open('input.in', 'r') as fd:
    # Lazily do it so we don't use O(n) memory
    # tossing stuff into a list
    incoming = fd.readline()
    while incoming != '':
        id = int(incoming)
        if id not in freqs:
            freqs[id] = 1
        else:
            freqs[id] += 1

# Thanks https://stackoverflow.com/questions/68813271/in-a-list-of-pairs-how-can-i-sort-the-first-number-if-the-second-number-is-the 
# Could probably toss stuff into a pq or a heap but part 1 and 2 wouldn't be possible together then without a min AND a max queue
# However I don't really care
ls = list(freqs.items())
ls.sort(key=lambda i: (i[1], i[0]))

# part 1
last = ls[-1][0] * ls[-2][0] * ls[-3][0]
print(last)

# part 2
last = ls[0][0] * ls[1][0] * ls[2][0]
print(last)
