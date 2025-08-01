# Gerador de QR Code

Aplicativo web desenvolvido em Python/Flask para gerar QR Codes a partir de URLs com interface moderna e responsiva.

## 🚀 Funcionalidades

- ✅ Interface web intuitiva e responsiva
- ✅ Geração de QR Codes a partir de URLs
- ✅ Suporte aos formatos PNG e JPG
- ✅ Visualização do QR Code na tela
- ✅ Download dos arquivos gerados
- ✅ Containerização com Docker
- ✅ Código bem documentado

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.11, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **QR Code**: qrcode, Pillow
- **Container**: Docker, Docker Compose

## 📁 Estrutura do Projeto

```
Gerador de QRCode/
├── app/
│   ├── __init__.py          # Inicialização do Flask
│   ├── routes.py            # Rotas da aplicação
│   ├── qr_generator.py      # Lógica de geração de QR codes
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Estilos customizados
│   │   ├── js/
│   │   │   └── app.js       # JavaScript da aplicação
│   │   └── qrcodes/         # QR codes gerados
│   └── templates/
│       └── index.html       # Template principal
├── app.py                   # Arquivo principal
├── requirements.txt         # Dependências Python
├── Dockerfile              # Configuração Docker
├── docker-compose.yml      # Orquestração Docker
└── README.md               # Documentação
```

## 🚀 Como Executar

### Opção 1: Executar Localmente

1. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

2. **Executar aplicação:**
```bash
python app.py
```

3. **Acessar:** http://localhost:5000

### Opção 2: Executar com Docker

1. **Build e execução:**
```bash
docker-compose up --build
```

2. **Acessar:** http://localhost:5000

## 📖 Como Usar

1. Acesse a aplicação no navegador
2. Digite uma URL no campo de entrada
3. Selecione o formato desejado (PNG ou JPG)
4. Clique em "Gerar QR Code"
5. Visualize o QR Code gerado na tela
6. Faça o download clicando no botão "Download"

## 🔧 Configurações

- **Porta padrão**: 5000
- **Formatos suportados**: PNG, JPG
- **Diretório de saída**: `app/static/qrcodes/`

## 📝 Manutenção

O código está bem documentado com:
- Docstrings em todas as funções
- Comentários explicativos
- Estrutura modular para fácil manutenção
- Tratamento de erros robusto

## 🐳 Docker

O projeto inclui configuração completa para Docker:
- `Dockerfile` otimizado para produção
- `docker-compose.yml` para orquestração
- Volume persistente para QR codes gerados

## 📄 Licença

Projeto desenvolvido para fins educacionais e de portfólio.