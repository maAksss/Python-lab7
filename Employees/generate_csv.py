import csv
import random
from faker import Faker

fake = Faker(locale='uk_UA')

# Словники по батькові (20)
male_patronymics = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Васильович", 
    "Григорович", "Дмитрович", "Андрійович", "Степанович", "Михайлович", 
    "Вікторович", "Сергійович", "Юрійович", "Богданович", "Євгенійович", 
    "Анатолійович", "Володимирович", "Романович", "Артемович", "Максимович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Василівна", 
    "Григорівна", "Дмитрівна", "Андріївна", "Степанівна", "Михайлівна", 
    "Вікторівна", "Сергіївна", "Юріївна", "Богданівна", "Євгеніївна", 
    "Анатоліївна", "Володимирівна", "Романівна", "Артемівна", "Максимівна"
]

def generate_employees(filename="employees.csv", count=500):
    males_count = int(count * 0.6)
    females_count = count - males_count
    
    data = []
    
    # Генеруємо чоловіків
    for _ in range(males_count):
        data.append([
            fake.last_name_male(),
            fake.first_name_male(),
            random.choice(male_patronymics),
            "Чоловіча",
            fake.date_of_birth(minimum_age=15, maximum_age=80).strftime("%Y-%m-%d"),
            fake.job(),
            fake.city(),
            fake.address().replace("\n", " "),
            fake.phone_number(),
            fake.email()
        ])
        
    # Генеруємо жінок
    for _ in range(females_count):
        data.append([
            fake.last_name_female(),
            fake.first_name_female(),
            random.choice(female_patronymics),
            "Жіноча",
            fake.date_of_birth(minimum_age=15, maximum_age=80).strftime("%Y-%m-%d"),
            fake.job(),
            fake.city(),
            fake.address().replace("\n", " "),
            fake.phone_number(),
            fake.email()
        ])
    
    random.shuffle(data)
    
    headers = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", "Посада", "Місто", "Адреса проживання", "Телефон", "e-mail"]
    
    try:
        with open(filename, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(data)
        print(f"Файл {filename} успішно створено ({count} записів).")
    except Exception as e:
        print(f"Помилка при створенні CSV: {e}")

if __name__ == "__main__":
    generate_employees()