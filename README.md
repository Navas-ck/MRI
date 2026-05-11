# Brain MRI Disease Detection API

A comprehensive FastAPI-based web application for brain MRI disease detection using deep learning with AI-powered medical report generation.

## 🚀 Features

- **AI-Powered MRI Analysis**: Upload brain MRI images for automated disease detection using a trained CNN model
- **Medical Report Generation**: Automatically generates professional clinical reports using Google Generative AI (Gemini 1.5 Flash)
- **Confidence Scoring**: Shows model confidence levels for predictions
- **User Authentication**: Secure JWT-based login and registration system
- **Scan History**: Track patient scan results over time with database storage
- **Heatmap Visualization**: Visual explanations of model predictions using GradCAM
- **Responsive Web Interface**: Modern HTML/CSS/JavaScript frontend

## 🧠 Supported Conditions

The model detects the following brain conditions:
- **Glioma**: Brain tumor originating from glial cells
- **Meningioma**: Tumor arising from the meninges
- **No Tumor**: Normal brain tissue
- **Pituitary**: Tumors affecting the pituitary gland

## 🏗️ Architecture

### Backend (FastAPI)
- **CNN Model**: ResNet18-based classifier trained on brain MRI dataset
- **Report Generation**: Google Gemini 1.5 Flash for clinical report creation
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: JWT tokens with bcrypt password hashing
- **Preprocessing**: OpenCV-based image preprocessing pipeline

### Frontend
- **HTML/CSS/JavaScript**: Responsive web interface
- **File Upload**: Drag-and-drop MRI image upload
- **Real-time Results**: Instant prediction display with confidence scores
- **Medical Reports**: Professional clinical report generation

## 📋 Prerequisites

- Python 3.8+
- Google AI Studio API Key (for report generation)
- Trained PyTorch model file (`brain_mri_model_updated.pth`)

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd brain
```

### 2. Get Google AI Studio API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_AI_API_KEY=your_actual_api_key_here
```

**⚠️ Security Warning**: Never commit the `.env` file to version control. It's included in `.gitignore`.

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at `http://localhost:8000`

## 📁 Project Structure

```
brain/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── dependencies.py  # JWT authentication dependencies
│   │   └── jwt_handler.py   # JWT token management
│   ├── llm/
│   │   └── report.py        # Google AI medical report generation
│   ├── model/
│   │   ├── cnn.py           # CNN model loading and architecture
│   │   ├── gradcam.py       # GradCAM heatmap generation
│   │   └── predict.py       # Model prediction logic
│   ├── models/
│   │   ├── __init__.py
│   │   ├── database.py      # SQLAlchemy database models
│   │   └── schemas.py       # Pydantic schemas
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication API routes
│   │   └── scan.py          # Scan analysis API routes
│   └── utils/
│       └── preprocess.py    # Image preprocessing utilities
├── frontend/
│   ├── index.html           # Landing page
│   ├── login.html           # User login page
│   ├── register.html        # User registration page
│   ├── dashboard.html       # Main dashboard
│   ├── scan_history.html    # Scan history page
│   ├── profile.html         # User profile page
│   ├── script.js            # Frontend JavaScript
│   └── style.css            # Frontend styling
├── static/
│   └── heatmaps/            # Generated GradCAM heatmaps
├── training/
│   └── train.py             # Model training script
├── brain_mri_model.pth      # Original trained model
├── brain_mri_model_updated.pth  # Updated model (currently used)
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (API keys)
├── .gitignore               # Git ignore rules
├── IMPLEMENTATION_SUMMARY.md # Implementation details
├── SETUP_GUIDE.md           # Setup instructions
└── README.md               # This file
```

## 🔧 API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout

### Scan Analysis
- `POST /scan/analyze` - Upload and analyze MRI image
- `GET /scan/history` - Get user's scan history
- `GET /scan/{scan_id}` - Get specific scan details

### Frontend Pages
- `GET /` - Landing page
- `GET /login` - Login page
- `GET /register` - Registration page
- `GET /dashboard` - User dashboard
- `GET /scan_history` - Scan history page

## 🧪 Usage

### Web Interface
1. Register/Login to access the dashboard
2. Upload a brain MRI image (JPG/PNG format)
3. View real-time prediction results with confidence scores
4. Generate AI-powered medical reports
5. View GradCAM heatmaps for model explainability
6. Access scan history and previous results

### API Usage
```python
import requests

# Login
response = requests.post("http://localhost:8000/auth/login",
    json={"username": "user", "password": "pass"})
token = response.json()["access_token"]

# Upload and analyze image
headers = {"Authorization": f"Bearer {token}"}
files = {"file": open("mri_image.jpg", "rb")}
response = requests.post("http://localhost:8000/scan/analyze",
    files=files, headers=headers)

print(response.json())
```

## 🤖 Model Details

### CNN Architecture
- **Base Model**: ResNet18 (pretrained on ImageNet)
- **Output Classes**: 4 (glioma, meningioma, notumor, pituitary)
- **Input Size**: 224x224 pixels
- **Framework**: PyTorch

### Training
- **Dataset**: Brain MRI images
- **Optimizer**: Adam
- **Loss Function**: Cross-Entropy Loss
- **Training Script**: `training/train.py`

## 📊 Report Generation

The system generates comprehensive medical reports including:
1. **Patient Information**: Examination details and demographics
2. **Clinical Findings**: Detailed analysis of detected conditions
3. **Confidence Assessment**: Model confidence levels and reliability
4. **Clinical Impression**: Professional medical interpretation
5. **Recommendations**: Suggested next steps and follow-up
6. **Medical Disclaimer**: Important legal and ethical notices

### Fallback Mechanism
- If Google AI API is unavailable, generates formatted fallback reports
- Ensures system remains functional without internet connectivity

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: bcrypt for secure password storage
- **CORS Protection**: Configured CORS middleware
- **API Key Protection**: Environment variable-based API key management
- **File Upload Validation**: Secure file handling and validation

## 📋 Dependencies

### Core Dependencies
- `fastapi` - Modern Python web framework
- `uvicorn` - ASGI server for FastAPI
- `torch` & `torchvision` - PyTorch deep learning framework
- `opencv-python` - Computer vision library
- `pillow` - Image processing library

### AI & ML
- `google-generativeai` - Google AI SDK for report generation
- `transformers` - Hugging Face transformers
- `grad-cam` - Gradient-weighted Class Activation Mapping

### Database & Auth
- `sqlalchemy` - SQL toolkit and ORM
- `python-jose[cryptography]` - JWT encoding/decoding
- `passlib[bcrypt]` - Password hashing
- `pydantic` - Data validation

### Utilities
- `python-dotenv` - Environment variable management
- `python-multipart` - Multipart form data handling
- `numpy` - Numerical computing
- `fpdf` - PDF generation

## 🚀 Deployment

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Deployment
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Medical Disclaimer

**This application is for research and educational purposes only.** The AI-generated reports and predictions are not a substitute for professional medical diagnosis. Always consult qualified healthcare professionals for medical advice, diagnosis, and treatment. The developers and maintainers of this software are not liable for any medical decisions made based on the output of this system.

## 📞 Support

For questions, issues, or contributions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation in `IMPLEMENTATION_SUMMARY.md` and `SETUP_GUIDE.md`

---

**Built with ❤️ using FastAPI, PyTorch, and Google Generative AI**