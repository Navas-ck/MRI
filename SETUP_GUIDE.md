# Brain MRI Disease Detection API with Google AI Medical Reports

A FastAPI-based web application for brain MRI disease detection using deep learning with AI-powered medical report generation.

## Setup Instructions

### 1. Get Google AI Studio API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 2. Configure Environment Variables

Create a `.env` file in the root directory with your API key:

```env
GOOGLE_AI_API_KEY=your_api_key_here
```

**⚠️ Security Warning**: Never commit the `.env` file to version control. It's included in `.gitignore` for this reason.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at `http://localhost:8000`

## Features

- **MRI Brain Scan Analysis**: Upload brain MRI images for AI-powered disease detection
- **Medical Report Generation**: Automatically generates professional clinical reports using Google Generative AI (Gemini)
- **Confidence Scoring**: Shows model confidence levels for predictions
- **User Authentication**: Secure login and registration system
- **Scan History**: Track patient scan results over time
- **Heatmap Visualization**: Visual explanations of model predictions using GradCAM

## API Models

The application uses:
- **Detection Model**: Deep learning CNN for disease classification
- **Report Model**: Google Gemini 1.5 Flash for generating clinical-style medical reports

## Supported Conditions

The model detects the following brain conditions:
- Normal
- Tumor
- Stroke
- Alzheimer's
- Infection

## Report Generation

The system generates comprehensive medical reports including:
1. Examination details
2. Findings and analysis
3. Clinical impression
4. Confidence statement
5. Medical disclaimer

All reports include appropriate disclaimers that they are AI-assisted analysis and require professional medical review.

## Project Structure

```
brain/
├── app/
│   ├── main.py           # FastAPI application
│   ├── auth/             # Authentication logic
│   ├── llm/              # Report generation (Google AI)
│   ├── model/            # CNN model and predictions
│   ├── models/           # Database models and schemas
│   ├── routes/           # API routes
│   └── utils/            # Preprocessing utilities
├── frontend/             # HTML/CSS/JS frontend
├── training/             # Model training script
├── static/               # Static files and heatmaps
├── .env                  # Environment variables (API keys)
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_AI_API_KEY` | Your Google AI Studio API key for Gemini model |

## Security Notes

1. Never share your API key publicly
2. The `.env` file is in `.gitignore` and will not be committed
3. Use environment variables for all sensitive information
4. API keys should be rotated regularly

## Technologies Used

- **Backend**: FastAPI, SQLAlchemy, PyJWT
- **AI/ML**: PyTorch, OpenCV, GradCAM
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Authentication**: JWT tokens
- **Report Generation**: Google Generative AI (Gemini)

## License

This project is for educational and research purposes.

## Disclaimer

This is an AI-assisted analysis tool and NOT a substitute for professional medical diagnosis. Always consult with qualified medical professionals for clinical assessment and treatment decisions.
