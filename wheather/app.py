import os
from backend.app.main import app

if __name__ == "__main__":
    print("\n" + "="*50)
    print("Starting Hyperlocal Climate Narrator Backend (Flask)...")
    print("="*50)
    print("\nTo view the app, click the link below:")
    print("http://127.0.0.1:8000")
    print("\n" + "="*50 + "\n")
    
    # Run the new Flask app
    app.run(host="127.0.0.1", port=8000, debug=True)
