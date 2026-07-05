# Automatic Number Plate Detection for Indian Vehicles

## Setup

1. Open this workspace in VS Code.
2. The project files are inside `Automatic-Number-plate-detection-for-Indian-vehicles`.
3. A Python virtual environment is expected at `.venv`.
4. Install dependencies with the VS Code task or by running:

   ```powershell
   cd .\Automatic-Number-plate-detection-for-Indian-vehicles
   ..\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

## Run the web app

From the workspace root, run:

```powershell
run-flask.bat
```

Then open:

```text
http://127.0.0.1:5000/
```

## Run the number plate detection program

From the workspace root, run:

```powershell
run-detection.bat
```

This will process images in `Dataset/` and `Search_Image/`.

## Notes

- `Program.py` now handles missing Arduino hardware gracefully.
- The SQLite database is auto-created if it does not exist.
- Use the VS Code tasks in `.vscode/tasks.json` to install and run the app.

## Prerequisites (local)

- Tesseract OCR: Install Tesseract on your machine for `pytesseract` to work.
  - Windows default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`.
  - After installing, confirm the path in `Program.py` at the top: `pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'`.
- Arduino (optional): If you use the physical gate, connect the Arduino and set the correct COM port in `Program.py` (currently `COM4`). If Arduino is absent the program simulates gate open/close.

## Git / Publishing guidance

- Do NOT commit your virtual environment, local DB, or generated images.
- I added a `.gitignore` file that excludes common items: `/.venv`, `/venv`, `__pycache__/`, `*.pyc`, `vehicles.db`, `Automatic-Number-plate-detection-for-Indian-vehicles/static/qrcode.png`, `/uploads/`, `.vscode/`, `.DS_Store`.
- If you want me to push the repo to GitHub, provide the remote URL and confirm you have credentials configured on this machine. I can run the `git` commands here to create the initial commit and push.

## Example git commands to push (run from workspace root)

```bash
git init
git add .
git commit -m "Initial project commit"
git branch -M main
git remote add origin <your-remote-url>
git push -u origin main
```

