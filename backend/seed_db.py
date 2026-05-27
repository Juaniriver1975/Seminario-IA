import asyncio
from sqlalchemy import text
from app.core.database import postgres_engine

async def seed_data():
    print("Conectando a PostgreSQL para inicializar datos...")
    async with postgres_engine.connect() as conn:
        # Crear tabla de marcas chinas y tradicionales
        await conn.execute(text("""
            CREATE TABLE IF NOT EXISTS autos (
                id SERIAL PRIMARY KEY,
                marca VARCHAR(50),
                modelo VARCHAR(50),
                precio_ars DECIMAL,
                kilometros INT,
                anio INT,
                tipo VARCHAR(30)
            )
        """))
        
        # Verificar si hay datos
        result = await conn.execute(text("SELECT count(*) FROM autos"))
        count = result.scalar()
        
        if count < 20: # If we only have the initial 10, let's add more
            print("Ampliando base de datos con más modelos...")
            await conn.execute(text("""
                INSERT INTO autos (marca, modelo, precio_ars, kilometros, anio, tipo) VALUES
                -- Más Tradicionales
                ('Toyota', 'Corolla', 32000000, 0, 2024, 'Sedan'),
                ('Fiat', 'Cronos', 24000000, 0, 2024, 'Sedan'),
                ('Peugeot', '208', 26000000, 0, 2024, 'Hatchback'),
                ('Chevrolet', 'Tracker', 29000000, 0, 2024, 'SUV'),
                ('Renault', 'Alaskan', 49000000, 0, 2024, 'Pickup'),
                
                -- Más Chinas (Novedades)
                ('BYD', 'Dolphin', 45000000, 0, 2024, 'Hatchback'),
                ('GWM', 'Haval Jolion', 38000000, 0, 2024, 'SUV'),
                ('Jetour', 'X70', 35000000, 0, 2024, 'SUV'),
                ('DFSK', 'Glory 580', 31000000, 0, 2024, 'SUV'),
                ('FAW', 'T33', 27000000, 0, 2024, 'SUV'),
                
                -- Usados Recientes (para variar kilometraje)
                ('Toyota', 'Etios', 18000000, 35000, 2022, 'Hatchback'),
                ('Volkswagen', 'Gol Trend', 15000000, 48000, 2021, 'Hatchback'),
                ('Ford', 'EcoSport', 22000000, 52000, 2020, 'SUV');
            """))
            await conn.commit()
            print("Datos ampliados correctamente.")

if __name__ == "__main__":
    asyncio.run(seed_data())
