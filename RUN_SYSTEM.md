# 🚀 How to Execute the Archaeological Image Processing System

## Quick Start (2 Steps)

### Step 1: Start the Backend Server
```powershell
cd "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

### Step 2: Start the Frontend Server (in NEW Terminal)
```powershell
cd "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"
python serve_frontend.py
```

**Expected Output:**
```
✅ Frontend server started on port 8080
✅ Opening browser at http://127.0.0.1:8080
```

Then:
1. **Browser opens automatically** → http://127.0.0.1:8080
2. **Upload an image**
3. **Click "Process Image"**
4. **View results in 5 tabs**

---

## Detailed Instructions

### Prerequisites
- Python 3.10+ installed
- Working directory: `C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning`
- All required packages installed (see COMPLETE_SETUP.md)

### Method 1: Two Separate Terminals (Recommended)

#### Terminal 1 - Backend
```powershell
# Navigate to project folder
cd "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"

# Start backend on port 8000
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

✅ Keep this running - you'll see requests logged here as you use the app

---

#### Terminal 2 - Frontend
```powershell
# Navigate to project folder (in a NEW terminal)
cd "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"

# Start frontend on port 8080
python serve_frontend.py
```

✅ Browser will open automatically to http://127.0.0.1:8080

---

### Method 2: Batch File (Automatic - Windows Only)

Create a file called `START_SYSTEM.bat` in your project folder:

```batch
@echo off
REM Archaeological Image Processing System Launcher

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║   ARCHAEOLOGICAL IMAGE PROCESSING SYSTEM STARTING...       ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

set PROJECT_DIR=C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning
cd /d "%PROJECT_DIR%"

REM Kill any existing Python processes
taskkill /F /IM python.exe /T 2>nul

REM Wait a moment
timeout /t 2 /nobreak

REM Start Backend in new window
echo Starting Backend Server on port 8000...
start "Archaeological Image Processing - Backend" cmd /k "python -m uvicorn main:app --host 127.0.0.1 --port 8000"

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start Frontend in new window
echo Starting Frontend Server on port 8080...
start "Archaeological Image Processing - Frontend" cmd /k "python serve_frontend.py"

echo.
echo ✅ Both servers starting...
echo.
echo 📝 Backend:  http://127.0.0.1:8000
echo 🌐 Frontend: http://127.0.0.1:8080
echo.
echo Press any key to continue...
pause
```

**To use this batch file:**
1. Save it as `START_SYSTEM.bat` in your project folder
2. Double-click it
3. Two windows open automatically
4. Browser opens to http://127.0.0.1:8080

---

### Method 3: PowerShell Script (Advanced)

Create a file called `START_SYSTEM.ps1`:

```powershell
# Archaeological Image Processing System Launcher

$projectDir = "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"

Write-Host "`n╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                            ║" -ForegroundColor Cyan
Write-Host "║   ARCHAEOLOGICAL IMAGE PROCESSING SYSTEM STARTING...       ║" -ForegroundColor Cyan
Write-Host "║                                                            ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# Kill existing processes
Write-Host "🛑 Stopping any existing servers..." -ForegroundColor Yellow
Stop-Process -Name python -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

# Navigate to project
Set-Location $projectDir

# Start Backend
Write-Host "🚀 Starting Backend Server on port 8000..." -ForegroundColor Green
Start-Process -WindowStyle Normal -FilePath "python" -ArgumentList "-m uvicorn main:app --host 127.0.0.1 --port 8000" -WorkingDirectory $projectDir

# Wait for backend
Start-Sleep -Seconds 3

# Start Frontend
Write-Host "🌐 Starting Frontend Server on port 8080..." -ForegroundColor Green
Start-Process -WindowStyle Normal -FilePath "python" -ArgumentList "serve_frontend.py" -WorkingDirectory $projectDir

Write-Host "`n✅ Both servers started!" -ForegroundColor Green
Write-Host "`n📝 Backend:  http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "🌐 Frontend: http://127.0.0.1:8080`n" -ForegroundColor Cyan
```

**To use this PowerShell script:**
```powershell
# Open PowerShell and run:
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\START_SYSTEM.ps1
```

---

## Step-by-Step Usage Once Running

### 1️⃣ Open the Interface
```
Browser: http://127.0.0.1:8080
```

### 2️⃣ Upload an Image
- **Option A:** Click the upload area
- **Option B:** Drag and drop an image
- **Option C:** Use sample images from `sample_images/` folder

### 3️⃣ Process the Image
- Click **"Process Image"** button
- Wait 1-2 seconds for processing

### 4️⃣ View Results in Tabs

**Tab 1: Overview**
- Processing time
- Engine used
- Overall status

**Tab 2: Restoration** ⭐
- Click **"🔧 Restore Image"** button
- View denoised/restored version

**Tab 3: Colorization** ⭐
- Click **"🎨 Colorize Image"** button
- View colorized version (if grayscale)

**Tab 4: OCR & Translation**
- Extracted text from image
- Recovered/repaired text
- English translation

**Tab 5: Details**
- Full API response
- Technical data

### 5️⃣ Download/Export (Optional)
- Save the processed images
- Copy extracted text
- Export results as JSON

---

## Troubleshooting

### Problem: "Port 8000 already in use"
```powershell
# Kill existing processes
taskkill /F /IM python.exe /T

