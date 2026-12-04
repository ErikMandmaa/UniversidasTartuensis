n = int(input()) # peenra lõikude arv ja kirjeldus
s = input()

count = 0  # hernehirmutiste arv
i = 0
while i < n:
    if s[i] == '.': # on vaja hernehirmutist
        count += 1
        i += 3
    else:
        # pole vaja hernehirmutist
        i += 1

print(count) # vajalike hernehirmutiste arv