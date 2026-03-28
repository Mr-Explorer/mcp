🚀 MCP vs Traditional Tool Execution (Hands-on Demo)

This project demonstrates a real-world comparison between MCP (Model Context Protocol) and traditional tool execution using a simple MySQL user table with CRUD operations.

📌 What This Project Shows
How LLMs interact with MCP server
How LLMs interact without MCP (manual tool execution)
Real database operations (Create, Read, Update, Delete)
Multi-model support:
ChatGPT
Claude
Gemini
Azure OpenAI

🧠 Key Concept
MCP acts as a bridge between LLMs and real-world systems (like databases), enabling structured, secure, and dynamic interactions.

🏗️ Project Structure
MCP/
│
├── mcp/                  # MCP-based implementation
│   ├── azure.py
│   ├── chatgpt.py
│   ├── claude.py
│   ├── gemini.py
│   ├── db_tools.py
│   └── mcp_server.py
│
├── without_mcp/          # Traditional tool execution
│   ├── azure.py
│   ├── chatgpt.py
│   ├── claude.py
│   ├── gemini.py
│   ├── db_tools.py
│   └── tool_executor.py
│
├── mysqlconnect.py       # DB connection
├── sample_db.sql         # Sample user table
├── .env                  # Environment variables
└── README.md

⚙️ Setup Instructions
1. Clone the repo
git clone <your-repo-url>
cd MCP
2. Create virtual environment
python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate     # (Windows)
3. Install dependencies
pip install -r requirements.txt
4. Setup MySQL
Create database
Run:
source sample_db.sql;
5. Configure .env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=testdb

OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GOOGLE_API_KEY=
AZURE_API_KEY=
▶️ How to Run
🔹 Without MCP
python without_mcp/chatgpt.py

👉 LLM manually decides tool → executes via tool_executor.py

🔹 With MCP
python mcp/chatgpt.py

👉 LLM connects to MCP server → dynamically selects DB operations

🔄 Example Operations
Create user
Fetch user
Update user
Delete user

💡 Why This Matters
Modern applications are moving toward:
AI-driven interfaces
Conversational workflows
Real-time actions (not just answers)

👉 MCP enables this shift.

📈 Future Enhancements
Add authentication layer
Extend to APIs (not just DB)
Add UI chatbot interface
Integrate vector DB + RAG

👨‍💻 Author
Sathish Kumar
Project Manager • AI Solutions Architect