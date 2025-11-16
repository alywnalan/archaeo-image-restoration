#!/usr/bin/env python
"""Run the FastAPI server with proper configuration."""

if __name__ == "__main__":
    import uvicorn
    from main import app
    
    print("\n🚀 Starting Archaeological Image Restoration API...")
    print("📍 Server URL: http://127.0.0.1:8000")
    print("📚 API Docs: http://127.0.0.1:8000/docs")
    print("🛑 Press Ctrl+C to stop\n")
    
    # Run the server
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )
