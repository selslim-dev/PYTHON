def getFinalOpenedDoors(numDoors):
    openDoors = []

    for i in range(1, numDoors + 1):
        if i * i <= numDoors:
            openDoors.append(i * i)

    return openDoors