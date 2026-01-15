import asyncio
import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'telemed.settings')
django.setup()

from channels.layers import get_channel_layer

async def test():
    try:
        channel_layer = get_channel_layer()
        print('✅ Channel layer created successfully')
        return True
    except Exception as e:
        print(f'❌ Error: {type(e).__name__}: {e}')
        return False

asyncio.run(test())
