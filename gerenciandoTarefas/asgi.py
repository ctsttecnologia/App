
# asgi.py (versão simplificada, apenas para HTTP)

import os
from django.core.asgi import get_asgi_application

# Configura o Django para encontrar o arquivo de settings do projeto.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gerenciandoTarefas.settings')

# Cria a aplicação ASGI padrão do Django para lidar com requisições HTTP.
application = get_asgi_application()