# Then restart
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### Problem: "Module not found"
```powershell
# Make sure you're in the correct directory
cd "C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning"

# Install missing dependencies
pip install -r requirements.txt
```

### Problem: Frontend won't open
```powershell
# Try opening manually
# Open browser to: http://127.0.0.1:8080
# Or check backend is running first
```

### Problem: Processing takes too long
- **Normal:** First run takes 2-5 seconds while models load
- **Subsequent runs:** Usually 1-2 seconds
- **Colorization:** 5-10 seconds (uses deep learning)

### Problem: "Connection refused"
1. Check backend is running on port 8000
2. Check frontend is running on port 8080
3. Both should be active before using the interface

---

## Quick Commands Reference

```powershell
# Start backend only
python -m uvicorn main:app --host 127.0.0.1 --port 8000

# Start frontend only
python serve_frontend.py

# Test backend (in another terminal)
curl http://127.0.0.1:8000

# Check if ports are in use
netstat -ano | findstr :8000
netstat -ano | findstr :8080

# Kill processes using port 8000
netstat -ano | findstr :8000 | findstr LISTENING
# Get the PID from output, then:
taskkill /PID <PID> /F

# View API documentation
# Open browser to: http://127.0.0.1:8000/docs
```

---

## File Organization

```
Archaeological Image Restoration and Analysis Using Deep Learning/
├── main.py                          # Backend API (FastAPI)
├── serve_frontend.py                # Frontend server
├── index.html                       # Web interface
├── requirements.txt                 # Python dependencies
├── preprocessing.py                 # Image preprocessing
├── restoration.py                   # Image restoration module
├── colorization.py                  # Image colorization module
├── ocr_real.py                      # OCR engine
├── translator_real.py               # Translation engine
├── real_pipeline.py                 # Processing orchestration
├── script_db.py                     # Pattern database
├── sample_images/                   # Test images
│   ├── latin_sample.png
│   ├── greek_sample.png
│   ├── hebrew_sample.png
│   └── mixed_sample.png
└── [other supporting files...]
```

---

## Performance Expectations

| Operation | Time |
|-----------|------|
| Image upload & preview | < 1s |
| Initial processing | 1-2s |
| Restoration | 0.5-2s |
| Colorization | 2-10s |
| OCR | 0.05-5s |
| Translation | 0.1-1s |
| **Total** | **< 15s** |

---

## Success Checklist

✅ Backend server running (Terminal 1 shows "Uvicorn running...")
✅ Frontend server running (Terminal 2 shows "Frontend server started...")
✅ Browser opened to http://127.0.0.1:8080
✅ Upload area visible with drag & drop
✅ Can upload/select an image
✅ "Process Image" button works
✅ Results display in all 5 tabs
✅ Restoration button works
✅ Colorization button works
✅ No error messages in browser console

---

## Next Steps

1. **Test with samples:** Use images in `sample_images/` folder
2. **Test with your images:** Upload archaeological photos
3. **Explore all tabs:** Check each result type
4. **Enhance OCR:** Install EasyOCR for better results
5. **Enhance Translation:** Install Transformers for better translations
6. **Deploy:** Consider cloud deployment (AWS/Azure)

---

## API Endpoints (Direct Testing)

If you want to test endpoints directly instead of using the web interface:

```bash
# Test backend health
curl http://127.0.0.1:8000

# Get API documentation
curl http://127.0.0.1:8000/docs

# Full processing (requires image file)
curl -X POST http://127.0.0.1:8000/api/process \
  -F "file=@C:\Users\alywn\Downloads\Archaeological Image Restoration and Analysis Using Deep Learning\sample_images\latin_sample.png"

# OCR only
curl -X POST http://127.0.0.1:8000/api/ocr_translate \
  -F "file=@C:\path\to\image.png"

# Restoration only
curl -X POST http://127.0.0.1:8000/api/restore \
  -F "file=@C:\path\to\image.png"

# Colorization only
curl -X POST http://127.0.0.1:8000/api/colorize \
  -F "file=@C:\path\to\image.png"
```

---

## Questions?

Refer to:
- **FEATURES_GUIDE.md** - What each feature does
- **COMPLETE_SETUP.md** - Detailed setup
- **QUICKSTART.md** - API reference
- **STATUS.md** - System status

**Happy processing! 🎉**
