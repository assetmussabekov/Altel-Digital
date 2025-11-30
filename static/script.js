// AI Social Media Moderation Bot - Live Demo JavaScript

let currentDemoId = null;
let statusInterval = null;

// Start demo
async function startDemo(platform, url) {
    try {
        // Disable all buttons and show starting only for clicked one
        document.querySelectorAll('.demo-btn').forEach(btn => {
            btn.disabled = true;
        });
        
        // Find and update only the clicked button
        const clickedBtn = event.target.closest('.demo-btn');
        if (clickedBtn) {
            clickedBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Starting...';
        }

        // Show progress section
        document.getElementById('progressSection').style.display = 'block';
        document.getElementById('resultsSection').style.display = 'none';
        document.getElementById('statsSection').style.display = 'none';

        // Start demo
        const response = await fetch('/api/start_demo', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                platform: platform,
                url: url
            })
        });

        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }

        currentDemoId = data.demo_id;
        
        // Update demo info
        document.getElementById('demoInfo').innerHTML = `
            <strong>Platform:</strong> ${platform}<br>
            <strong>URL:</strong> ${url}<br>
            <strong>Demo ID:</strong> ${data.demo_id}
        `;

        // Start status tracking
        startStatusTracking();

    } catch (error) {
        console.error('Demo start error:', error);
        alert('Demo start error: ' + error.message);
        
        // Reset only the clicked button
        const clickedBtn = event.target.closest('.demo-btn');
        if (clickedBtn) {
            clickedBtn.innerHTML = '<i class="fas fa-play"></i> Start Demo';
            clickedBtn.disabled = false;
        }
        
        // Re-enable all buttons
        document.querySelectorAll('.demo-btn').forEach(btn => {
            btn.disabled = false;
        });
    }
}

// Track demo status
function startStatusTracking() {
    if (statusInterval) {
        clearInterval(statusInterval);
    }

    statusInterval = setInterval(async () => {
        try {
            const response = await fetch(`/api/demo_status/${currentDemoId}`);
            const status = await response.json();

            if (status.error) {
                throw new Error(status.error);
            }

            // Update progress
            updateProgress(status);

            // If demo completed
            if (status.status === 'completed' || status.status === 'error') {
                clearInterval(statusInterval);
                await loadResults();
            }

        } catch (error) {
            console.error('Status fetch error:', error);
            clearInterval(statusInterval);
        }
    }, 500);
}

// Update progress
function updateProgress(status) {
    const progressFill = document.getElementById('progressFill');
    const progressPercent = document.getElementById('progressPercent');
    const currentStep = document.getElementById('currentStep');

    progressFill.style.width = status.progress + '%';
    progressPercent.textContent = status.progress + '%';
    currentStep.textContent = status.current_step;

    // Add animation for active state
    if (status.status === 'running') {
        progressFill.classList.add('pulse');
    } else {
        progressFill.classList.remove('pulse');
    }
}

// Load results
async function loadResults() {
    try {
        const response = await fetch(`/api/demo_results/${currentDemoId}`);
        const results = await response.json();

        if (results.error) {
            throw new Error(results.error);
        }

        // Show results
        displayResults(results);

        // Re-enable buttons
        resetButtons();

    } catch (error) {
        console.error('Results load error:', error);
        alert('Results load error: ' + error.message);
        resetButtons();
    }
}

