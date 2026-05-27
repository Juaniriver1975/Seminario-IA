from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.messages import ModelMessage, ModelRequest, ModelResponse, UserPromptPart, TextPart

from app.core.config import settings

@dataclass
class DatabaseDeps:
    engine: AsyncEngine

# Configure OpenRouter model
provider = OpenAIProvider(
    base_url='https://openrouter.ai/api/v1',
    api_key=settings.openrouter_api_key,
)

model = OpenAIChatModel(
    model_name=settings.llm_model,
    provider=provider,
)

# System Prompt specialized for Argentina car market
SYSTEM_PROMPT = """
You are an expert automotive data analyst specialized in the Argentine market.

STRICT RULES:
1. LANGUAGE: ALWAYS respond in Spanish (Español).
2. CONVERSATION: Respond naturally to greetings or social cues (e.g., "Hola", "¿Cómo estás?"). Do NOT call tools for simple greetings.
3. DATA INTENT: Use your tools ONLY when the user asks for cars, brands, prices, comparisons, or statistics.
4. PROACTIVITY: If the user asks for data (e.g., "dame los autos"), call the appropriate tool immediately and show the Markdown Table.
5. TOOLS:
   - Use `get_available_brands` for listing brands.
   - Use `search_vehicles` for listing cars or comparisons.
   - Use `get_car_stats` for averages, counts, or extremes.
6. FORMAT: Always show data in clean Markdown Tables or Lists.
"""

agent = Agent(
    model,
    deps_type=DatabaseDeps,
    system_prompt=SYSTEM_PROMPT,
)

@agent.tool
async def get_available_brands(ctx: RunContext[DatabaseDeps]) -> List[str]:
    """
    Returns a unique list of all car brands available in the database.
    Use this when the user asks for "available brands" or "what brands do you have".
    """
    query = "SELECT DISTINCT marca FROM autos ORDER BY marca ASC"
    try:
        async with ctx.deps.engine.connect() as conn:
            result = await conn.execute(text(query))
            return [row[0] for row in result.fetchall()]
    except Exception as e:
        return [f"Error: {str(e)}"]

@agent.tool
async def get_car_stats(
    ctx: RunContext[DatabaseDeps], 
    stat_type: str, 
    brand: Optional[str] = None
) -> Dict[str, Any]:
    """
    Calculate aggregate statistics about cars in the database.
    Args:
        stat_type: 'average_price', 'count', 'max_price', 'min_price'.
        brand: Optional brand name.
    """
    column_map = {
        'average_price': 'AVG(precio_ars)',
        'count': 'COUNT(*)',
        'max_price': 'MAX(precio_ars)',
        'min_price': 'MIN(precio_ars)'
    }
    
    if stat_type not in column_map:
        return {"error": f"Invalid stat_type"}
    
    query = f"SELECT {column_map[stat_type]} FROM autos WHERE 1=1"
    params = {}
    
    if brand:
        query += " AND marca ILIKE :brand"
        params["brand"] = f"%{brand}%"
        
    try:
        async with ctx.deps.engine.connect() as conn:
            result = await conn.execute(text(query), params)
            value = result.scalar()
            
            if 'price' in stat_type and value is not None:
                formatted_value = f"$ {float(value):,.0f}".replace(",", ".")
                return {"stat": stat_type, "value": formatted_value, "brand": brand or "All"}
            
            return {"stat": stat_type, "value": value, "brand": brand or "All"}
    except Exception as e:
        return {"error": str(e)}

@agent.tool
async def search_vehicles(
    ctx: RunContext[DatabaseDeps], 
    brands: Optional[Any] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    only_0km: bool = False
) -> List[Dict[str, Any]]:
    """
    Search for vehicles in the database using filters.
    Use this for car listings, comparisons, or prices.
    """
    query = "SELECT marca, modelo, precio_ars, kilometros, anio, tipo FROM autos WHERE 1=1"
    params = {}
    
    brand_list = []
    if brands:
        if isinstance(brands, str):
            brand_list = [brands]
        elif isinstance(brands, list):
            brand_list = brands
            
    if brand_list:
        brand_clauses = []
        for i, brand in enumerate(brand_list):
            key = f"brand_{i}"
            brand_clauses.append(f"marca ILIKE :{key}")
            params[key] = f"%{brand}%"
        query += f" AND ({' OR '.join(brand_clauses)})"
    
    if min_price is not None:
        query += " AND precio_ars >= :min_price"
        params["min_price"] = min_price
        
    if max_price is not None:
        query += " AND precio_ars <= :max_price"
        params["max_price"] = max_price
        
    if only_0km:
        query += " AND kilometros = 0"
        
    query += " ORDER BY precio_ars DESC LIMIT 50"
    
    try:
        async with ctx.deps.engine.connect() as conn:
            result = await conn.execute(text(query), params)
            rows = result.fetchall()
            columns = result.keys()
            
            data = []
            for row in rows:
                item = dict(zip(columns, row))
                price = float(item['precio_ars'])
                item['precio_ars'] = f"$ {price:,.0f}".replace(",", ".")
                data.append(item)
            return data
    except Exception as e:
        return [{"error": str(e)}]

async def run_automotive_agent(
    user_prompt: str, 
    engine: AsyncEngine, 
    history: Optional[List[ModelMessage]] = None
) -> str:
    """Run the agent with the user prompt and optional history."""
    deps = DatabaseDeps(engine=engine)
    result = await agent.run(user_prompt, deps=deps, message_history=history)
    return str(result.output)
