import seaborn as sns
import matplotlib.pyplot as plt

url="https://raw.githubusercontent.com/mwaskom/seaborn-data/master/geyser.csv"

geyser=sns.load_dataset("geyser")

plt.figure(figsize=(90,5))
sns.scatterplot(x="duration", y="waiting", hue="kind", data=geyser)
plt.xlabel("tiempo de erupcion")
plt.ylabel("tiempo de espera")
plt.title("geyser en eeuu")
plt.show()