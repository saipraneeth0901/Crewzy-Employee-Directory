import uvicorn
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.main import app

if __name__ == "__main__":
    
    from app.init_db import init_db
    init_db()
    

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=False
    )
