# Lexi Take Home - Senior Backend Engineer

This project is a backend API built using **FastAPI** for Lexi's Senior Backend Engineer assessment.  
It replicates the **Jagriti Consumer Court portal** search flow for District Consumer Courts (DCDRC).

---

## 🚀 Features
- Search cases by:
  - Case number
  - Complainant
  - Respondent
  - Complainant’s advocate
  - Respondent’s advocate
  - Industry type
  - Judge
- List available states and commissions
- REST API with Swagger UI documentation

---

## 🛠 Tech Stack
- **Python 3**
- **FastAPI**
- **Uvicorn**
- **Requests**

---

## ⚙️ Setup Instructions

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd LEXI-ASSESSMENT

   # Lexi Assessment Project

This is a FastAPI-based backend project created as part of the assessment task.

---

## 🚀 How to Run Locally

Follow these steps to set up and run the project on your system:

```bash
# 1. Clone the repository
git clone https://github.com/Rinki29b/lexi-assessment.git
cd lexi-assessment

# 2. Create and activate virtual environment
# For Windows:
python -m venv venv
venv\Scripts\activate

# For Mac/Linux:
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn main:app --reload
