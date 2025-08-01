"""
Arquivo principal da aplicação Flask
Ponto de entrada para executar o servidor web
"""

from app import create_app

# Criar instância da aplicação
app = create_app()

if __name__ == '__main__':
    # Executar aplicação em modo debug
    app.run(host='0.0.0.0', port=5000, debug=True)