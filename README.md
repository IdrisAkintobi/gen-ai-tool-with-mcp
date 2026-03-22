# GenAI Tools with Model Context Protocol (MCP)

Building GenAI Tools with Model Context Protocol (MCP)

## Quick Start

1. **Backend Setup:**
   ```bash
   cd ui
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Frontend Setup:**
   ```bash
   cd ../frontend
   npm install
   ```

3. **Start the Application:**
   ```bash
   cd ..
   ./start.sh
   ```

4. **Access the Application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## Workshop Structure

- `backend/` - Python FastAPI backend with Strands Agents
- `frontend/` - React frontend application
- `start.sh` - Convenience script to start both services

## Requirements

- Python 3.11+
- Node.js 18+
- AWS credentials configured for Bedrock access

# Explore more examples

git clone https://github.com/modelcontextprotocol/servers

git clone https://github.com/strandslabs/mcp-examples

git clone https://github.com/aws-samples/bedrock-agents-examples

# Try advanced tutorials
git clone https://github.com/langchain-ai/langchain-tutorials
