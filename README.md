# WeirdBoard (Django REST + React Kanban System)

WeirdBoard is an interactive Kanban-style task management system. Built with a Django REST Framework backend and a dynamic React frontend, it provides users with a clean interface for organizing work across distinct project boards with actionable task statuses.

## 🎯 Purpose
To demonstrate robust full-stack API integration, focusing on relational data integrity (Boards to Tasks), custom state-management workflows, and client-side data filtering algorithms.

## 📸 Architecture & Workflow

```mermaid
flowchart TD
    subgraph Client [React Frontend]
        App["App.jsx (Main View)"]
        State["React Local State"]
        Filter["filter_chikichiki (Helper)"]
    end
    
    subgraph Server [Django REST API]
        BoardRouter["TakhtiViewSet"]
        TaskRouter["KaajViewSet"]
        Helper["chikichiki_saver (Validation)"]
    end
    
    subgraph Database [SQLite]
        BoardModel["Takhti (Board)"]
        TaskModel["Kaaj (Task)"]
    end
    
    App -->|"GET Boards & Tasks"| BoardRouter
    App -->|"GET Boards & Tasks"| TaskRouter
    BoardRouter -->|"Query All"| BoardModel
    TaskRouter -->|"Query All"| TaskModel
    App -->|"Update State"| State
    State -->|"Filter Tasks by Board ID"| Filter
    App -->|"POST New Task"| Helper
    Helper -->|"Validate Payload"| TaskModel
```

## ✨ Features

- **Relational Data Mapping**: Implements a structured 1:N relationship between Boards (`Takhti`) and Tasks (`Kaaj`). 
- **Task State Workflow**: Supports a functional 3-state task lifecycle representing standard Kanban phases: `baaki` (Todo) → `cholche` (In Progress) → `xatam` (Done).
- **Client-Side Filtering Engine**: The React frontend intentionally extracts array manipulation into custom helper functions (`filter_chikichiki`) to efficiently sort large datasets mapped to specific active boards.
- **Defensive API Logic**: The DRF ViewSets utilize custom validation wrappers (`chikichiki_saver`) ensuring malformed requests without task descriptions (`shuru`) are properly rejected with HTTP 400 status codes.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `Takhti` for Board, `Kaaj` for Task, `chikichiki_saver`) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/WeirdBoard.git
   cd WeirdBoard/backend
   ```
2. **Install Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django djangorestframework django-cors-headers
   ```
3. **Run Migrations & Populate Test Data**:
   ```bash
   python manage.py migrate
   python populate_data.py
   python manage.py runserver
   ```

### Frontend Setup
1. **Navigate to the frontend**:
   ```bash
   cd ../frontend
   ```
2. **Install & Run**:
   ```bash
   npm install
   npm run dev
   ```

### Running Tests
A custom shell script is provided to verify backend logic:
```bash
./test_kaaj.sh
```

## 📜 License
MIT License
