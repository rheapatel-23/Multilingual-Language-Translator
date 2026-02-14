document.addEventListener('DOMContentLoaded', () => {
    const translateBtn = document.getElementById('translate-btn');
    const sourceText = document.getElementById('source-text');
    const sourceLang = document.getElementById('source-lang');
    const targetLang = document.getElementById('target-lang');
    const resultContainer = document.getElementById('result-container');
    const toast = document.getElementById('error-toast');

    // Simple language map for demo purposes (could be fetched from API)
    const languages = [
        { code: 'auto', name: 'Detect Language' },
        { code: 'en', name: 'English' },
        { code: 'es', name: 'Spanish' },
        { code: 'fr', name: 'French' },
        { code: 'de', name: 'German' },
        { code: 'it', name: 'Italian' },
        { code: 'pt', name: 'Portuguese' },
        { code: 'ru', name: 'Russian' },
        { code: 'ja', name: 'Japanese' },
        { code: 'zh', name: 'Chinese' },
        { code: 'hi', name: 'Hindi' }
    ];

    // Populate selects
    function populateSelect(select, isSource = false) {
        languages.forEach(lang => {
            if (!isSource && lang.code === 'auto') return;
            const option = document.createElement('option');
            option.value = lang.code;
            option.textContent = lang.name;
            select.appendChild(option);
        });
    }

    populateSelect(sourceLang, true);
    populateSelect(targetLang);

    // Set defaults
    sourceLang.value = 'auto';
    targetLang.value = 'es';

    function showToast(message) {
        toast.textContent = message;
        toast.classList.add('show');
        setTimeout(() => {
            toast.classList.remove('show');
        }, 3000);
    }

    const historyContainer = document.getElementById('history-container');

    async function fetchHistory() {
        try {
            const response = await fetch('/api/history');
            const history = await response.json();

            if (history.length === 0) {
                historyContainer.innerHTML = '<p class="placeholder">No history yet</p>';
                return;
            }

            historyContainer.innerHTML = history.map(item => `
                <div class="history-item" onclick="loadHistoryItem('${item.source_text.replace(/'/g, "\\'")}', '${item.source_lang}', '${item.target_lang}')">
                    <div class="history-langs">${item.source_lang} → ${item.target_lang}</div>
                    <div class="history-text">${item.source_text}</div>
                    <div class="history-translated">${item.translated_text}</div>
                </div>
            `).join('');
        } catch (error) {
            console.error('Failed to fetch history:', error);
        }
    }

    window.loadHistoryItem = (text, source, target) => {
        sourceText.value = text;
        sourceLang.value = source;
        targetLang.value = target;
    };

    // Initial fetch
    fetchHistory();

    translateBtn.addEventListener('click', async () => {
        const text = sourceText.value.trim();
        // Removed engine selection logic. Defaulting to mymemory.
        if (!text) {
            showToast('Please enter some text to translate.');
            return;
        }

        translateBtn.disabled = true;
        translateBtn.textContent = 'Translating...';
        resultContainer.innerHTML = '<span class="placeholder">Translating...</span>';

        try {
            const response = await fetch('/api/translate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    text: text,
                    source: sourceLang.value,
                    target: targetLang.value
                })
            });

            if (response.status === 429) {
                throw new Error('Too many requests. Please try again later.');
            }

            const data = await response.json();

            if (response.ok) {
                resultContainer.textContent = data.translatedText;
                fetchHistory(); // Refresh history
            } else {
                throw new Error(data.error || 'Translation failed');
            }
        } catch (error) {
            console.error('Translation error:', error);
            resultContainer.innerHTML = '<span class="placeholder">Translation failed. Try again.</span>';
            showToast(error.message);
        } finally {
            translateBtn.disabled = false;
            translateBtn.textContent = 'Translate';
        }
    });

    // Swap languages feature (if not auto)
    document.getElementById('swap-languages').addEventListener('click', () => {
        if (sourceLang.value === 'auto') {
            showToast('Cannot swap when source is "Auto Detect"');
            return;
        }
        const temp = sourceLang.value;
        sourceLang.value = targetLang.value;
        targetLang.value = temp;
    });
});
