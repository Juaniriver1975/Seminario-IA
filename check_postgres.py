import asyncio
from sqlalchemy import text
from app.core.database import postgres_engine

async def check_postgres():
    print("Checking PostgreSQL...")
    try:
        async with postgres_engine.connect() as conn:
            # List tables
            result = await conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema='public'"))
            tables = result.fetchall()
            print(f"Tables: {tables}")
            
            for table in tables:
                tname = table[0]
                result = await conn.execute(text(f"SELECT count(*) FROM {tname}"))
                count = result.scalar()
                print(f"Table {tname}: {count} rows")
                
                # Show some rows
                result = await conn.execute(text(f"SELECT * FROM {tname} LIMIT 5"))
                rows = result.fetchall()
                print(f"  Sample: {rows}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    import os
    import sys
    # Add backend to path
    sys.path.append(os.path.join(os.getcwd(), 'backend'))
    asyncio.run(check_postgres())
