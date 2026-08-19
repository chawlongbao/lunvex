from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lunvex University Photobooth</title>
    <style>
        body {
            background-color: #e2e8f0;
            font-family: 'Poppins', sans-serif, sans-serif;
            margin: 0;
            padding: 0;
            color: #334155;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            min-height: 100vh;
            overflow-x: hidden;
        }

        .top-brand {
            font-size: 0.8rem;
            color: #1e293b;
            padding: 10px 0;
            text-align: left;
            width: 90%;
            font-weight: bold;
            letter-spacing: 0.5px;
        }

        .navbar {
            display: flex;
            justify-content: flex-end;
            gap: 25px;
            padding: 10px 40px;
            font-size: 0.85rem;
            color: #64748b;
            width: 100%;
            box-sizing: border-box;
            z-index: 10;
            position: relative;
        }
        .navbar span {
            cursor: pointer;
            text-decoration: none;
            color: #64748b;
            transition: color 0.2s;
            pointer-events: auto;
        }
        .navbar span:hover {
            color: #0284c7;
        }

        /* VIEWS */
        .view-section {
            display: none;
            width: 100%;
            flex-grow: 1;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            box-sizing: border-box;
            padding: 20px;
        }
        .active-view {
            display: flex;
        }

        /* HOME VIEW */
        .main-container {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 30px;
            max-width: 1300px;
        }

        .photo-strip {
            display: flex;
            flex-direction: column;
            gap: 8px;
            padding: 12px;
            border-radius: 0px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            width: 130px;
            flex-shrink: 0;
        }
        
        .strip-pink { background-color: #FCCCDC; }
        .strip-red { background-color: #8B0000; }
        .strip-blue { background-color: #A7C3E2; }
        .strip-white { background-color: #ffffff; }

        .strip-img {
            width: 100%;
            height: 105px;
            object-fit: cover;
            border-radius: 0px;
            display: block;
        }

        .strip-footer {
            font-size: 0.6rem;
            text-align: center;
            letter-spacing: 1px;
            text-transform: lowercase;
        }

        .center-content {
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            max-width: 450px;
            margin: 0 20px;
            z-index: 10;
            position: relative;
        }

        .est-badge {
            background-color: #ffffff;
            padding: 6px 16px;
            border-radius: 0px;
            font-size: 0.65rem;
            color: #0369a1;
            margin-bottom: 20px;
            border: 1px solid #bae6fd;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            font-weight: 500;
        }

        h1 {
            font-size: 2.2rem;
            font-family: 'Times New Roman', Times, Georgia, serif;
            letter-spacing: 1px;
            color: #1e293b;
            margin: 0 0 12px 0;
            font-weight: normal;
            line-height: 1.25;
        }
        
        .tagline {
            font-size: 0.8rem;
            color: #64748b;
            margin-bottom: 25px;
        }

        .start-btn {
            background-color: #0ea5e9;
            color: white;
            border: none;
            padding: 10px 35px;
            font-size: 0.85rem;
            border-radius: 0px;
            cursor: pointer;
            font-weight: 500;
            box-shadow: 0 4px 12px rgba(14, 165, 233, 0.4);
            text-decoration: none;
            transition: background 0.2s;
            position: relative;
            z-index: 20;
            pointer-events: auto;
        }
        .start-btn:hover {
            background-color: #0284c7;
        }

        /* CHOOSE LAYOUT VIEW */
        .layout-title {
            font-size: 2rem;
            font-family: 'Times New Roman', Times, Georgia, serif;
            color: #1e293b;
            margin-bottom: 5px;
            font-weight: normal;
        }

        .layout-subtitle {
            font-size: 0.8rem;
            color: #64748b;
            margin-bottom: 30px;
        }

        .layouts-scroll-container {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 15px;
            width: 100%;
            z-index: 10;
            position: relative;
        }

        .layouts-row {
            display: flex;
            gap: 18px;
            overflow-x: auto;
            padding: 20px 10px;
            scroll-behavior: smooth;
            max-width: 950px;
        }
        .layouts-row::-webkit-scrollbar { display: none; }

        .layout-card {
            background: #ffffff;
            padding: 10px;
            border-radius: 0px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            border: 1px solid #e2e8f0;
            cursor: pointer;
            flex-shrink: 0;
            width: 125px;
            position: relative;
            transition: transform 0.2s, border-color 0.2s;
            display: flex;
            flex-direction: column;
            align-items: center;
            z-index: 20;
            pointer-events: auto;
        }
        .layout-card:hover {
            transform: translateY(-4px);
            border-color: #0ea5e9;
        }

        .badge-pill {
            position: absolute;
            top: -10px;
            font-size: 0.5rem;
            font-weight: bold;
            padding: 3px 8px;
            border-radius: 0px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .badge-yellow { background-color: #fef08a; color: #854d0e; }
        .badge-pink { background-color: #fce7f3; color: #9d174d; }

        .mini-grid-strip {
            width: 105px;
            background: #fff;
            padding: 4px;
            margin-top: 10px;
            border-radius: 0px;
            border: 1px solid #e2e8f0;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 3px;
        }
        .mini-grid-strip img {
            width: 100%;
            height: 38px;
            object-fit: cover;
            border-radius: 0px;
        }

        .mini-strip {
            width: 90px;
            background: #fff;
            display: flex;
            flex-direction: column;
            gap: 4px;
            padding: 6px;
            margin-top: 10px;
            border-radius: 0px;
            border: 1px solid #f1f5f9;
        }
        .mini-strip img {
            width: 100%;
            height: 42px;
            object-fit: cover;
            border-radius: 0px;
        }

        .lunvex-mini { background: #581c87; padding: 6px; }
        .classic-mini { background: #0f172a; padding: 6px; }

        .nav-arrow {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            width: 36px;
            height: 36px;
            border-radius: 0px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            font-weight: bold;
            color: #64748b;
            flex-shrink: 0;
            z-index: 20;
            pointer-events: auto;
        }
        .nav-arrow:hover { background: #f1f5f9; color: #0284c7; }

        /* BOOTH CAPTURE VIEW */
        .booth-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            max-width: 800px;
            width: 100%;
            margin: 0 auto;
            z-index: 10;
            position: relative;
        }

        .counter-display {
            font-size: 1.1rem;
            color: #64748b;
            margin-bottom: 12px;
            font-weight: 500;
        }

        .controls-top-bar {
            display: flex;
            gap: 10px;
            margin-bottom: 15px;
        }

        .select-pill {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            padding: 6px 14px;
            border-radius: 0px;
            font-size: 0.75rem;
            color: #475569;
            cursor: pointer;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .camera-viewport {
            width: 100%;
            max-width: 650px;
            height: 400px;
            background-color: #1e293b;
            border-radius: 0px;
            position: relative;
            box-shadow: 0 10px 25px rgba(0,0,0,0.15);
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .camera-viewport video {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transform: scaleX(-1);
        }

        .viewport-icon {
            position: absolute;
            bottom: 15px;
            right: 15px;
            background: rgba(255, 255, 255, 0.2);
            padding: 8px;
            border-radius: 0px;
            cursor: pointer;
            color: white;
            font-size: 0.9rem;
        }

        .booth-actions-bar {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-top: 20px;
        }

        .booth-pill-btn {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            padding: 8px 20px;
            border-radius: 0px;
            font-size: 0.8rem;
            color: #334155;
            cursor: pointer;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05);
            font-weight: 500;
            z-index: 20;
            pointer-events: auto;
        }

        .booth-start-btn {
            background-color: #f43f5e;
            color: white;
            border: none;
            padding: 10px 35px;
            border-radius: 0px;
            font-size: 0.9rem;
            font-weight: bold;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(244, 63, 94, 0.3);
            letter-spacing: 0.5px;
            z-index: 20;
            pointer-events: auto;
        }
        .booth-start-btn:hover {
            background-color: #e11d48;
        }

        /* RESULT VIEW WITH SHARP EDGES */
        .result-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 20px;
            background: #ffffff;
            padding: 30px;
            border-radius: 0px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            border: 1px solid #cbd5e1;
        }

        .result-layout-wrapper {
            display: flex;
            align-items: center;
            gap: 25px;
        }

        .generated-strip {
            display: flex;
            flex-direction: column;
            gap: 8px;
            padding: 12px;
            background-color: #0b0b0c;
            border-radius: 0px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            width: 140px;
            transition: background-color 0.2s ease;
        }

        .generated-strip img {
            width: 100%;
            height: 100px;
            object-fit: cover;
            border-radius: 0px;
            display: block;
        }

        /* Color circles sidebar */
        .color-picker-sidebar {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .color-circle {
            width: 30px;
            height: 30px;
            border-radius: 50%;
            cursor: pointer;
            border: 2px solid #cbd5e1;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            transition: transform 0.2s, border-color 0.2s;
        }
        .color-circle:hover {
            transform: scale(1.15);
            border-color: #0284c7;
        }
    </style>
    <!-- Include html2canvas library to convert strip element into image file -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
</head>
<body>

    <div class="top-brand">DE LUNVEX SAKALAM UNIVERSITY</div>

    <div class="navbar">
        <span onclick="showHome()">home</span>
        <span>about</span>
        <span>privacy policy</span>
        <span>spotlight</span>
        <span>contact</span>
        <span onclick="showLayouts()">choose layout</span>
    </div>

    <!-- HOME VIEW -->
    <div class="view-section active-view" id="landing-view">
        <div class="main-container">
            <div class="photo-strip strip-pink">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <div class="strip-footer">photobooth</div>
            </div>

            <div class="photo-strip strip-red">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <div class="strip-footer">photobooth</div>
            </div>

            <div class="center-content">
                <div class="est-badge">✨ LOADING DATE...</div>
                <h1>WELCOME TO LUNVEX<br>UNIVERSITY<br>PHOTOBOOTH</h1>
                <div class="tagline">Capture the moment, cherish the magic, relive the love</div>
                <button class="start-btn" onclick="showLayouts()">START</button>
            </div>

            <div class="photo-strip strip-blue">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}" class="strip-img">
                <div class="strip-footer">photobooth</div>
            </div>

            <div class="photo-strip strip-white">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}" class="strip-img">
                <div class="strip-footer">photobooth</div>
            </div>
        </div>
    </div>

    <!-- CHOOSE LAYOUT VIEW -->
    <div class="view-section" id="layout-selection-view">
        <h2 class="layout-title">choose your layout</h2>
        <div class="layout-subtitle">Select from our collection of photo booth layouts</div>
        
        <div class="layouts-scroll-container">
            <div class="nav-arrow" onclick="scrollLayouts(-1)">&#10094;</div>
            
            <div class="layouts-row" id="layoutsRow">
                <!-- Layout D -->
                <div class="layout-card" onclick="openBooth('Layout D', 6)">
                    <div class="badge-pill badge-yellow">Try It Now</div>
                    <div class="mini-grid-strip">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                    </div>
                    <p style="margin-top: 8px; font-size: 0.75rem; font-weight: 500; color: #334155;">layout D</p>
                    <span style="font-size: 0.55rem; color: #94a3b8;">Size 6 x 4 Strip<br>(6 Pose)</span>
                </div>

                <!-- Layout E -->
                <div class="layout-card" onclick="openBooth('Layout E', 4)">
                    <div class="badge-pill badge-yellow">Try It Now</div>
                    <div class="mini-grid-strip" style="grid-template-rows: 1fr 1fr;">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                    </div>
                    <p style="margin-top: 8px; font-size: 0.75rem; font-weight: 500; color: #334155;">layout E</p>
                    <span style="font-size: 0.55rem; color: #94a3b8;">Size 6 x 4 Strip<br>(4 Pose)</span>
                </div>

                <!-- Lunvex Layout -->
                <div class="layout-card" onclick="openBooth('Lunvex Layout', 3)">
                    <div class="badge-pill badge-pink">New Layout</div>
                    <div class="mini-strip lunvex-mini">
                        <div style="color:#fff; font-size:0.45rem; font-style:italic; text-align:center;">lunvex</div>
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                    </div>
                    <p style="margin-top: 8px; font-size: 0.75rem; font-weight: 500; color: #334155;">lunvex Layout</p>
                    <span style="font-size: 0.55rem; color: #94a3b8;">Size 6 x 2 Strip<br>(3 Pose)</span>
                </div>

                <!-- Classic Layout -->
                <div class="layout-card" onclick="openBooth('Classic Layout', 3)">
                    <div class="badge-pill badge-yellow">Try It Now</div>
                    <div class="mini-strip classic-mini">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                        <img src="{{ url_for('static', filename='78F470F3-5C25-4627-9A23-9CF29A6E1FF5.jpeg') }}">
                        <img src="{{ url_for('static', filename='10EB0A14-068D-491C-990D-B200A8542622.jpeg') }}">
                    </div>
                    <p style="margin-top: 8px; font-size: 0.75rem; font-weight: 500; color: #334155;">Classic Layout</p>
                    <span style="font-size: 0.55rem; color: #94a3b8;">Size 6 x 2 Strip<br>(3 Pose)</span>
                </div>
            </div>

            <div class="nav-arrow" onclick="scrollLayouts(1)">&#10095;</div>
        </div>
    </div>

    <!-- BOOTH CAPTURE VIEW -->
    <div class="view-section" id="booth-view">
        <div class="booth-container">
            <div class="counter-display" id="counterText">0/3</div>
            
            <div class="controls-top-bar">
                <div class="select-pill">
                    <span>📷 RealTime HD Camera (C1C)</span> ▾
                </div>
                <div class="select-pill">
                    <span>⏱️ 3s</span> ▾
                </div>
            </div>

            <div class="camera-viewport">
                <video id="cameraFeed" autoplay playsinline></video>
                <div class="viewport-icon">🔍</div>
            </div>

            <div class="booth-actions-bar">
                <button class="booth-pill-btn" id="mirrorBtn" onclick="toggleMirror()">Mirror: On</button>
                <button class="booth-start-btn" onclick="startCapture()">START</button>
                <button class="booth-pill-btn" id="flashBtn" onclick="toggleFlash()">Flash: Off</button>
            </div>
        </div>
    </div>

    <!-- RESULT VIEW -->
    <div class="view-section" id="result-view">
        <div class="result-container">
            <h2 class="layout-title" style="margin:0;">Your Photo Strip</h2>
            
            <div class="result-layout-wrapper">
                <!-- Color Pickers Sidebar -->
                <div class="color-picker-sidebar">
                    <div class="color-circle" style="background-color: #8B0000;" title="Darkened Red" onclick="changeStripColor('#8B0000')"></div>
                    <div class="color-circle" style="background-color: #A7C3E2;" title="Blue Frost" onclick="changeStripColor('#A7C3E2')"></div>
                    <div class="color-circle" style="background-color: #FCCCDC;" title="Flushing Pink" onclick="changeStripColor('#FCCCDC')"></div>
                    <div class="color-circle" style="background-color: #ffffff;" title="White" onclick="changeStripColor('#ffffff')"></div>
                    <div class="color-circle" style="background-color: #0b0b0c;" title="Darkened Black" onclick="changeStripColor('#0b0b0c')"></div>
                </div>

                <!-- Generated Strip with Sharp Edges -->
                <div class="generated-strip" id="finalStripContainer">
                    <!-- Captured pictures will show up here dynamically -->
                </div>
            </div>

            <div style="display: flex; gap: 10px; margin-top: 10px;">
                <button class="booth-pill-btn" onclick="showLayouts()">Take Another</button>
                <button class="booth-start-btn" onclick="downloadPhotoStrip()">Download Strip</button>
            </div>
        </div>
    </div>

    <script>
        var currentPoses = 3;
        var currentCount = 0;
        var capturedImages = [];
        var isMirrored = true;
        var isFlashOn = false;
        var videoStream = null;

        function switchView(viewId) {
            var views = document.querySelectorAll('.view-section');
            for (var i = 0; i < views.length; i++) {
                views[i].classList.remove('active-view');
            }
            var target = document.getElementById(viewId);
            if (target) {
                target.classList.add('active-view');
            }
        }

        window.showHome = function() {
            stopCamera();
            switchView('landing-view');
        };

        window.showLayouts = function() {
            stopCamera();
            switchView('layout-selection-view');
        };

        window.openBooth = function(layoutName, totalPoses) {
            currentPoses = totalPoses;
            currentCount = 0;
            capturedImages = [];
            updateCounterDisplay();
            switchView('booth-view');
            initCamera();
        };

        function updateCounterDisplay() {
            document.getElementById('counterText').innerText = currentCount + '/' + currentPoses;
        }

        function initCamera() {
            if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
                navigator.mediaDevices.getUserMedia({ video: true, audio: false })
                    .then(function(stream) {
                        videoStream = stream;
                        var videoElement = document.getElementById('cameraFeed');
                        if (videoElement) {
                            videoElement.srcObject = stream;
                        }
                    })
                    .catch(function(err) {
                        console.log("Webcam access error:", err);
                    });
            }
        }

        function stopCamera() {
            if (videoStream) {
                var tracks = videoStream.getTracks();
                for (var i = 0; i < tracks.length; i++) {
                    tracks[i].stop();
                }
                videoStream = null;
            }
        }

        window.toggleMirror = function() {
            isMirrored = !isMirrored;
            var videoElement = document.getElementById('cameraFeed');
            if (videoElement) {
                videoElement.style.transform = isMirrored ? 'scaleX(-1)' : 'scaleX(1)';
            }
            document.getElementById('mirrorBtn').innerText = 'Mirror: ' + (isMirrored ? 'On' : 'Off');
        };

        window.toggleFlash = function() {
            isFlashOn = !isFlashOn;
            document.getElementById('flashBtn').innerText = 'Flash: ' + (isFlashOn ? 'On' : 'Off');
        };

        window.startCapture = function() {
            var videoElement = document.getElementById('cameraFeed');
            if (!videoElement || !videoStream) return;

            var canvas = document.createElement('canvas');
            canvas.width = videoElement.videoWidth || 640;
            canvas.height = videoElement.videoHeight || 480;
            var ctx = canvas.getContext('2d');
            
            if (isMirrored) {
                ctx.translate(canvas.width, 0);
                ctx.scale(-1, 1);
            }
            ctx.drawImage(videoElement, 0, 0, canvas.width, canvas.height);
            
            var dataUrl = canvas.toDataURL('image/png');
            capturedImages.push(dataUrl);

            currentCount++;
            updateCounterDisplay();

            if (currentCount >= currentPoses) {
                stopCamera();
                renderPhotoStrip();
                switchView('result-view');
            }
        };

        function renderPhotoStrip() {
            var container = document.getElementById('finalStripContainer');
            container.innerHTML = '';
            for (var i = 0; i < capturedImages.length; i++) {
                var img = document.createElement('img');
                img.src = capturedImages[i];
                container.appendChild(img);
            }
            var footer = document.createElement('div');
            footer.className = 'strip-footer';
            footer.style.color = '#94a3b8';
            footer.innerText = 'photobooth';
            container.appendChild(footer);
        }

        window.changeStripColor = function(colorHex) {
            var strip = document.getElementById('finalStripContainer');
            strip.style.backgroundColor = colorHex;
            
            var footer = strip.querySelector('.strip-footer');
            if (colorHex === '#ffffff') {
                footer.style.color = '#64748b';
            } else {
                footer.style.color = '#cbd5e1';
            }
        };

        window.downloadPhotoStrip = function() {
            var stripElement = document.getElementById('finalStripContainer');
            html2canvas(stripElement, { useCORS: true, scale: 2 }).then(function(canvas) {
                var imageURL = canvas.toDataURL('image/png');
                var link = document.createElement('a');
                link.href = imageURL;
                link.download = 'lunvex-photobooth-strip.png';
                document.body.appendChild(link);
                link.click();
                document.body.removeChild(link);
            });
        };

        window.scrollLayouts = function(direction) {
            var row = document.getElementById('layoutsRow');
            if (row) {
                row.scrollBy({ left: direction * 200, behavior: 'smooth' });
            }
        };
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, port=5001)