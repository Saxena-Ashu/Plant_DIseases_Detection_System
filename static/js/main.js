// Main JavaScript file for Plant Disease Detection System

document.addEventListener('DOMContentLoaded', function() {
    initializeFileUpload();
    initializeLanguageToggle();
    initializeAnimations();
    initializeDashboard();
});

function initializeFileUpload() {
    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('file-input');
    const uploadForm = document.getElementById('upload-form');
    const previewContainer = document.getElementById('preview-container');
    const imagePreview = document.getElementById('image-preview');
    const uploadButton = document.getElementById('upload-button');

    if (!uploadArea) return;

    // Drag and drop functionality
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', function(e) {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileSelection(files[0]);
        }
    });

    // Click to upload
    uploadArea.addEventListener('click', function() {
        fileInput.click();
    });

    // File input change
    fileInput.addEventListener('change', function() {
        if (this.files && this.files[0]) {
            handleFileSelection(this.files[0]);
        }
    });

    function handleFileSelection(file) {
        // Validate file type
        const allowedTypes = ['image/png', 'image/jpg', 'image/jpeg', 'image/gif'];
        if (!allowedTypes.includes(file.type)) {
            showAlert('Please select a valid image file (PNG, JPG, JPEG, GIF)', 'error');
            return;
        }

        // Validate file size (16MB max)
        if (file.size > 16 * 1024 * 1024) {
            showAlert('File size must be less than 16MB', 'error');
            return;
        }

        // Show preview
        const reader = new FileReader();
        reader.onload = function(e) {
            imagePreview.src = e.target.result;
            previewContainer.style.display = 'block';
            uploadButton.disabled = false;
            uploadButton.textContent = 'Analyze Disease';
        };
        reader.readAsDataURL(file);

        // Set file input
        const dataTransfer = new DataTransfer();
        dataTransfer.items.add(file);
        fileInput.files = dataTransfer.files;
    }

    // Form submission
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            if (!fileInput.files || !fileInput.files[0]) {
                e.preventDefault();
                showAlert('Please select an image file', 'error');
                return;
            }

            // Show loading state
            uploadButton.innerHTML = '<span class="spinner"></span> Analyzing...';
            uploadButton.disabled = true;
        });
    }
}

function initializeLanguageToggle() {
    const languageButtons = document.querySelectorAll('[data-language]');
    
    languageButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const language = this.dataset.language;
            changeLanguage(language);
        });
    });
}

function changeLanguage(language) {
    // Show loading
    showAlert('Changing language...', 'info');
    
    // Redirect to language change route
    window.location.href = `/change_language/${language}`;
}

function initializeAnimations() {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        setTimeout(() => {
            card.classList.add('fade-in');
        }, index * 100);
    });

    // Animate confidence bars
    const confidenceBars = document.querySelectorAll('.confidence-indicator');
    confidenceBars.forEach(bar => {
        const confidence = parseFloat(bar.dataset.confidence);
        setTimeout(() => {
            bar.style.width = `${confidence}%`;
        }, 500);
    });
}

function initializeDashboard() {
    // Initialize charts if Chart.js is available
    if (typeof Chart !== 'undefined') {
        initializeCharts();
    }

    // Initialize cure status toggles
    const cureButtons = document.querySelectorAll('[data-cure-action]');
    cureButtons.forEach(button => {
        button.addEventListener('click', function() {
            const detectionId = this.dataset.detectionId;
            markAsCured(detectionId);
        });
    });
}

function initializeCharts() {
    // Disease distribution chart
    const diseaseChart = document.getElementById('disease-chart');
    if (diseaseChart) {
        const ctx = diseaseChart.getContext('2d');
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Healthy', 'Diseased', 'Treated'],
                datasets: [{
                    data: [30, 45, 25],
                    backgroundColor: [
                        '#52b788',
                        '#e63946',
                        '#f7931e'
                    ]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }
}

function markAsCured(detectionId) {
    if (confirm('Mark this treatment as successful?')) {
        showAlert('Updating cure status...', 'info');
        window.location.href = `/mark_cured/${detectionId}`;
    }
}

function showAlert(message, type = 'info') {
    // Remove existing alerts
    const existingAlerts = document.querySelectorAll('.alert-custom');
    existingAlerts.forEach(alert => alert.remove());

    // Create new alert
    const alert = document.createElement('div');
    alert.className = `alert alert-${type === 'error' ? 'danger' : type} alert-custom fade-in`;
    alert.style.cssText = `
        position: fixed;
        top: 20px;
        left: 50%;
        transform: translateX(-50%);
        z-index: 9999;
        min-width: 300px;
        text-align: center;
    `;
    alert.textContent = message;

    // Add close button
    const closeBtn = document.createElement('button');
    closeBtn.className = 'btn-close';
    closeBtn.setAttribute('aria-label', 'Close');
    closeBtn.addEventListener('click', () => alert.remove());
    alert.appendChild(closeBtn);

    document.body.appendChild(alert);

    // Auto remove after 5 seconds
    setTimeout(() => {
        if (alert.parentNode) {
            alert.remove();
        }
    }, 5000);
}

// YouTube video integration
function loadYouTubeVideo(videoId, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    const iframe = document.createElement('iframe');
    iframe.src = `https://www.youtube.com/embed/${videoId}`;
    iframe.width = '100%';
    iframe.height = '315';
    iframe.frameBorder = '0';
    iframe.allowFullscreen = true;
    
    container.appendChild(iframe);
}

// Initialize YouTube videos on results page
document.addEventListener('DOMContentLoaded', function() {
    const youtubeContainers = document.querySelectorAll('[data-youtube-id]');
    youtubeContainers.forEach(container => {
        const videoId = container.dataset.youtubeId;
        if (videoId) {
            loadYouTubeVideo(videoId, container.id);
        }
    });
});

// Image zoom functionality
function initializeImageZoom() {
    const images = document.querySelectorAll('.zoomable-image');
    images.forEach(img => {
        img.addEventListener('click', function() {
            const modal = createImageModal(this.src);
            document.body.appendChild(modal);
        });
    });
}

function createImageModal(imageSrc) {
    const modal = document.createElement('div');
    modal.className = 'image-modal';
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.9);
        z-index: 10000;
        display: flex;
        justify-content: center;
        align-items: center;
        cursor: pointer;
    `;

    const img = document.createElement('img');
    img.src = imageSrc;
    img.style.cssText = `
        max-width: 90%;
        max-height: 90%;
        border-radius: 10px;
    `;

    modal.appendChild(img);
    modal.addEventListener('click', () => modal.remove());

    return modal;
}

// Initialize all features
document.addEventListener('DOMContentLoaded', function() {
    initializeImageZoom();
});

// Utility functions
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function getConfidenceColor(confidence) {
    if (confidence >= 0.8) return '#52b788';
    if (confidence >= 0.6) return '#f7931e';
    return '#e63946';
}

// Progressive Web App features
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/sw.js').then(function(registration) {
            console.log('SW registered: ', registration);
        }).catch(function(registrationError) {
            console.log('SW registration failed: ', registrationError);
        });
    });
}
