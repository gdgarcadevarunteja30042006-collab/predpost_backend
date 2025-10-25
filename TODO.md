# TODO: Fix Errors in Predictive Maintenance Project

## Issues Identified
1. **Typo in train_model.py**: `model_dir = "backened/models"` should be `"backend/models"`. ✅ Fixed
2. **Import in utils.py**: `from database import alerts_col` should be `from backend.database import alerts_col`. ✅ Fixed to `from backend.services.db_service import alerts_col`
3. **Feature mismatch in utils.py**: `compute_health_score` uses `'rpm'` and `'current'`, but model expects `'rpm_dev'` and `'current_delta'`. ✅ Fixed
4. **Duplicate database setup**: `database.py` and `db_service.py` both connect to MongoDB with different configs (env var vs hardcoded URI). ✅ Consolidated into db_service.py with env var
5. **Path in train_model.py**: `pd.read_csv("data/synthetic_dataset.csv")` assumes run from root; if from backend/, use `"../data/synthetic_dataset.csv"`. ✅ Fixed
6. **Unused utils.py**: Functions not called in current flow; consider removing or integrating if needed. ⏳ Pending
7. **No .env file**: `database.py` expects `MONGO_URI` from env; add .env.example. ✅ Added .env

## Steps to Fix
- [x] Fix typo in `backend/train_model.py`: Change `"backened/models"` to `"backend/models"`.
- [x] Update import in `backend/utils.py`: Change to `from backend.services.db_service import alerts_col`.
- [x] Fix features in `backend/utils.py` `compute_health_score`: Replace `'rpm'` with `'rpm_dev'` and `'current'` with `'current_delta'`.
- [x] Consolidate database connections: Merge `database.py` and `db_service.py` into one, using env var for URI.
- [x] Adjust path in `backend/train_model.py`: Change to `pd.read_csv("../data/synthetic_dataset.csv")` if running from backend/.
- [x] Create `.env` file with `MONGO_URI=mongodb://localhost:27017/`.
- [x] Test the API after fixes: GET / works, POST /predict works.
- [x] Remove unused `backend/database.py` if no longer needed.
- [x] Update scikit-learn version in requirements.txt to 1.7.0.
- [x] Add dotenv load in backend/main.py.
