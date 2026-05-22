# 📖 Story Generator

An automated story generation system built with **Python**, **Flask**, and **JSON**.

## Project Structure

```
story_generator/
├── app.py               ← Flask backend + story engine
├── requirements.txt     ← Dependencies
├── README.md
└── templates/
    └── index.html       ← Frontend UI
```

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://127.0.0.1:5000
```

## Features

- **4 Genres**: Fantasy, Sci-Fi, Mystery, Adventure
- **6 Hero Types**: Knight, Rogue, Wizard, Engineer, Detective, Explorer
- **4 Moods**: Dark, Heroic, Mysterious, Whimsical
- **Dynamic names**: Auto-generated hero names every story
- **Random mode**: "Surprise Me" button for instant random stories
- **3 API endpoints**:
  - `POST /generate` — generate with chosen inputs
  - `GET  /random`   — fully random story
  - `GET  /options`  — list all available options (JSON)

## API Usage

```bash
# Generate a specific story
curl -X POST http://127.0.0.1:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"genre":"fantasy","hero_type":"wise wizard","mood":"dark"}'

# Random story
curl http://127.0.0.1:5000/random
```
