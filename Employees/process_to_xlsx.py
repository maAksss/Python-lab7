import pandas as pd
from datetime import datetime

def calculate_age(birth_date):
    today = datetime.today()
    birth = datetime.strptime(birth_date, "%Y-%m-%d")
    return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))

def create_xlsx(csv_file="employees.csv", xlsx_file="employees.xlsx"):
    try:
        df = pd.read_csv(csv_file)
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        
        # Вибір потрібних колонок для додаткових аркушів
        cols = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", "Вік"]
        
        with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
            # Аркуш all
            df.index += 1
            df.to_excel(writer, sheet_name="all", index_label="№")
            
            # Фільтрація за категоріями
            df[df['Вік'] < 18][cols].to_excel(writer, sheet_name="younger_18", index=True, index_label="№")
            df[(df['Вік'] >= 18) & (df['Вік'] <= 45)][cols].to_excel(writer, sheet_name="18-45", index=True, index_label="№")
            df[(df['Вік'] > 45) & (df['Вік'] <= 70)][cols].to_excel(writer, sheet_name="45-70", index=True, index_label="№")
            df[df['Вік'] > 70][cols].to_excel(writer, sheet_name="older_70", index=True, index_label="№")
            
        print("Ok")
    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу: {e}")

if __name__ == "__main__":
    create_xlsx()