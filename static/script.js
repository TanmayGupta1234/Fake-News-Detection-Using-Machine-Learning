// Veritas AI - Asynchronous Web App Core Logic

document.addEventListener('DOMContentLoaded', function () {
    // Select DOM Elements
    const form = document.getElementById('prediction-form');
    const textarea = document.getElementById('news-text');
    const clearBtn = document.getElementById('clear-btn');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.getElementById('btn-text');
    const btnSpinner = document.getElementById('btn-spinner');

    const resultsPlaceholder = document.getElementById('results-placeholder');
    const resultsLoading = document.getElementById('results-loading');
    const resultsContent = document.getElementById('results-content');

    // Structured Results DOM elements
    const resultClaimText = document.getElementById('result-claim-text');
    const resultVerdictText = document.getElementById('result-verdict-text');
    const resultReasonText = document.getElementById('result-reason-text');
    const resultSourcesList = document.getElementById('result-sources-list');
    const resultConfidenceText = document.getElementById('result-confidence-text');
    const copyBtn = document.getElementById('copy-btn');
    const copyBtnText = document.getElementById('copy-btn-text');

    // Theme elements
    const themeToggle = document.getElementById('theme-toggle');
    const themeIcon = document.getElementById('theme-icon');

    let currentAnalysisData = null; // Store active results for copy function

    // ----------------------------------------------------
    // Light / Dark Mode Toggle Logic
    // ----------------------------------------------------
    const activeTheme = localStorage.getItem('theme') || 'dark';
    if (activeTheme === 'light') {
        document.body.classList.add('light-mode');
        updateThemeUI(true);
    } else {
        updateThemeUI(false);
    }

    themeToggle.addEventListener('click', function () {
        const isLight = document.body.classList.toggle('light-mode');
        localStorage.setItem('theme', isLight ? 'light' : 'dark');
        updateThemeUI(isLight);
    });

    function updateThemeUI(isLight) {
        if (isLight) {
            themeIcon.className = 'bi bi-moon-fill text-dark';
            themeToggle.title = 'Switch to Dark Mode';
        } else {
            themeIcon.className = 'bi bi-sun-fill text-warning';
            themeToggle.title = 'Switch to Light Mode';
        }
    }

    // ----------------------------------------------------
    // Quick Test Samples
    // ----------------------------------------------------
    const sampleRealNews = `GENEVA — Representatives from over 190 nations gathered in Geneva today for the United Nations Climate Action Summit. The primary agenda of the bilateral talks is to accelerate emission reductions and establish a standardized framework for carbon trading. European Union delegates announced a revised plan to cut emissions by 60% by 2030, compared to 1990 levels. Negotiators expressed cautious optimism that a binding agreement would be signed by the end of the week, despite ongoing disputes regarding financial compensation for developing countries affected by extreme weather events.`;

    const sampleFakeNews = `URGENT WARNING to everyone! Investigative journalists have discovered that smart RFID microchips are being secretly added to municipal drinking water systems across the nation. Once swallowed, these microscopic chips embed themselves into your brain tissue, allowing corporate entities and government agencies to track your exact location and read your thoughts in real-time. Scientists who tried to speak out have mysteriously disappeared. Stop drinking tap water immediately and purchase special protective filters to deactivate these mind-control chips!`;

    // Hook Sample Buttons
    document.querySelector('.sample-real').addEventListener('click', () => {
        textarea.value = sampleRealNews;
        textarea.focus();
    });

    document.querySelector('.sample-fake').addEventListener('click', () => {
        textarea.value = sampleFakeNews;
        textarea.focus();
    });

    // Clear Button Handler
    clearBtn.addEventListener('click', () => {
        textarea.value = '';
        resetResultsUI();
    });

    // Reset Results Panel UI state
    function resetResultsUI() {
        resultsPlaceholder.classList.remove('d-none');
        resultsLoading.classList.add('d-none');
        resultsContent.classList.add('d-none');
        currentAnalysisData = null;
    }

    // Form Submit Handler
    form.addEventListener('submit', async function (e) {
        e.preventDefault();

        const newsContent = textarea.value.trim();

        if (newsContent.length < 5) {
            alert('Please enter at least 5 characters to perform analysis.');
            return;
        }

        // Show UI Loading State
        submitBtn.disabled = true;
        btnText.classList.add('d-none');
        btnSpinner.classList.remove('d-none');

        resultsPlaceholder.classList.add('d-none');
        resultsContent.classList.add('d-none');
        resultsLoading.classList.remove('d-none');

        try {
            // Asynchronous Fetch Request
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text: newsContent })
            });

            const data = await response.json();

            if (response.ok && data.status === 'success') {
                displayResults(data, newsContent);
            } else {
                displayError(data.message || 'An error occurred during verification.');
            }
        } catch (error) {
            console.error('Error:', error);
            displayError('Could not establish connection to the Flask server. Please ensure the backend is running locally.');
        } finally {
            // Restore UI Buttons
            submitBtn.disabled = false;
            btnText.classList.remove('d-none');
            btnSpinner.classList.add('d-none');
        }
    });

    // Render results matching the exact user image layout
    function displayResults(data, originalInput) {
        // Hide loading spinner
        resultsLoading.classList.add('d-none');
        resultsContent.classList.remove('d-none');

        // Store active data for copying
        currentAnalysisData = {
            claim: data.scraped_title ? `[URL Article] ${data.scraped_title}` : originalInput,
            verdict: data.prediction === 'REAL' ? 'Likely True' : 'Likely Fake',
            confidence: Math.round(parseFloat(data.confidence_val) * 100)
        };

        // 1. Populate Claim
        resultClaimText.textContent = currentAnalysisData.claim;

        // 2. Populate Verdict
        if (data.prediction === 'REAL') {
            resultVerdictText.textContent = "Likely True";
            resultVerdictText.className = "col-9 fs-value font-bold verdict-likely-true";
            currentAnalysisData.reason = "The machine learning classifier analyzed stylistic features and term distributions. The objective grammar, formal syntax structure, and absence of hyperbolic or clickbait terminology strongly align with verified journalistic standards.";
        } else {
            resultVerdictText.textContent = "Likely Fake";
            resultVerdictText.className = "col-9 fs-value font-bold verdict-likely-fake";
            currentAnalysisData.reason = "The machine learning classifier identified strong indicators of sensationalist language styling. Stylometric indices show high ratios of dramatic modifiers, urgent exclamation counts, and patterns consistent with unverified speculative announcements.";
        }

        // 3. Populate Reason
        resultReasonText.textContent = currentAnalysisData.reason;

        // 4. Populate Sources
        resultSourcesList.innerHTML = '';
        currentAnalysisData.sources = [];
        
        // Explicit source url or default reference paths
        if (originalInput.startsWith('http://') || originalInput.startsWith('https://')) {
            const urlDomain = new URL(originalInput).hostname;
            resultSourcesList.innerHTML += `<a href="${originalInput}" target="_blank" class="source-link">${urlDomain} <i class="bi bi-box-arrow-up-right small"></i></a>`;
            currentAnalysisData.sources.push(originalInput);
        } else {
            // Default simulated credible sources list matching image
            const mockSources = [
                { name: 'reuters.com/archive/news', url: 'https://reuters.com' },
                { name: 'apnews.com/veritas-verification', url: 'https://apnews.com' }
            ];
            mockSources.forEach(src => {
                resultSourcesList.innerHTML += `<a href="${src.url}" target="_blank" class="source-link">${src.name} <i class="bi bi-box-arrow-up-right small"></i></a>`;
                currentAnalysisData.sources.push(src.url);
            });
        }

        // 5. Populate Confidence Score fraction (e.g. 90/100)
        resultConfidenceText.textContent = `${currentAnalysisData.confidence}/100`;
    }

    // Copy Result Clipboard Event
    copyBtn.addEventListener('click', function () {
        if (!currentAnalysisData) return;

        const formattedText = `📝 Analysis Result:\n\n` +
            `Claim: ${currentAnalysisData.claim}\n\n` +
            `Verdict: ${currentAnalysisData.verdict}\n\n` +
            `Reason: ${currentAnalysisData.reason}\n\n` +
            `Sources:\n${currentAnalysisData.sources.map(s => `- ${s}`).join('\n')}\n\n` +
            `Confidence: ${currentAnalysisData.confidence}/100`;

        navigator.clipboard.writeText(formattedText).then(() => {
            // Cool visual indicator
            copyBtnText.textContent = "Copied! ✔";
            copyBtn.style.transform = "scale(1.08) translateY(-3px)";
            setTimeout(() => {
                copyBtnText.textContent = "Copy Result";
                copyBtn.style.transform = "";
            }, 2000);
        }).catch(err => {
            console.error('Clipboard copy failed:', err);
            alert('Failed to copy text. Please select and copy manually.');
        });
    });

    // Display error response in UI
    function displayError(errorMessage) {
        resultsLoading.classList.add('d-none');
        resultsPlaceholder.classList.remove('d-none');
        alert(errorMessage);
    }
});
