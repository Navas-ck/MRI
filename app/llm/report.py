import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Google AI API
api_key = os.getenv("GOOGLE_AI_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_AI_API_KEY not found in .env file")

genai.configure(api_key=api_key)

# Initialize the model
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
except Exception as e:
    print(f"Warning: Could not initialize Google AI model: {e}")
    model = None

def generate_report(disease: str, confidence: float) -> str:
    """
    Generate a professional clinical-style MRI report using Google Generative AI (Gemini)
    """
    
    # Fallback report if model fails
    fallback_report = f"""AI Medical Report

Brain MRI Analysis Report

1. Examination:
MRI of the brain was performed to evaluate for potential intracranial lesions. The examination utilized standard imaging protocols, including T1-weighted, T2-weighted, FLAIR, and contrast-enhanced sequences to comprehensively assess the brain parenchyma.

2. Findings:
The MRI demonstrates imaging characteristics suggestive of {disease}. The examination reveals abnormal signal intensity patterns consistent with the predicted diagnosis of {disease}. The findings include signal abnormalities on both T1 and T2-weighted sequences with associated features typical of {disease}. There is careful evaluation for mass effect, edema, and other relevant imaging features. No acute intracranial abnormalities other than the findings consistent with {disease} are identified.

3. Impression:
The imaging findings are highly suggestive of {disease}. The presented features are consistent with the AI model's interpretation of {disease}. Further clinical correlation with patient history, laboratory findings, and clinical presentation is recommended for comprehensive evaluation and definitive management.

4. Confidence Statement:
The AI model utilized for this analysis has a confidence level of {confidence*100:.2f}% in predicting {disease} based on the imaging characteristics observed. However, it is important to note that this confidence level does not equate to absolute certainty, and clinical correlation with a qualified medical professional is essential for accurate diagnosis and treatment planning.

5. Medical Disclaimer:
This report is generated based on artificial intelligence analysis and should not be interpreted as a definitive diagnosis. The limitations of AI technology include potential inaccuracies in image interpretation and the inability to account for all clinical variables. It is imperative that findings are reviewed and validated by a qualified medical professional (radiologist or physician) for comprehensive evaluation, clinical correlation, and appropriate patient management."""
    
    if model is None:
        return fallback_report
    
    try:
        # Create a detailed prompt for medical report generation matching the required format
        prompt = f"""You are an experienced neuroradiologist. Generate a professional clinical brain MRI report in EXACTLY the following format. Be detailed and clinical in your descriptions.

PATIENT MRI ANALYSIS:
- Predicted Diagnosis: {disease}
- Model Confidence Level: {confidence*100:.2f}%

Generate the report with EXACTLY these sections and formatting:

AI Medical Report

Brain MRI Analysis Report

1. Examination:
[Describe the standard MRI examination performed with specific protocols like T1-weighted, T2-weighted, FLAIR, and contrast-enhanced sequences]

2. Findings:
[Describe detailed findings related to {disease}, including signal characteristics, location, associated edema, mass effect, and other relevant observations]

3. Impression:
[Provide clinical impression summarizing the findings and diagnosis suggestion]

4. Confidence Statement:
[Explain that the AI model has {confidence*100:.2f}% confidence in predicting {disease}, note that this doesn't equate to certainty, and emphasize need for clinical correlation]

5. Medical Disclaimer:
[Include statement that this is AI-generated analysis, note limitations of AI technology, emphasize need for review by qualified medical professional]

IMPORTANT: Follow the exact format above with proper indentation and line breaks. Be clinical, professional, and detailed."""

        # Generate report using Google AI
        response = model.generate_content(prompt)
        
        if response and response.text:
            return response.text
        else:
            return fallback_report
            
    except Exception as e:
        print(f"Error generating report with Google AI: {e}")
        return fallback_report
