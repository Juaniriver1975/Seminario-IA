import asyncio
from sqlalchemy import text
from app.core.database import postgres_engine

async def batch_import():
    print("Iniciando importación masiva de 50 vehículos...")
    
    autos_data = [
        ('Fiat', 'Cronos', 31120000, 0, 2026, 'Sedan'),
        ('Peugeot', '208', 31300000, 0, 2026, 'Hatchback'),
        ('Volkswagen', 'Polo', 33446000, 0, 2026, 'Hatchback'),
        ('Toyota', 'Yaris', 29500000, 0, 2026, 'Hatchback'),
        ('Chevrolet', 'Tracker', 36800000, 0, 2026, 'SUV'),
        ('Renault', 'Kwid', 26050000, 0, 2025, 'Hatchback'),
        ('Fiat', 'Mobi', 27210000, 0, 2026, 'Hatchback'),
        ('Citroën', 'C3', 31200000, 0, 2025, 'Hatchback'),
        ('Chevrolet', 'Onix', 30888000, 0, 2025, 'Hatchback'),
        ('Ford', 'Territory', 48500000, 0, 2026, 'SUV'),
        ('Volkswagen', 'Tera', 33500000, 0, 2026, 'SUV'),
        ('Peugeot', '2008', 39009000, 0, 2026, 'SUV'),
        ('Toyota', 'Corolla Cross', 43200000, 0, 2026, 'SUV'),
        ('Nissan', 'Kicks', 35400000, 0, 2026, 'SUV'),
        ('Renault', 'Sandero', 28900000, 0, 2025, 'Hatchback'),
        ('Jeep', 'Renegade', 38500000, 0, 2026, 'SUV'),
        ('Ford', 'Maverick', 55900000, 12000, 2024, 'Pickup'),
        ('Fiat', 'Toro', 41500000, 0, 2026, 'Pickup'),
        ('Ram', 'Rampage', 58626000, 0, 2026, 'Pickup'),
        ('Fiat', 'Titano', 53454000, 0, 2026, 'Pickup'),
        ('Chevrolet', 'Cruze', 25300000, 72700, 2021, 'Sedan'),
        ('Volkswagen', 'Vento', 28500000, 98000, 2019, 'Sedan'),
        ('Honda', 'HR-V', 29000000, 64000, 2021, 'SUV'),
        ('Nissan', 'Sentra', 41000000, 33000, 2024, 'Sedan'),
        ('Toyota', 'Corolla', 32000000, 45000, 2022, 'Sedan'),
        ('Peugeot', '3008', 44000000, 38000, 2022, 'SUV'),
        ('Audi', 'Q5', 52000000, 88000, 2018, 'SUV'),
        ('BMW', 'Serie 3', 49500000, 75000, 2017, 'Sedan'),
        ('Mercedes-Benz', 'Clase C', 58000000, 62000, 2018, 'Sedan'),
        ('Audi', 'A3', 34000000, 54000, 2019, 'Hatchback'),
        ('Volkswagen', 'Gol Trend', 12250000, 101000, 2013, 'Hatchback'),
        ('Ford', 'EcoSport', 20700000, 84345, 2019, 'SUV'),
        ('Citroën', 'Berlingo', 19000000, 163000, 2022, 'Utilitario'),
        ('Peugeot', 'Partner', 13900000, 101600, 2013, 'Utilitario'),
        ('Renault', 'Kangoo', 25000000, 117000, 2022, 'Utilitario'),
        ('Volkswagen', 'Suran', 14900000, 144700, 2016, 'Monovolumen'),
        ('Chevrolet', 'Spin', 21500000, 78000, 2020, 'Monovolumen'),
        ('Fiat', 'Fiorino', 26000000, 0, 2026, 'Utilitario'),
        ('Toyota', 'SW4', 71000000, 49600, 2023, 'SUV'),
        ('Jeep', 'Compass', 50500000, 0, 2026, 'SUV'),
        ('Hyundai', 'HB20', 27600000, 0, 2026, 'Hatchback'),
        ('Kia', 'Carnival', 68000000, 95000, 2021, 'Monovolumen'),
        ('Nissan', 'Frontier', 46000000, 28000, 2024, 'Pickup'),
        ('Chevrolet', 'S10', 43800000, 42000, 2023, 'Pickup'),
        ('Renault', 'Alaskan', 42500000, 35000, 2023, 'Pickup'),
        ('Ford', 'Ka', 15500000, 86604, 2019, 'Hatchback'),
        ('Fiat', 'Argo', 23600000, 52000, 2021, 'Hatchback'),
        ('Fiat', 'Strada', 28000000, 500, 2026, 'Pickup'),
        ('Volkswagen', 'Saveiro', 31999000, 1000, 2026, 'Pickup'),
        ('Peugeot', '5008', 74147000, 0, 2026, 'SUV'),
    ]

    async with postgres_engine.connect() as conn:
        # Primero limpiamos para no duplicar si ya existían algunos (opcional, pero recomendado para este caso)
        # await conn.execute(text("TRUNCATE TABLE autos"))
        
        insert_query = text("""
            INSERT INTO autos (marca, modelo, precio_ars, kilometros, anio, tipo) 
            VALUES (:marca, :modelo, :precio, :km, :anio, :tipo)
        """)
        
        for item in autos_data:
            await conn.execute(insert_query, {
                "marca": item[0],
                "modelo": item[1],
                "precio": item[2],
                "km": item[3],
                "anio": item[4],
                "tipo": item[5]
            })
        
        await conn.commit()
    print(f"¡Éxito! Se han insertado {len(autos_data)} vehículos correctamente.")

if __name__ == "__main__":
    asyncio.run(batch_import())
