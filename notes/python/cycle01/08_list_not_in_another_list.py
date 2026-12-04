colors1 = ['Red','Green','White','black']
colors2 = ['red','yellow','blue']
for color in colors1:
    if color.lower() not in colors2:
        print(color)