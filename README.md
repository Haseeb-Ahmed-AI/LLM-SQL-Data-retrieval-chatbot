# SQL Report Assistant

A full-stack web application that converts plain English questions into SQL queries using GPT-4o-mini, executes them on a local SQLite database, and displays results in a beautiful dashboard.

![SQL Report Assistant](https://img.shields.io/badge/FastAPI-Python-blue) ![SQLite](https://img.shields.io/badge/SQLite-Local%20DB-green) ![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange)

## Features

✅ **Natural Language to SQL**: Ask questions in plain English, GPT converts to SQL  
✅ **Real-Time Execution**: Queries execute instantly on local SQLite database  
✅ **Rich Dashboard UI**: Modern frontend with stats, tables, pagination, and export  
✅ **500 Patient Records**: Pre-seeded realistic patient data with proper distributions  
✅ **No Login Required**: Fully functional without authentication  
✅ **CSV Export**: Download query results as CSV files  
✅ **Schema Viewer**: View database schema directly in the UI  
✅ **Suggestion Chips**: Click pre-written queries for quick examples  

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: Pure HTML + CSS + Vanilla JavaScript (no frameworks)
- **Database**: SQLite (local file-based, no setup needed)
- **AI**: OpenAI GPT-4o-mini API
- **No Docker**: Runs locally with simple pip commands

## Prerequisites

- **Python 3.8+** installed
- **OpenAI API Key** (get it from https://platform.openai.com/api-keys)
- No database setup required (SQLite is file-based)

## Quick Start

### 1. Clone or Download the Project

```bash
cd POC\ SQL
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create Environment File

Create `backend/.env` with your OpenAI API key:

```
OPENAI_API_KEY=sk-your-api-key-here
```

### 4. Seed the Database

This creates `backend/patients.db` with 500 realistic patient records:

```bash
python backend/seed.py
```

Expected output:
```
✓ Database seeded successfully with 500 patient records!
✓ Database file: backend/patients.db
```

### 5. Start the Backend

In one terminal, start the FastAPI server:

```bash
uvicorn backend.main:app --reload
```

Backend will be available at: **http://localhost:8000**

Health check: http://localhost:8000/health

### 6. Open the Frontend

In your browser, open the frontend file in one of these ways:

**Option A: VS Code Live Server (Recommended)**
- Install "Live Server" extension in VS Code
- Right-click `frontend/index.html` → "Open with Live Server"
- Automatically opens at http://localhost:5500

**Option B: Direct File Open**
- Simply open `frontend/index.html` in your browser
- Works on most modern browsers

**Option C: Python HTTP Server**
```bash
cd frontend
python -m http.server 5500
```

### 7. Start Querying!

The frontend is now ready at http://localhost:5500 (or whatever port your live server uses).

Type a question like:
- "Show all male smokers over 40"
- "Unemployed patients with diabetes in Karachi"
- "PhD educated women earning over 50000"

Click **Run Query** and see the results instantly!

## Screenshots

### 1. Application Startup
The application interface ready to accept queries:
![Application Startup](first.png)

### 2. Query Execution
Running a natural language query through the GPT-powered interface:
![Query Execution](seco.png)

### 3. Generated Output
Results displayed in a formatted table with the generated SQL query visible:
![Query Results](out.png)

## Project Structure

```
text-to-sql/
├── backend/
│   ├── main.py              # FastAPI app with all routes
│   ├── database.py          # SQLite connection & query execution
│   ├── seed.py              # Script to seed database with 500 rows
│   ├── schema.py            # Database schema for GPT context
│   ├── .env                 # OpenAI API key (create this file)
│   └── patients.db          # SQLite database (created by seed.py)
├── frontend/
│   └── index.html           # Complete UI (HTML + CSS + JS in one file)
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Database Schema

The application uses a single table: **patients**

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | TEXT | Patient full name |
| age | INTEGER | Age in years |
| gender | TEXT | 'Male' or 'Female' |
| city | TEXT | Pakistani city (Karachi, Lahore, Islamabad, etc.) |
| smoker | INTEGER | 1 = yes, 0 = no |
| employment_status | TEXT | 'Employed', 'Unemployed', or 'Retired' |
| bmi | REAL | Body Mass Index (18-40) |
| diabetes | INTEGER | 1 = yes, 0 = no |
| hypertension | INTEGER | 1 = yes, 0 = no |
| heart_disease | INTEGER | 1 = yes, 0 = no |
| income_usd | INTEGER | Annual income in USD |
| education | TEXT | 'High School', 'Bachelor', 'Master', or 'PhD' |
| marital_status | TEXT | 'Single', 'Married', or 'Divorced' |

### Data Distribution

- **500 realistic records** with proper statistical distributions
- **Smoking**: 38% of males, 18% of females
- **Disease prevalence**: Increases with age
- **Income**: Employed earn more than unemployed/retired
- **BMI**: Realistic range between 18-40

## API Endpoints

### GET /schema
Returns the database schema for reference.

**Response:**
```json
{
  "schema": "Table: patients\nColumns: id, name, age, ..."
}
```

### POST /query
Converts a natural language question to SQL and executes it.

**Request:**
```json
{
  "question": "Show male smokers over 40 with diabetes"
}
```

**Response:**
```json
{
  "sql": "SELECT * FROM patients WHERE gender='Male' AND smoker=1 AND age>40 AND diabetes=1",
  "columns": ["id", "name", "age", "gender", "smoker", "diabetes", ...],
  "rows": [[1, "Ali Khan", 45, "Male", 1, 1, ...], ...],
  "total": 42
}
```

### GET /health
Simple health check endpoint.

**Response:**
```json
{
  "status": "ok"
}
```

## Frontend Features

### Query Input
- Type any question in plain English
- Click suggestion chips for pre-written examples
- Press Ctrl+Enter (or Cmd+Enter) to run query

### Results Display
- **Generated SQL**: Shows the exact SQL query GPT created
- **Stats Cards**: Total rows, average age, smoker percentage, average income
- **Data Table**: Paginated results (20 rows per page) with color-coded badges
- **Pagination**: Navigate through results with Previous/Next buttons
- **CSV Export**: Download all results as a CSV file

### Schema Viewer
- Click "View Database Schema" to see all table columns and their types
- Collapsible panel for easy reference

### Color-Coded Badges
- **Gender**: Blue (Male) or Pink (Female)
- **Yes/No fields**: Green (Yes) or Red (No)
- **Employment Status**: Different colors for Employed/Unemployed/Retired

## Troubleshooting

### "OPENAI_API_KEY not found in .env file"
- Ensure you created `backend/.env` with your API key
- Format should be: `OPENAI_API_KEY=sk-...`
- No quotes needed

### Backend won't start on port 8000
- Another service might be using port 8000
- Kill the process or specify a different port:
  ```bash
  uvicorn backend.main:app --reload --port 8001
  ```
- Update frontend API_BASE in `frontend/index.html` to match

### Frontend can't reach backend (CORS error)
- Ensure backend is running on http://localhost:8000
- Check browser console for error details
- CORS is already enabled in the FastAPI app

### Database file not created
- Run `python backend/seed.py` explicitly
- Check that you're in the project root directory
- Ensure you have write permissions in the backend folder

### Query returns error "Invalid OpenAI API key"
- Double-check your API key in `backend/.env`
- Ensure you have sufficient API credits
- Check that the key starts with `sk-`

### "Model not found" error
- Ensure you're using GPT-4o-mini: `gpt-4o-mini`
- This model is available to all OpenAI API users
- If issues persist, check your API plan at https://platform.openai.com/account/billing/overview

## Example Queries

Try these questions in the UI:

- "Show me all female patients from Karachi"
- "How many patients are employed and have hypertension?"
- "Show patients with diabetes sorted by age"
- "Find all retired patients with income over 40000"
- "Show male smokers without heart disease"
- "List all PhD educated people in Lahore"
- "Find patients with BMI over 35 who are unemployed"
- "Show patients aged 20-30 with no diseases"

## Performance

- **Query execution**: < 100ms for most queries
- **GPT conversion**: ~1-2 seconds (depends on OpenAI API latency)
- **Database**: Optimized for 500+ rows
- **Frontend**: Loads instantly, pagination for smooth scrolling

## Security Notes

⚠️ **This is a local development application. For production:**
- Add authentication and authorization
- Implement SQL injection prevention (parameterized queries)
- Add rate limiting for API endpoints
- Use environment variables for sensitive data
- Add input validation and sanitization
- Run behind HTTPS/TLS
- Add logging and monitoring

## Limitations

- Local SQLite database only (no remote/cloud support)
- Single table (patients) - easily extensible to multiple tables
- No user accounts or data persistence across sessions
- API key stored in local .env file (keep this secure)
- Frontend requires modern browser (Chrome, Firefox, Safari, Edge)

## Future Enhancements

- [ ] Multi-table support with JOIN queries
- [ ] Advanced filtering and visualization
- [ ] Query history and saved queries
- [ ] User authentication and multi-user support
- [ ] Real-time query analytics
- [ ] Custom database uploads
- [ ] Scheduled query reports
- [ ] Export to Excel, PDF, etc.

## License

MIT License - Use freely for personal and commercial projects.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the API endpoint documentation
3. Check browser console for errors
4. Verify OpenAI API key is valid

## Credits

Built with:
- **FastAPI** - Modern Python web framework
- **SQLite** - Lightweight database
- **OpenAI GPT-4o-mini** - Intelligent SQL generation
- **Vanilla JavaScript** - Frontend without dependencies

---

**Happy querying! 🚀**
