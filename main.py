import csv
import matplotlib.pyplot as plt

def load_sales(path):
    months, sales = [], []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            months.append(row["month"])
            sales.append(int(row["sales"]))
    return months, sales

def main():
    months, sales = load_sales("data/sales.csv")
    plt.plot(months, sales, marker="o")
    plt.title("Продажи по месяцам")
    plt.xlabel("Месяц")
    plt.ylabel("Сумма, тыс. руб.")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()