document.addEventListener('DOMContentLoaded', () => {
    // ── Video Tracking Elements ──
    const btnWebcam = document.getElementById('btn-webcam');
    const btnStop = document.getElementById('btn-stop');
    const uploadForm = document.getElementById('upload-form');
    const btnSetTarget = document.getElementById('btn-set-target');
    const targetInput = document.getElementById('target-id');
    const targetStatus = document.getElementById('target-status');
    const videoFeed = document.getElementById('video-feed');
    const offlineMsg = document.getElementById('offline-message');

    // ── Image Detection Elements ──
    const imageUploadForm = document.getElementById('image-upload-form');
    const imageFileInput = document.getElementById('image-file');
    const imagePreviewCard = document.getElementById('image-preview-card');
    const imagePreview = document.getElementById('image-preview');
    const imageResultCard = document.getElementById('image-result-card');
    const imageResult = document.getElementById('image-result');
    const statTotal = document.getElementById('stat-total');
    const statPersons = document.getElementById('stat-persons');
    const detectionsList = document.getElementById('detections-list');
    const detectBtnText = document.getElementById('detect-btn-text');
    const detectSpinner = document.getElementById('detect-spinner');

    // ── Tab Switcher ──
    const tabs = document.querySelectorAll('.tab');
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            document.getElementById(tab.dataset.tab).classList.add('active');
        });
    });

    // ── Video Stream Functions ──
    function startStreamView() {
        offlineMsg.style.display = 'none';
        videoFeed.style.display = 'block';
        videoFeed.src = '/video_feed?' + new Date().getTime();
    }

    function stopStreamView() {
        videoFeed.src = '';
        videoFeed.style.display = 'none';
        offlineMsg.style.display = 'flex';
    }

    btnWebcam.addEventListener('click', async () => {
        const formData = new FormData();
        formData.append('source_type', 'webcam');
        
        try {
            const res = await fetch('/start_stream', { method: 'POST', body: formData });
            const data = await res.json();
            if(data.status === 'success') {
                startStreamView();
            }
        } catch(e) { console.error('Error starting webcam', e); }
    });

    btnStop.addEventListener('click', async () => {
        try {
            await fetch('/stop_stream', { method: 'POST' });
            stopStreamView();
        } catch(e) { console.error('Error stopping stream', e); }
    });

    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const fileInput = document.getElementById('video-file');
        if (!fileInput.files.length) return;

        const formData = new FormData();
        formData.append('source_type', 'upload');
        formData.append('file', fileInput.files[0]);

        try {
            const res = await fetch('/start_stream', { method: 'POST', body: formData });
            const data = await res.json();
            if(data.status === 'success') {
                startStreamView();
            } else {
                alert('Upload failed: ' + data.message);
            }
        } catch(e) { console.error('Error uploading file', e); }
    });

    btnSetTarget.addEventListener('click', async () => {
        const val = targetInput.value;
        if(val.trim() === '') return;

        try {
            const res = await fetch('/set_target', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json'},
                body: JSON.stringify({ target_id: val })
            });
            const data = await res.json();
            if(data.status === 'success') {
                targetStatus.innerText = `✅ Track ID ${data.target_id} marked as Target/Lost Person`;
            }
        } catch (e) { console.error('Error setting target', e); }
    });

    // ── Image Preview on File Select ──
    imageFileInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = (ev) => {
            imagePreview.src = ev.target.result;
            imagePreviewCard.style.display = 'block';
        };
        reader.readAsDataURL(file);

        // Hide old results
        imageResultCard.style.display = 'none';
    });

    // ── Image Detection Submit ──
    imageUploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        if (!imageFileInput.files.length) return;

        // Show spinner
        detectBtnText.textContent = 'Detecting...';
        detectSpinner.classList.remove('hidden');

        const formData = new FormData();
        formData.append('image', imageFileInput.files[0]);

        try {
            const res = await fetch('/detect_image', { method: 'POST', body: formData });
            const data = await res.json();

            if (data.status === 'success') {
                // Show result image
                imageResult.src = data.image;
                imageResultCard.style.display = 'block';

                // Update stats with animation
                animateNumber(statTotal, data.total_objects);
                animateNumber(statPersons, data.person_count);

                // Build detections list
                detectionsList.innerHTML = '';
                data.detections.forEach((det, i) => {
                    const item = document.createElement('div');
                    item.className = 'detection-item';
                    item.style.animationDelay = `${i * 50}ms`;
                    item.innerHTML = `
                        <span class="det-label ${det.label === 'person' ? 'person' : ''}">${det.label}</span>
                        <span class="det-conf">${det.confidence}%</span>
                    `;
                    detectionsList.appendChild(item);
                });

                // Also show annotated result in the main video area
                offlineMsg.style.display = 'none';
                videoFeed.style.display = 'block';
                videoFeed.src = data.image;

            } else {
                alert('Detection failed: ' + data.message);
            }
        } catch (e) {
            console.error('Error detecting image', e);
            alert('An error occurred during detection.');
        } finally {
            detectBtnText.textContent = 'Detect Objects';
            detectSpinner.classList.add('hidden');
        }
    });

    // ── Animate Number Utility ──
    function animateNumber(el, target) {
        let current = 0;
        const step = Math.max(1, Math.ceil(target / 20));
        const interval = setInterval(() => {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(interval);
            }
            el.textContent = current;
        }, 30);
    }
});
