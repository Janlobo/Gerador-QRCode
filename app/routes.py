"""
Rotas da aplicação Flask
Define todas as rotas e endpoints do aplicativo
"""

from flask import Blueprint, render_template, request, jsonify, send_file, current_app
from app.qr_generator import QRCodeGenerator
import os

main = Blueprint('main', __name__)

@main.route('/')
def index():
    """Página principal do aplicativo"""
    return render_template('index.html')

@main.route('/generate', methods=['POST'])
def generate_qr():
    """
    Endpoint para gerar QR Code
    Recebe URL e formato via POST e retorna informações do QR Code gerado
    """
    try:
        # Obter dados do formulário
        url = request.form.get('url', '').strip()
        format_type = request.form.get('format', 'PNG').upper()
        
        # Validar entrada
        if not url:
            return jsonify({'error': 'URL é obrigatória'}), 400
        
        # Adicionar protocolo se necessário
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Gerar QR Code
        generator = QRCodeGenerator(current_app.config['UPLOAD_FOLDER'])
        filename, filepath = generator.generate_qr_code(url, format_type)
        
        if filename:
            return jsonify({
                'success': True,
                'filename': filename,
                'url': url,
                'format': format_type,
                'download_url': f'/download/{filename}'
            })
        else:
            return jsonify({'error': 'Erro ao gerar QR Code'}), 500
            
    except Exception as e:
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@main.route('/download/<filename>')
def download_file(filename):
    """
    Endpoint para download do QR Code gerado
    
    Args:
        filename (str): Nome do arquivo para download
    """
    try:
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'Arquivo não encontrado'}), 404
            
    except Exception as e:
        return jsonify({'error': f'Erro no download: {str(e)}'}), 500

@main.route('/preview/<filename>')
def preview_file(filename):
    """
    Endpoint para visualizar o QR Code gerado
    
    Args:
        filename (str): Nome do arquivo para visualização
    """
    try:
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        
        if os.path.exists(file_path):
            return send_file(file_path)
        else:
            return jsonify({'error': 'Arquivo não encontrado'}), 404
            
    except Exception as e:
        return jsonify({'error': f'Erro na visualização: {str(e)}'}), 500