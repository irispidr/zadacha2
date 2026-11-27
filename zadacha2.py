fal = open("text.txt").read().lower()

alfavit = "йцукенгшщзхъфывапролджэячсмитьбюё"

bukvi = [b for b in fal if b in alfavit]

for b in alfavit:
    ch = bukvi.count(b) / len(bukvi)
    print(b, ch)
