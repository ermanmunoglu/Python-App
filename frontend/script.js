/**
 * Web Search Frontend
 * Handles search functionality and UI interactions
 */

const API_BASE_URL = '/api';
const MAX_RESULTS = 10;

// DOM Elements
const searchInput = document.getElementById('searchInput');
const searchBtn = document.getElementById('searchBtn');
const refreshBtn = document.getElementById('refreshBtn');
const themeBtn = document.getElementById('themeBtn');
const resultsList = document.getElementById('resultsList');
const status = document.getElementById('status');
const loader = document.getElementById('loader');

// State
let isDarkMode = localStorage.getItem('darkMode') === 'true';

/**
 * Initialize the app
 */
function init() {
    // Set dark mode if previously selected
    if (isDarkMode) {
        document.body.classList.add('dark-mode');
        updateThemeBtn();
    }

    // Event listeners
    searchBtn.addEventListener('click', performSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });
    refreshBtn.addEventListener('click', clearResults);
    themeBtn.addEventListener('click', toggleTheme);

    // Focus on search input
    searchInput.focus();
}

/**
 * Perform search
 */
async function performSearch() {
    const query = searchInput.value.trim();

    if (!query) {
        showStatus('Please enter a search query', 'error');
        return;
    }

    // Show loader
    loader.classList.remove('hidden');
    status.textContent = '';
    resultsList.innerHTML = '';

    try {
        showStatus('Searching...');

        const response = await fetch(`${API_BASE_URL}/search`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                query: query,
                max_results: MAX_RESULTS
            })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Hide loader
        loader.classList.add('hidden');

        if (data.results && data.results.length > 0) {
            displayResults(data);
            showStatus(`Found ${data.count} results for "${query}"`, 'success');
        } else {
            showStatus(`No results found for "${query}"`, 'error');
            resultsList.innerHTML = `
                <div class="empty-state">
                    <p>No results found</p>
                    <p>Try a different search term</p>
                </div>
            `;
        }
    } catch (error) {
        console.error('Search error:', error);
        loader.classList.add('hidden');
        showStatus(`Search error: ${error.message}`, 'error');
        resultsList.innerHTML = `
            <div class="empty-state">
                <p>❌ An error occurred</p>
                <p>${error.message}</p>
            </div>
        `;
    }
}

/**
 * Display search results
 */
function displayResults(data) {
    resultsList.innerHTML = '';

    data.results.forEach((result, index) => {
        const resultItem = createResultElement(result);
        resultsList.appendChild(resultItem);
    });
}

/**
 * Create a single result element
 */
function createResultElement(result) {
    const div = document.createElement('div');
    div.className = 'result-item';

    // Make entire result clickable
    div.addEventListener('click', () => {
        window.open(result.url, '_blank');
    });

    // Prevent click on links
    div.innerHTML = `
        <div class="result-domain">${escapeHtml(result.domain)}</div>
        <div class="result-title">${escapeHtml(result.title)}</div>
        <div class="result-snippet">${escapeHtml(result.snippet)}</div>
    `;

    return div;
}

/**
 * Clear results
 */
function clearResults() {
    searchInput.value = '';
    resultsList.innerHTML = '';
    status.textContent = '';
    loader.classList.add('hidden');
    searchInput.focus();
}

/**
 * Show status message
 */
function showStatus(message, type = 'info') {
    status.textContent = message;
    status.className = `status ${type}`;
}

/**
 * Toggle dark mode
 */
function toggleTheme() {
    isDarkMode = !isDarkMode;
    document.body.classList.toggle('dark-mode', isDarkMode);
    localStorage.setItem('darkMode', isDarkMode);
    updateThemeBtn();
}

/**
 * Update theme button text
 */
function updateThemeBtn() {
    themeBtn.textContent = isDarkMode ? '☀️' : '🌙';
    themeBtn.title = isDarkMode ? 'Toggle light mode' : 'Toggle dark mode';
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', init);
