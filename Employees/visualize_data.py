import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def calculate_age(birth_date):
    today = datetime.today()
    birth = datetime.strptime(birth_date, "%Y-%m-%d")
    return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))

def analyze_data(csv_file="employees.csv"):
    try:
        df = pd.read_csv(csv_file)
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        print("Ok")
        
        # 1. Стать
        gender_counts = df['Стать'].value_counts()
        print("\nКількість за статтю:")
        print(gender_counts)
        gender_counts.plot(kind='pie', autopct='%1.1f%%', title='Розподіл за статтю')
        plt.ylabel('')
        plt.show()
        
        # 2. Вікові категорії
        bins = [0, 18, 45, 70, 150]
        labels = ['younger_18', '18-45', '45-70', 'older_70']
        df['Категорія'] = pd.cut(df['Вік'], bins=bins, labels=labels, right=False)
        age_counts = df['Категорія'].value_counts().reindex(labels)
        
        print("\nКількість за віковими категоріями:")
        print(age_counts)
        age_counts.plot(kind='bar', color='skyblue', title='Вікові категорії')
        plt.ylabel('Кількість')
        plt.show()
        
        # 3. Стать за категоріями
        gender_age = df.groupby(['Категорія', 'Стать'], observed=False).size().unstack()
        print("\nСтать за категоріями:")
        print(gender_age)
        gender_age.plot(kind='bar', stacked=False, title='Стать у кожній віковій категорії')
        plt.ylabel('Кількість')
        plt.show()

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except Exception as e:
        print(f"Сталася помилка: {e}")

if __name__ == "__main__":
    analyze_data()