// Display results
function displayResults(results) {
    // Show result sections
    document.getElementById('resultsSection').style.display = 'block';
    document.getElementById('statsSection').style.display = 'block';

    // Add animation
    document.getElementById('resultsSection').classList.add('fade-in');
    document.getElementById('statsSection').classList.add('fade-in');

    // Results summary
    const summaryHtml = `
        <div class="summary-card">
            <h4><i class="fas fa-comments"></i> Comments</h4>
            <div class="value">${results.comments_count}</div>
            <div class="label">Total processed</div>
        </div>
        <div class="summary-card">
            <h4><i class="fas fa-shield-alt"></i> Moderation</h4>
            <div class="value">${results.moderated_count}</div>
            <div class="label">Moderated</div>
        </div>
        <div class="summary-card">
            <h4><i class="fas fa-percentage"></i> Percentage</h4>
            <div class="value">${results.moderation_percentage.toFixed(1)}%</div>
            <div class="label">Moderation rate</div>
        </div>
        <div class="summary-card">
            <h4><i class="fas fa-clock"></i> Time</h4>
            <div class="value">${results.processing_time.toFixed(2)}s</div>
            <div class="label">Processing time</div>
        </div>
    `;

    document.getElementById('resultsSummary').innerHTML = summaryHtml;

    // Statistics
    const statsHtml = `
        <div class="stat-card">
            <h4><i class="fas fa-tags"></i> Comment Types</h4>
            ${Object.entries(results.type_stats).map(([type, count]) => `
                <div class="stat-item">
                    <span class="stat-label">${getTypeLabel(type)}</span>
                    <span class="stat-value">${count}</span>
                </div>
            `).join('')}
        </div>
        <div class="stat-card">
            <h4><i class="fas fa-smile"></i> Sentiment</h4>
            ${Object.entries(results.sentiment_stats).map(([sentiment, count]) => `
                <div class="stat-item">
                    <span class="stat-label">${getSentimentLabel(sentiment)}</span>
                    <span class="stat-value">${count}</span>
                </div>
            `).join('')}
        </div>
        <div class="stat-card">
            <h4><i class="fas fa-language"></i> Languages</h4>
            ${Object.entries(results.language_stats).map(([lang, count]) => `
                <div class="stat-item">
                    <span class="stat-label">${getLanguageLabel(lang)}</span>
                    <span class="stat-value">${count}</span>
                </div>
            `).join('')}
        </div>
    `;

    document.getElementById('statsGrid').innerHTML = statsHtml;

    // Comments preview
    const commentsHtml = `
        <div class="comments-header">
            <h3><i class="fas fa-comments"></i> Sample Comments</h3>
            <button class="view-all-btn" onclick="showAllComments()">
                <i class="fas fa-eye"></i> View All
            </button>
        </div>
        ${results.comments.map(comment => `
            <div class="comment-item ${getModerationClass(comment)}">
                <div class="comment-text">${comment.text}</div>
                <div class="comment-meta">
                    <span><i class="fas fa-user"></i> ${comment.author}</span>
                    <span><i class="fas fa-tag"></i> ${getTypeLabel(comment.type)}</span>
                    <span><i class="fas fa-smile"></i> ${getSentimentLabel(comment.sentiment)}</span>
                    <span><i class="fas fa-language"></i> ${getLanguageLabel(comment.language)}</span>
                    ${comment.moderated ? '<span><i class="fas fa-shield-alt"></i> Moderated</span>' : ''}
                </div>
                ${getModerationWarning(comment)}
                ${comment.suggested_response ? `
                    <div class="suggested-response">
                        <strong>Suggested response:</strong> ${comment.suggested_response}
                    </div>
                ` : ''}
            </div>
        `).join('')}
    `;

    document.getElementById('commentsPreview').innerHTML = commentsHtml;

    // Save all comments for modal
    window.allComments = results.comments;
}

// Show all comments in modal
function showAllComments() {
    const modal = document.getElementById('commentsModal');
    const modalComments = document.getElementById('modalComments');

    const commentsHtml = window.allComments.map(comment => `
        <div class="comment-item ${getModerationClass(comment)}">
            <div class="comment-text">${comment.text}</div>
            <div class="comment-meta">
                <span><i class="fas fa-user"></i> ${comment.author}</span>
                <span><i class="fas fa-tag"></i> ${getTypeLabel(comment.type)}</span>
                <span><i class="fas fa-smile"></i> ${getSentimentLabel(comment.sentiment)}</span>
                <span><i class="fas fa-language"></i> ${getLanguageLabel(comment.language)}</span>
                <span><i class="fas fa-clock"></i> ${comment.timestamp}</span>
                ${comment.moderated ? '<span><i class="fas fa-shield-alt"></i> Moderated</span>' : ''}
            </div>
            ${getModerationWarning(comment)}
            ${comment.suggested_response ? `
                <div class="suggested-response">
                    <strong>Suggested response:</strong> ${comment.suggested_response}
                </div>
            ` : ''}
        </div>
    `).join('');

    modalComments.innerHTML = commentsHtml;
    modal.style.display = 'block';
}

// Close modal
function closeModal() {
    document.getElementById('commentsModal').style.display = 'none';
}

// Reset buttons
function resetButtons() {
    document.querySelectorAll('.demo-btn').forEach(btn => {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-play"></i> Start Demo';
    });
}

// Helper functions for labels
function getTypeLabel(type) {
    const labels = {
        'question': 'Question',
        'review': 'Review',
        'complaint': 'Complaint',
        'thanks': 'Thanks',
        'other': 'Other'
    };
    return labels[type] || type;
}

function getSentimentLabel(sentiment) {
    const labels = {
        'positive': 'Positive',
        'negative': 'Negative',
        'neutral': 'Neutral'
    };
    return labels[sentiment] || sentiment;
}

function getLanguageLabel(lang) {
    const labels = {
        'ru': 'Russian',
        'kk': 'Kazakh',
        'mixed': 'Mixed'
    };
    return labels[lang] || lang;
}

// Helper functions for moderation
function getModerationClass(comment) {
    if (comment.is_spam) return 'spam';
    if (comment.is_toxic) return 'toxic';
    if (comment.is_profanity) return 'profanity';
    return '';
}

function getModerationWarning(comment) {
    if (comment.is_spam) {
        return '<div class="spam-warning"><i class="fas fa-exclamation-triangle"></i> SPAM DETECTED - No response generated</div>';
    }
    if (comment.is_toxic) {
        return '<div class="spam-warning" style="background: #ff9800;"><i class="fas fa-exclamation-triangle"></i> TOXIC CONTENT - No response generated</div>';
    }
    if (comment.is_profanity) {
        return '<div class="spam-warning" style="background: #e91e63;"><i class="fas fa-exclamation-triangle"></i> PROFANITY DETECTED - No response generated</div>';
    }
    return '';
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('commentsModal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}

// Handle Escape key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('AI Social Media Moderation Bot - Live Demo loaded');
    
    // Add hover effects to platform cards
    document.querySelectorAll('.platform-card').forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
});
