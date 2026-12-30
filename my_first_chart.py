import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"

prices = [71000, 70500, 71800, 72400, 71900]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(prices)
for i, p in enumerate(prices):
    ax.annotate(f"{p:,}", (i, p), textcoords="offset points", 
                xytext=(0, 8), ha='center')

ax.margins(y=0.15) #y 축 여백을 추가적으로 줌 내가 넣은 코드 (이유 : 72,400 가격이 그래프 안으로 안들어와서)
ax.set_title("내 첫 그래프")
fig.savefig("my_first_chart.png")