/**
 * Context-Aware Plagiarism Detection System
 * Main JavaScript File
 */

document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const plagiarismForm = document.getElementById('plagiarism-form');
    const textInput = document.getElementById('text-input');
    const referenceInput = document.getElementById('reference-input');
    const charCount = document.getElementById('char-count');
    const checkBtn = document.getElementById('check-btn');
    const newCheckBtn = document.getElementById('new-check-btn');
    const resultsSection = document.getElementById('results-section');
    const loadingOverlay = document.getElementById('loading-overlay');
    const inputSection = document.querySelector('.input-section');

    // Score elements
    const scoreCard = document.getElementById('score-card');
    const scoreProgress = document.getElementById('score-progress');
    const scoreValue = document.getElementById('score-value');
    const statusText = document.getElementById('status-text');
    const statusDescription = document.getElementById('status-description');

    // Results elements
    const metricsList = document.getElementById('metrics-list');
    const sourcesList = document.getElementById('sources-list');
    const highlightedText = document.getElementById('highlighted-text');
    const phrasesList = document.getElementById('phrases-list');
    const matchedPhrasesSection = document.getElementById('matched-phrases-section');

    // Character counter
    textInput.addEventListener('input', function() {
        charCount.textContent = this.value.length;
    });

    // Form submission
    plagiarismForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const text = textInput.value.trim();
        if (!text) {
            alert('Please enter text to check for plagiarism.');
            return;
        }

        // Show loading
        showLoading(true);

        try {
            const formData = new FormData();
            formData.append('text', text);
            formData.append('reference_text', referenceInput.value.trim());

            const response = await fetch('/check', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (data.success) {
                displayResults(data);
            } else {
                alert(data.error || 'An error occurred. Please try again.');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred. Please try again.');
        } finally {
            showLoading(false);
        }
    });

    // New check button
    newCheckBtn.addEventListener('click', function() {
        resultsSection.classList.add('hidden');
        inputSection.style.display = 'block';
        textInput.value = '';
        referenceInput.value = '';
        charCount.textContent = '0';
        textInput.focus();
    });

    // Show/hide loading overlay
    function showLoading(show) {
        if (show) {
            loadingOverlay.classList.remove('hidden');
        } else {
            loadingOverlay.classList.add('hidden');
        }
    }

    // Display results
    function displayResults(data) {
        // Hide input section and show results
        inputSection.style.display = 'none';
        resultsSection.classList.remove('hidden');

        // Update score card
        updateScoreCard(data.overall_score, data.status, data.status_class);

        // Update metrics
        updateMetrics(data.most_similar);

        // Update sources list
        updateSourcesList(data.results);

        // Update highlighted text
        if (data.most_similar && data.most_similar.highlighted_text) {
            highlightedText.innerHTML = data.most_similar.highlighted_text;
        } else {
            highlightedText.textContent = data.input_text;
        }

        // Update matched phrases
        updateMatchedPhrases(data.most_similar ? data.most_similar.matched_phrases : []);

        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    // Update score card with animation
    function updateScoreCard(score, status, statusClass) {
        // Remove existing status classes
        scoreCard.classList.remove('danger', 'warning', 'success');
        scoreCard.classList.add(statusClass);

        // Animate score circle
        const circumference = 2 * Math.PI * 45; // 45 is the radius
        const offset = circumference - (score / 100) * circumference;
        
        // Reset and animate
        scoreProgress.style.strokeDashoffset = circumference;
        setTimeout(() => {
            scoreProgress.style.strokeDashoffset = offset;
        }, 100);

        // Animate score value
        animateValue(scoreValue, 0, score, 1000);

        // Update status text
        statusText.textContent = status;
        statusDescription.textContent = getStatusDescription(score);
    }

    // Get status description based on score
    function getStatusDescription(score) {
        if (score >= 70) {
            return 'High similarity detected. The text appears to contain significant plagiarized content.';
        } else if (score >= 40) {
            return 'Moderate similarity found. Some portions may need to be reviewed and rewritten.';
        } else {
            return 'Low similarity detected. The text appears to be mostly original content.';
        }
    }

    // Animate number value
    function animateValue(element, start, end, duration) {
        const range = end - start;
        const startTime = performance.now();
        
        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const value = start + (range * easeOutQuad(progress));
            element.textContent = Math.round(value) + '%';
            
            if (progress < 1) {
                requestAnimationFrame(update);
            }
        }
        
        requestAnimationFrame(update);
    }

    // Easing function
    function easeOutQuad(t) {
        return t * (2 - t);
    }

    // Update metrics display
    function updateMetrics(mostSimilar) {
        if (!mostSimilar) {
            metricsList.innerHTML = '<p class="no-data">No metrics available</p>';
            return;
        }

        const metrics = [
            { label: 'Cosine Similarity', value: mostSimilar.cosine_similarity },
            { label: 'Semantic Similarity', value: mostSimilar.semantic_similarity },
            { label: 'Overall Score', value: mostSimilar.similarity_score }
        ];

        metricsList.innerHTML = metrics.map(metric => `
            <div class="metric-item">
                <span class="metric-label">${metric.label}</span>
                <div class="metric-bar">
                    <div class="metric-fill" style="width: ${metric.value}%"></div>
                </div>
                <span class="metric-value">${metric.value}%</span>
            </div>
        `).join('');
    }

    // Update sources list
    function updateSourcesList(results) {
        if (!results || results.length === 0) {
            sourcesList.innerHTML = '<p class="no-data">No sources to display</p>';
            return;
        }

        sourcesList.innerHTML = results.slice(0, 5).map(result => {
            let scoreClass = 'low';
            if (result.similarity_score >= 70) scoreClass = 'high';
            else if (result.similarity_score >= 40) scoreClass = 'medium';

            return `
                <div class="source-item">
                    <span class="source-title">${result.doc_title}</span>
                    <span class="source-score ${scoreClass}">${result.similarity_score}%</span>
                </div>
            `;
        }).join('');
    }

    // Update matched phrases
    function updateMatchedPhrases(phrases) {
        if (!phrases || phrases.length === 0) {
            phrasesList.innerHTML = '<p class="no-phrases">No significant matching phrases found.</p>';
            return;
        }

        phrasesList.innerHTML = phrases.slice(0, 5).map(phrase => `
            <div class="phrase-item">"${phrase.phrase}"</div>
        `).join('');
    }
});
