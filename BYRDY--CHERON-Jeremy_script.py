import numpy as np

import matplotlib.pyplot as plt

# récupère les fichiers csv sous forme de array
# tempmin = np.loadtxt("data/2016/tmin.csv", delimiter=" ")
# tempmoy = np.loadtxt("data/2016/tmoy.csv", delimiter=" ")
# tempmax = np.loadtxt("data/2016/tmax.csv", delimiter=" ")

# crée une matrice qui les contient tous
# alltemp = np.dstack((np.array(tempmin), np.array(tempmax), np.array(tempmoy)))

# tDelta = []
# récupère toutes les deltas de température à la main
# for temp in alltemp[0]:
#     tDelta.append(temp[1] - temp[0])

# tDelta = np.array(tDelta)
# crée un nouveau pour rajouter tDelta
# alltemp = np.dstack((np.array(tempmin), np.array(tempmax), np.array(tempmoy), tDelta))
# print(alltemp)

year = 2016
# récupère toutes les données par années normalement sous la forme de floats ou d'entiers
EveryYearTemp = [[], [], [], [], [], [], []]

arrayIndex = 0

for i in range(7):
    tempmin = np.loadtxt(f"data/{year}/tmin.csv", delimiter=" ")
    tempmoy = np.loadtxt(f"data/{year}/tmoy.csv", delimiter=" ")
    tempmax = np.loadtxt(f"data/{year}/tmax.csv", delimiter=" ")

    alltempWithoutDelta = np.dstack(
        (np.array(tempmin), np.array(tempmax), np.array(tempmoy))
    )

    tDelta = []

    for temp in alltempWithoutDelta[0]:
        tDelta.append(temp[1] - temp[0])

    tDelta = np.array(tDelta)

    alltemp = np.dstack(
        (np.array(tempmin), np.array(tempmax), np.array(tempmoy), tDelta)
    )

    EveryYearTemp[arrayIndex].append(np.max(alltempWithoutDelta))
    print("température max de l'année: ", np.max(alltempWithoutDelta))
    EveryYearTemp[arrayIndex].append(
        np.where(alltempWithoutDelta == np.max(alltempWithoutDelta))
    )
    print(
        "température minimale du jour le plus chaud de l'année: ",
        np.where(alltempWithoutDelta == np.max(alltempWithoutDelta)),
    )
    EveryYearTemp[arrayIndex].append(
        np.where(alltempWithoutDelta == np.max(alltempWithoutDelta))
    )
    print(
        "moyenne des températures sur l'année: ",
        np.mean(alltempWithoutDelta, keepdims=True),
    )
    year += 1
    arrayIndex += 1
# données inventées. Les données sont censées être celles de EveryYearTemp
exampleSupposedArray = [[1, 12, 2], [12, 45, 65], [65, 42, 65], [95, 45, 12]]
supposedMax = [[1], [2], [3], [4]]
supposedMin = [[-1], [-2], [-3], [-4]]


plt.plot(
    supposedMax,
    "o-r",
)

plt.plot(supposedMin, "o-r")
plt.legend(["Température max", "Températures min"])
plt.title("Évolution des températures sur ces 7 dernières années")
plt.show()


# Observations: les températures semblent stagener, bien que la température maximale change beaucoup chaque année
