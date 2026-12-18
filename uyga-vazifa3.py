t = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

natija = []

for i in t:
    yangi = i[:2] + (100,)
    natija.append(yangi)

print(natija)