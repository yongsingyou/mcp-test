# quick_check.py
import asyncio

from weather_server import _get_forecast_impl

print(asyncio.run(_get_forecast_impl("Palo Alto, CA", days=1)))
