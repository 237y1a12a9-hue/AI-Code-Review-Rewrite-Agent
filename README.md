AI-Code-Review-Rewrite-Agent
An intelligent code analysis tool that leverages High-Performance AI to help developers identify bugs, fix security vulnerabilities, and optimize code performance in real-time.

🌟 Key Features
AI Code Analysis: Uses the Groq Llama-3/Mixtral models for lightning-fast code reviews.

Bug Detection: Automatically scans for logic errors and potential runtime crashes.

Security Auditing: Flags insecure coding patterns and vulnerabilities.

Smart Rewrites: Provides optimized code snippets to improve readability and speed.

Async Performance: Built on FastAPI for high-concurrency handling.

🛠️ Tech Stack
Backend: FastAPI

AI Engine: Groq API

Server: Uvicorn

Request Handling: HTTPX

Frontend: HTML5, CSS3, JavaScript

📦 Installation & Setup
1. Clone the Project
Bash

git clone https://github.com/237y1a12a9-hue/AI-Code-Review-Rewrite-Agent.git
cd AI-code-review-agent
2. Set Up Virtual Environment
PowerShell

python -m venv venv
# Activate on Windows:
.\venv\Scripts\activate
3. Install Dependencies
Bash

pip install -r requirements.txt
4. Configure Environment Variables
Create a file named .env in the backend/ folder:

Plaintext

GROQ_API_KEY=your_api_key_here
📂 Project Structure
Plaintext

├── backend/
│   ├── main.py            # FastAPI Application Logic
│   ├── .env               # Private API Keys (DO NOT UPLOAD)
│   └── requirements.txt   # Backend Dependencies
├── frontend/
│   ├── index.html         # User Interface
│   └── login.html         # Authentication Page
└── README.md              # Project Documentation
🚀 Running the Application
To start the backend server, run the following command in your terminal:

Bash

uvicorn backend.main:app --reload
Once started, open your browser and navigate to: http://127.0.0.1:8000

📜 Dependencies
The project relies on the following Python packages:

fastapi==0.115.0

uvicorn[standard]==0.30.1

python-dotenv==1.0.0

groq==0.13.0

httpx==0.27.2

python-multipart==0.0.9

Developed by: 237y1a12a9-hue
