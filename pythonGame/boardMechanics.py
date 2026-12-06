height = 20
width = 40

def tabloidInitializer():

    tabloidM = []
  
    for i in range(height):
        fila = []
        for j in range(width):
            fila.append(0)
        tabloidM.append(fila)

    for i in range(height):
        for j in range(width):
            if (i == 0 or i == (height-1)) or (j == 0 or j == (width-1)):
                tabloidM[i][j] = '|'
            else:
                tabloidM[i][j] = ' '

    for i in tabloidM:
        for j in i:
            print(j, end="") 
        print()