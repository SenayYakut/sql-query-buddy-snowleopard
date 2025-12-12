# 🐆 SQL Query Buddy - SnowLeopard AI Edition

**AI-Powered Text-to-SQL with SnowLeopard AI - No RAG Pipeline Needed!**

This version replaces the traditional ChromaDB RAG + GPT-4 pipeline with **SnowLeopard AI**, demonstrating:
- ⚡ **Real-time SQL generation** without vector databases
- 🎯 **95% accuracy out of the box** with zero tuning
- 🚀 **No MCP setup, no context engineering** - just works!

---

## 🌟 What Makes This Different?

### Original Version (RAG-based):
- ✅ ChromaDB for schema embeddings
- ✅ GPT-4 for SQL generation
- ✅ Manual schema embedding required
- ⚠️ Setup time: 15-30 minutes
- ⚠️ Requires vector database maintenance

### SnowLeopard Version:
- ✅ Direct SnowLeopard API integration
- ✅ No vector database needed
- ✅ No schema embedding required
- ⚡ Setup time: 2 minutes
- 🎯 ~95% accuracy out of the box

---

## 🚀 Quick Start

### 1. Get SnowLeopard Credentials

1. **Get API Key**: [https://auth.snowleopard.ai/account/api_keys](https://auth.snowleopard.ai/account/api_keys)
2. **Upload Database**:
   - Go to [https://try.snowleopard.ai/datafiles](https://try.snowleopard.ai/datafiles)
   - Upload `backend/db/retail.db`
   - Copy the **Datafile ID**

### 2. Backend Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (much simpler than RAG version!)
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
SNOWLEOPARD_API_KEY=your_api_key_here
SNOWLEOPARD_DATAFILE_ID=your_datafile_id_here
EOF
```

### 3. Start Backend

```bash
uvicorn backend.main:app --reload --port 8001
```

Backend runs on: **http://localhost:8001**

### 4. Frontend Setup

```bash
# Open new terminal
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend runs on: **http://localhost:3000**

---

## 🎯 Usage

1. Open **http://localhost:3000**
2. Ask natural language questions:
   - "Show me the top 5 customers"
   - "Which products cost more than $100?"
   - "How many orders were placed this year?"

SnowLeopard automatically:
- Understands your database schema
- Generates accurate SQL
- Returns results instantly

---

## 📊 Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SnowLeopard AI** - Text-to-SQL API (replaces RAG pipeline)
- **SQLite** - Sample retail database

### Frontend
- **React 18** - Modern UI library
- **TypeScript** - Type-safe JavaScript

---

## 🔥 API Endpoints

### Query Endpoint
```http
POST /rag/query
Content-Type: application/json

{
  "question": "Show me the top 5 customers",
  "session_id": "default",
  "user_id": "anonymous"
}
```

**Response:**
```json
{
  "sql": "SELECT ...",
  "results": [...],
  "insights": "SnowLeopard analysis...",
  "explanation": "Query explanation...",
  "optimization": "95% accuracy out of the box!",
  "execution_time_ms": 12.34,
  "powered_by": "SnowLeopard AI"
}
```

### Health Check
```http
GET /rag/health
```

---

## 📁 Project Structure

```
sql-query-buddy-snowleopard/
├── backend/
│   ├── db/
│   │   ├── retail.db          # SQLite database
│   │   └── schema.sql         # Database schema
│   ├── rag/
│   │   ├── snowleopard_client.py  # SnowLeopard API client
│   │   └── router.py          # FastAPI endpoints
│   └── main.py               # FastAPI app
├── frontend/
│   ├── src/
│   │   ├── RagQuery.tsx      # Main UI component (SnowLeopard themed)
│   │   └── App.tsx           # App entry point
│   └── package.json
├── requirements.txt          # Python dependencies (minimal!)
├── .env                      # SnowLeopard credentials
└── README.md
```

---

## 🆚 Comparison with RAG Version

| Feature | RAG Version | SnowLeopard Version |
|---------|------------|---------------------|
| Setup Time | 15-30 mins | 2 mins |
| Dependencies | 15+ packages | 5 packages |
| Vector DB | Required (ChromaDB) | Not needed |
| Schema Embedding | Manual | Automatic |
| Accuracy | ~85-90% (needs tuning) | ~95% (out of box) |
| Context Engineering | Required | Not needed |
| Token Usage | High (schema + context) | Optimized |

---

## 🎓 For Hackathon Demo

### Demo Flow:
1. **Show Original RAG Version** (http://localhost:3000 on port 8000)
   - Point out the complexity
   - Mention vector database requirement

2. **Show SnowLeopard Version** (http://localhost:3000 on port 8001)
   - Highlight simplicity
   - Same results, no RAG pipeline
   - Much faster setup

3. **Key Talking Points:**
   - "No vector databases needed"
   - "95% accuracy out of the box"
   - "Zero tuning required"
   - "Production-ready in minutes, not weeks"

---

## 📝 Sample Database

Includes retail database with:
- **customers** - Customer information
- **products** - Product catalog
- **orders** - Order records
- **order_items** - Order line items

---

## 🔗 Resources

- **SnowLeopard Docs**: [https://docs.snowleopard.ai](https://docs.snowleopard.ai)
- **SnowLeopard Playground**: [https://try.snowleopard.ai](https://try.snowleopard.ai)
- **API Documentation**: [https://docs.snowleopard.ai/endpoints](https://docs.snowleopard.ai/endpoints)

---

## 🏆 Built for SnowLeopard Hackathon

**December 12, 2025 - Bloomberg SF**

Demonstrating how SnowLeopard eliminates the complexity of RAG pipelines while delivering better accuracy!

---

**Powered by SnowLeopard AI** 🐆
