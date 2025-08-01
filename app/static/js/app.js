/**
 * JavaScript para o Gerador de QR Code
 * Gerencia a interação do usuário e comunicação com o backend
 */

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('qrForm');
    const loading = document.getElementById('loading');
    const result = document.getElementById('result');
    const error = document.getElementById('error');
    const qrPreview = document.getElementById('qrPreview');
    const downloadBtn = document.getElementById('downloadBtn');
    const newQrBtn = document.getElementById('newQrBtn');
    const errorMessage = document.getElementById('errorMessage');

    // Submissão do formulário
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Limpar estados anteriores
        hideAllMessages();
        showLoading();
        
        // Obter dados do formulário
        const formData = new FormData(form);
        
        try {
            const response = await fetch('/generate', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (data.success) {
                showResult(data);
            } else {
                showError(data.error || 'Erro desconhecido');
            }
            
        } catch (err) {
            showError('Erro de conexão. Tente novamente.');
        } finally {
            hideLoading();
        }
    });
    
    // Botão para novo QR Code
    newQrBtn.addEventListener('click', function() {
        hideAllMessages();
        form.reset();
        document.getElementById('url').focus();
    });
    
    /**
     * Exibe o loading
     */
    function showLoading() {
        loading.style.display = 'block';
        loading.classList.add('fade-in');
    }
    
    /**
     * Oculta o loading
     */
    function hideLoading() {
        loading.style.display = 'none';
    }
    
    /**
     * Exibe o resultado do QR Code gerado
     * @param {Object} data - Dados do QR Code gerado
     */
    function showResult(data) {
        // Criar imagem de preview
        const img = document.createElement('img');
        img.src = `/preview/${data.filename}`;
        img.alt = 'QR Code gerado';
        img.className = 'img-fluid';
        
        // Limpar preview anterior e adicionar nova imagem
        qrPreview.innerHTML = '';
        qrPreview.appendChild(img);
        
        // Configurar botão de download
        downloadBtn.onclick = function() {
            window.open(data.download_url, '_blank');
        };
        
        // Exibir resultado
        result.style.display = 'block';
        result.classList.add('fade-in');
    }
    
    /**
     * Exibe mensagem de erro
     * @param {string} message - Mensagem de erro
     */
    function showError(message) {
        errorMessage.textContent = message;
        error.style.display = 'block';
        error.classList.add('fade-in');
    }
    
    /**
     * Oculta todas as mensagens
     */
    function hideAllMessages() {
        result.style.display = 'none';
        error.style.display = 'none';
        loading.style.display = 'none';
        
        // Remover classes de animação
        [result, error, loading].forEach(el => {
            el.classList.remove('fade-in');
        });
    }
    
    // Foco inicial no campo URL
    document.getElementById('url').focus();
});