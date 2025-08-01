"""
Módulo para geração de QR Codes
Responsável por criar e salvar QR codes em diferentes formatos
"""

import qrcode
from PIL import Image
import os
import uuid
from datetime import datetime

class QRCodeGenerator:
    """Classe responsável pela geração de QR Codes"""
    
    def __init__(self, save_path='static/qrcodes'):
        """
        Inicializa o gerador de QR Code
        
        Args:
            save_path (str): Caminho onde os QR codes serão salvos
        """
        self.save_path = save_path
        os.makedirs(save_path, exist_ok=True)
    
    def generate_qr_code(self, data, format_type='PNG', size=10, border=4):
        """
        Gera um QR Code a partir dos dados fornecidos
        
        Args:
            data (str): Dados para codificar no QR Code (URL, texto, etc.)
            format_type (str): Formato do arquivo (PNG ou JPG)
            size (int): Tamanho do QR Code (1-40)
            border (int): Largura da borda
            
        Returns:
            tuple: (nome_arquivo, caminho_completo) ou (None, None) em caso de erro
        """
        try:
            # Criar instância do QR Code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=size,
                border=border,
            )
            
            # Adicionar dados
            qr.add_data(data)
            qr.make(fit=True)
            
            # Criar imagem
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Gerar nome único para o arquivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            unique_id = str(uuid.uuid4())[:8]
            filename = f"qrcode_{timestamp}_{unique_id}.{format_type.lower()}"
            
            # Caminho completo do arquivo
            filepath = os.path.join(self.save_path, filename)
            
            # Salvar arquivo
            if format_type.upper() == 'JPG':
                # Converter para RGB para salvar como JPG
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                rgb_img.save(filepath, 'JPEG', quality=95)
            else:
                img.save(filepath, 'PNG')
            
            return filename, filepath
            
        except Exception as e:
            print(f"Erro ao gerar QR Code: {str(e)}")
            return None, None
    
    def validate_url(self, url):
        """
        Valida se a URL fornecida é válida
        
        Args:
            url (str): URL para validar
            
        Returns:
            bool: True se válida, False caso contrário
        """
        if not url or len(url.strip()) == 0:
            return False
        
        # Adicionar protocolo se não existir
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        return True