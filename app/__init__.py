"""
Aplicativo Flask para geração de QR Codes
Autor: Desenvolvido para Portfolio
Descrição: Aplicativo web que permite gerar QR codes a partir de URLs
"""

from flask import Flask
import os

def create_app():
    """Factory function para criar a aplicação Flask"""
    app = Flask(__name__)
    
    # Configurações da aplicação
    app.config['SECRET_KEY'] = 'qrcode-generator-secret-key'
    app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'qrcodes')
    
    # Garantir que o diretório de QR codes existe
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Registrar rotas
    from app.routes import main
    app.register_blueprint(main)
    
    return app