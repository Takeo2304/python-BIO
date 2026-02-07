colors = ["green"]
r = list(range(1,10))
#print(r)
 #dir me muestra informacion 
print("green" in colors)

colors[0] = "yellow"
print(colors)

colors.append("red")
print(colors)

colors.extend(("blue" , "pink"))
print (colors)

colors.insert(1, "black")
print(colors)

colors.pop() #pop quitar 

colors.remove("green")# o el indice 

colors.clear()#limpiar todo 
colors.sort()#organizar reverse=true

