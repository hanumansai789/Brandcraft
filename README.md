# ✦ BrandCraft — Generative AI-Powered Branding Automation System

A full-stack AI branding platform that automates brand name generation, logo creation, content writing, sentiment analysis, and brand consulting — powered by OpenRouter, Hugging Face image models, and IBM Watson.

---

## 🚀 Quick Start (5 minutes)

### 1. Clone & Setup

```bash
cd brandcraft
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
# Create a .env file in the project folder with:
# OPENROUTER_API_KEY=your_key
# HF_TOKEN=your_token
# IBM_API_KEY=your_key
# IBM_URL=your_service_url
```

### 3. Run the App

```bash
cd backend
python -m uvicorn main:app --reload --port 8000
```

Open: **http://localhost:8000**

---

## 🔑 Getting API Keys

### OpenRouter API (required for text generation)
1. Go to https://openrouter.ai/keys
2. Create an API key
3. Copy into `OPENROUTER_API_KEY`

### Hugging Face Token (Required for Logo — Free)
1. Create account at https://huggingface.co
2. Go to Settings > Access Tokens
3. Create a token with **Read** permissions
4. Copy into `HF_TOKEN`

### IBM Watson NLU (Required for Sentiment Analysis)
1. Go to https://cloud.ibm.com/catalog/services/natural-language-understanding
2. Create a **Lite** (free) instance
3. Go to Manage > Credentials
4. Copy API key → `IBM_API_KEY`
5. Copy the URL → `IBM_URL`
> If IBM Watson is not configured or fails, sentiment analysis shows an "unavailable" error. Other features still work.

---

## 📁 Project Structure

```
brandcraft/
├── backend/
│   ├── main.py                  # FastAPI app entry point
│   ├── routes/
│   │   ├── brand_name.py        # POST /api/brand-name
│   │   ├── logo.py              # POST /api/logo
│   │   ├── content.py           # POST /api/content
│   │   ├── sentiment.py         # POST /api/sentiment
│   │   └── assistant.py         # POST /api/assistant
│   └── services/
│       ├── gemini_service.py    # OpenRouter integration
│       ├── diffusion_service.py # Hugging Face image generation
│       └── ibm_service.py       # IBM Watson NLU integration
├── frontend/
│   └── index.html               # Complete SPA (HTML + CSS + JS)
├── requirements.txt
└── README.md
```

---

## 🛠 Features

| Feature | Endpoint | Powered By |
|---|---|---|
| Brand Name Generator | `POST /api/brand-name` | OpenRouter LLM |
| Logo Generator | `POST /api/logo` | FLUX.1 / Stable Diffusion |
| Content Automation | `POST /api/content` | OpenRouter LLM |
| Sentiment Analysis | `POST /api/sentiment` | IBM Watson NLU |
| Brand Assistant | `POST /api/assistant` | OpenRouter LLM |

---

## 🧪 Test the API

Use the interactive Swagger docs at: **http://localhost:8000/docs**

Or test with curl:
```bash
# Generate brand names
curl -X POST http://localhost:8000/api/brand-name \
  -H "Content-Type: application/json" \
  -d '{"niche": "sustainable coffee", "tone": "friendly", "audience": "millennials"}'

# Generate content
curl -X POST http://localhost:8000/api/content \
  -H "Content-Type: application/json" \
  -d '{"brand_name": "Bloom", "niche": "organic coffee", "content_type": "tagline", "tone": "warm"}'
```

---

## ⚡ Tech Stack

- **Backend**: FastAPI + Uvicorn (Python)
- **Frontend**: Vanilla HTML/CSS/JS (single file SPA)
- **AI Models**:
  - Google `arcee-ai/trinity-large-preview:free` via OpenRouter — text generation
  - FLUX.1-schnell, with Stable Diffusion XL and 1.5 as fallbacks, via Hugging Face
  - IBM Watson NLU — sentiment & emotion analysis
