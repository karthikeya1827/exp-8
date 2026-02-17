document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const form = e.target;
    const btn = document.getElementById('predictBtn');
    const resultCard = document.getElementById('resultCard');
    const formData = new FormData(form);
    
    btn.disabled = true;
    btn.textContent = 'Analyzing...';
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
            return;
        }
        
        // Update UI
        resultCard.classList.remove('hidden');
        document.getElementById('predictionText').textContent = data.prediction;
        document.getElementById('probabilityText').textContent = data.probability;
        
        const icon = document.getElementById('resultIcon');
        const text = document.getElementById('predictionText');
        const pClass = document.getElementById('predictionClass');
        
        if (data.prediction_class === 1) {
            icon.textContent = '🚢 ✅';
            text.className = 'status-survived';
            pClass.textContent = 'CLASS: SURVIVED';
            pClass.style.background = 'rgba(16, 185, 129, 0.1)';
            pClass.style.color = '#10b981';
        } else {
            icon.textContent = '🚢 ❌';
            text.className = 'status-died';
            pClass.textContent = 'CLASS: NOT SURVIVED';
            pClass.style.background = 'rgba(239, 68, 68, 0.1)';
            pClass.style.color = '#ef4444';
        }
        
        resultCard.scrollIntoView({ behavior: 'smooth' });
        
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred. Check the console.');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Predict Survival';
    }
});
