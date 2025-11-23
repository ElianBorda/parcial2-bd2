from faker import Faker
import random
import json

fake = Faker()

def generate_data():
    return {
        "nombre": fake.first_name(),
        "apellido": fake.last_name(),
        "direccion": fake.address(),
        "telefono": fake.phone_number(),
        "email": fake.email(),
        "edad": random.randint(17, 70),
        "genero": random.choice(["Masculino", "Femenino", "Otro"]),
        "nacionalidad": random.choice(["Local", "Extranjero"]),
        "inscripcion": random.randint(2010, 2025),
        "turno": random.choice(["Mañana", "Tarde", "Noche"]),
        "materias_aprobadas": random.randint(0, 60),
        "promedio_academico": round(random.uniform(1.0, 10.0), 2),
        "carrera": random.choice(["Licenciatura en Informatica", "Tecnicatura en Informatica", "Licenciatura en Biotecnologia"]),
        "beca": random.choice([True, False])
    }

def generate_dataset(num_records):
    datos = [generate_data() for _ in range(num_records)]
    with open("estudiantesunq.json", "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)

