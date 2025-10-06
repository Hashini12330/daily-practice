# stars
rows = 7
i = 0

while i < rows:
        
        
    #Letter B
    if i == 0 or i == 3 or i == 6:
        print("*****  ", end="  ") #top middle bottom
    else:
        print("*    * ", end="  ")

    #Letter I
    if i == 0 or i == 6:
        print(" *****", end="  ")  # Top and bottom
    else:
        print("   *", end="    ")

    #Letter T
    if i == 0:
        print("    ***** " )
    else:
        print("      *" )

    i += 1



















