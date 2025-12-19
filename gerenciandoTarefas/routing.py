

# gerenciandoTarefas/routing.py
from django.urls import path
from . import consumers  # ou onde estão seus consumers

websocket_urlpatterns = [
   ### #path('wss/chat/<uuid:room_id>/', consumers.ChatConsumer.as_asgi()),
]


