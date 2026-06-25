from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "EcoGuardianAI_Project_Report.pdf"


REPORT = [
    ("EcoGuardian AI - Project Information Report", [
        "Project Name: EcoGuardian AI",
        "Domain: Sustainability, Climate Risk Prediction, Environmental Awareness",
        "Project Type: Full-stack AI web application",
        "Prepared For: Project documentation / presentation / review",
        "Date: 25 June 2026",
        "",
        "EcoGuardian AI is a sustainability-focused web application that combines a React frontend, a Django REST backend, a machine learning climate-risk model, Gemini AI chatbot integration, PDF analysis, weather information, and sustainability impact scoring.",
    ]),
    ("1. Project Summary", [
        "EcoGuardian AI helps users understand climate and sustainability risks through interactive tools. Users can enter environmental values such as temperature, humidity, rainfall, wind speed, and water level to predict climate risk. The app also includes a dashboard, prediction history, sustainability score, Gemini-powered chatbot, PDF analyzer, weather intelligence, and an impact calculator.",
        "",
        "Main goal: support climate awareness, disaster preparedness, water conservation, renewable energy awareness, and Sustainable Development Goals (SDGs).",
    ]),
    ("2. Why This Project Is Useful", [
        "Climate events such as floods, droughts, heatwaves, and water scarcity are becoming more frequent. Many users need a simple digital tool to understand risk and get sustainability guidance.",
        "",
        "EcoGuardian AI is useful because it:",
        "- Predicts climate risk using machine learning.",
        "- Gives recommendations based on risk level.",
        "- Shows recent prediction history and sustainability score.",
        "- Provides an AI assistant for sustainability-related questions.",
        "- Extracts text from PDFs and maps documents to climate risks and SDGs.",
        "- Shows weather data for quick local awareness.",
        "- Calculates a simple carbon/sustainability impact score.",
    ]),
    ("3. Main Features", [
        "1. Climate Risk Prediction",
        "Users submit temperature, humidity, rainfall, wind speed, and water level. The backend ML model predicts Low, Medium, or High climate risk and returns a recommendation.",
        "",
        "2. Analytics Dashboard",
        "Displays climate indicators, charts, prediction history, risk distribution, and sustainability progress.",
        "",
        "3. AI Sustainability Chatbot",
        "Uses Google Gemini API to answer questions related to sustainability, climate change, floods, droughts, water conservation, renewable energy, and SDGs.",
        "",
        "4. PDF Analyzer",
        "Accepts uploaded PDF files, extracts readable text, creates a summary, identifies generic risks, gives recommendations, and maps the document to SDGs.",
        "",
        "5. Impact Calculator",
        "Calculates a carbon-style score using electricity usage, water usage, and transport mode.",
        "",
        "6. Weather Intelligence",
        "Fetches current weather data using wttr.in for Jaipur by default.",
    ]),
    ("4. Technology Stack", [
        "Frontend:",
        "- React 19.2.6",
        "- Vite 8.0.12",
        "- React Router DOM 7.18.0",
        "- Axios 1.18.0",
        "- Tailwind CSS 4.3.1",
        "- Recharts 3.8.1",
        "- React Icons 5.6.0",
        "",
        "Backend:",
        "- Python 3.13.5",
        "- Django 6.0.6",
        "- Django REST Framework 3.16.1",
        "- django-cors-headers 4.9.0",
        "- Gunicorn 23.0.0",
        "- WhiteNoise 6.11.0",
        "",
        "AI and ML:",
        "- Google Generative AI SDK 0.8.5",
        "- Gemini API",
        "- scikit-learn 1.8.0",
        "- pandas 2.3.3",
        "- joblib 1.5.2",
        "- RandomForestClassifier",
        "",
        "Document and External Data:",
        "- PyPDF2 3.0.1 for PDF text extraction",
        "- requests 2.32.5 for weather API calls",
        "- wttr.in weather endpoint",
    ]),
    ("5. Frontend Architecture", [
        "Frontend folder: frontend/",
        "",
        "Important files:",
        "- src/App.jsx: defines application routes.",
        "- src/services/api.js: Axios instance and backend base URL.",
        "- src/pages/Home.jsx: landing/home page with SDG and feature sections.",
        "- src/pages/Prediction.jsx: climate risk input form.",
        "- src/pages/Dashboard.jsx: analytics dashboard.",
        "- src/pages/Chatbot.jsx: AI assistant UI.",
        "- src/pages/PdfAnalyzer.jsx: PDF upload and analysis screen.",
        "- src/pages/ImpactCalculator.jsx: sustainability impact calculator.",
        "- src/pages/Weather.jsx: weather intelligence page.",
        "- src/components/: reusable charts, cards, navbar, history, and score components.",
        "",
        "Frontend routing:",
        "- /",
        "- /prediction",
        "- /dashboard",
        "- /chatbot",
        "- /pdf-analyzer",
        "- /impact-calculator",
        "- /weather",
    ]),
    ("6. Backend Architecture", [
        "Backend folder: backend/",
        "",
        "Important files:",
        "- manage.py: Django project command runner.",
        "- config/settings.py: environment, apps, middleware, database, CORS, static config.",
        "- config/urls.py: includes climate API under /api/.",
        "- climate/models.py: ClimatePrediction database model.",
        "- climate/serializers.py: DRF serializer for predictions.",
        "- climate/urls.py: API endpoint routing.",
        "- climate/views.py: API logic for prediction, dashboard data, chatbot, PDF analysis, impact calculator, and weather.",
        "- climate/ml/train_model.py: trains RandomForestClassifier.",
        "- climate/ml/predict.py: loads saved climate_model.pkl and predicts risk.",
        "- climate_model.pkl: trained ML model file.",
        "- climate_data.csv: training dataset.",
    ]),
    ("7. API Endpoints", [
        "Base API path: /api/",
        "",
        "POST /api/predict-risk/",
        "Input: temperature, humidity, rainfall, wind_speed, water_level.",
        "Output: risk and recommendation.",
        "",
        "GET /api/history/",
        "Returns latest 10 climate predictions.",
        "",
        "GET /api/sustainability-score/",
        "Returns climate_preparedness, water_awareness, and overall_score.",
        "",
        "POST /api/chat/",
        "Sends user question to Gemini. The response is restricted to sustainability, climate, floods, droughts, water conservation, renewable energy, and SDGs.",
        "",
        "POST /api/analyze-pdf/",
        "Accepts a PDF file and returns summary, risks, recommendations, and SDG alignment.",
        "",
        "POST /api/impact-calculator/",
        "Input: electricity, water, transport.",
        "Output: carbon_score and rating.",
        "",
        "GET /api/weather/?city=Jaipur",
        "Returns city, temperature, humidity, and weather condition.",
    ]),
    ("8. Machine Learning Workflow", [
        "Training file: backend/climate/ml/train_model.py",
        "",
        "Steps:",
        "1. Read climate_data.csv using pandas.",
        "2. Select features: temperature, humidity, rainfall, wind_speed, water_level.",
        "3. Select target column: risk.",
        "4. Train RandomForestClassifier from scikit-learn.",
        "5. Save trained model as climate_model.pkl using joblib.",
        "",
        "Prediction file: backend/climate/ml/predict.py",
        "",
        "At runtime, the saved model is loaded and used to classify climate risk from user input.",
    ]),
    ("9. AI Chatbot", [
        "The chatbot uses Google Gemini through google-generativeai. The API key is read from backend/.env using GEMINI_API_KEY. The selected model can be configured using GEMINI_MODEL.",
        "",
        "Prompt behavior:",
        "- The assistant identity is EcoGuardian AI.",
        "- It should answer only about sustainability, climate change, floods, droughts, water conservation, renewable energy, and SDGs.",
        "",
        "Important note:",
        "If the Gemini API key is invalid, missing, unauthorized, or quota-exhausted, the backend returns a clear error message instead of pretending that a fallback answer is Gemini output.",
    ]),
    ("10. Database", [
        "Database engine: SQLite by default.",
        "Database file: backend/db.sqlite3 during local development.",
        "",
        "Main table/model: ClimatePrediction",
        "Fields:",
        "- temperature",
        "- humidity",
        "- rainfall",
        "- wind_speed",
        "- water_level",
        "- risk_level",
        "- created_at",
        "",
        "The prediction history API reads recent records from this model.",
    ]),
    ("11. Deployment", [
        "Frontend deployment:",
        "- Vercel configuration exists in frontend/vercel.json.",
        "- Vercel rewrite sends all routes to index.html for React Router.",
        "- API URL is controlled by VITE_API_BASE_URL or defaults to the Render backend URL.",
        "",
        "Backend deployment:",
        "- Render configuration exists in render.yaml.",
        "- Backend root directory: backend.",
        "- Build command installs requirements, collects static files, and runs migrations.",
        "- Start command uses gunicorn config.wsgi:application.",
        "- Environment variables include DEBUG, ALLOWED_HOSTS, CORS_ALLOWED_ORIGINS, DJANGO_SECRET_KEY, and GEMINI_API_KEY.",
    ]),
    ("12. Environment Variables", [
        "Backend .env variables:",
        "- GEMINI_API_KEY: Google AI Studio Gemini API key.",
        "- GEMINI_MODEL: Gemini model name such as gemini-1.5-flash.",
        "- DJANGO_SECRET_KEY: Django secret key.",
        "- DEBUG: True or False.",
        "- ALLOWED_HOSTS: allowed backend hostnames.",
        "- CORS_ALLOWED_ORIGINS: frontend origins allowed to call backend.",
        "",
        "Frontend environment:",
        "- VITE_API_BASE_URL: backend API base URL.",
        "",
        "Security note: real API keys must not be committed to GitHub or shared publicly.",
    ]),
    ("13. How To Run Locally", [
        "Backend:",
        "1. cd backend",
        "2. pip install -r requirements.txt",
        "3. python manage.py migrate",
        "4. python manage.py runserver",
        "",
        "Frontend:",
        "1. cd frontend",
        "2. npm install",
        "3. npm run dev",
        "",
        "Build frontend:",
        "- npm run build",
        "",
        "Train ML model again:",
        "- cd backend",
        "- python climate/ml/train_model.py",
    ]),
    ("14. Current Strengths", [
        "- Covers multiple sustainability workflows in one platform.",
        "- Has both ML prediction and AI chatbot capabilities.",
        "- Includes dashboard, charts, prediction history, and SDG alignment.",
        "- Uses environment variables for secrets and deployment configuration.",
        "- Backend API design is simple and easy to extend.",
        "- Frontend has separate pages for each feature.",
    ]),
    ("15. Limitations And Improvements", [
        "Current limitations:",
        "- Gemini depends on API key validity and available quota.",
        "- PDF analyzer currently uses simple text extraction and fixed risk/recommendation lists.",
        "- Weather endpoint defaults to Jaipur and does not yet include city input on the frontend.",
        "- Some frontend files contain old commented code and encoding artifacts in emoji text.",
        "- ML model quality depends on climate_data.csv size and quality.",
        "",
        "Future improvements:",
        "- Add user login and personalized dashboards.",
        "- Add city search for weather.",
        "- Improve PDF analyzer with Gemini-based document summarization.",
        "- Add stronger validation for prediction input fields.",
        "- Add charts based on real prediction history instead of static demo data.",
        "- Add tests for backend APIs and frontend components.",
        "- Migrate from deprecated google-generativeai package to newer google-genai package.",
    ]),
    ("16. Conclusion", [
        "EcoGuardian AI is a practical full-stack sustainability project. It demonstrates modern frontend development, REST API design, machine learning prediction, AI chatbot integration, PDF processing, weather data usage, and deployment readiness.",
        "",
        "The project is suitable for sustainability awareness, climate risk education, academic presentation, internship submission, and further development into a stronger environmental decision-support system.",
    ]),
]


def load_font(size, bold=False):
    font_names = [
        "arialbd.ttf" if bold else "arial.ttf",
        "calibrib.ttf" if bold else "calibri.ttf",
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
    ]

    for name in font_names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue

    return ImageFont.load_default()


def draw_wrapped(draw, text, xy, font, fill, max_width, line_gap=8):
    x, y = xy
    if text == "":
        return y + font.size + line_gap

    approx_chars = max(20, int(max_width / (font.size * 0.52)))
    lines = []
    for raw_line in text.splitlines():
        wrapped = textwrap.wrap(raw_line, width=approx_chars) or [""]
        lines.extend(wrapped)

    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + line_gap

    return y


def render_pdf():
    page_w, page_h = 1240, 1754
    margin_x = 90
    margin_top = 80
    margin_bottom = 80

    title_font = load_font(42, bold=True)
    section_font = load_font(30, bold=True)
    body_font = load_font(24)
    footer_font = load_font(16)

    pages = []
    page_num = 1

    def new_page():
        image = Image.new("RGB", (page_w, page_h), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, page_w, 28), fill=(22, 163, 74))
        draw.rectangle((0, page_h - 28, page_w, page_h), fill=(14, 116, 144))
        return image, draw, margin_top

    image, draw, y = new_page()

    for section_title, lines in REPORT:
        estimated_height = 70 + (len(lines) * 40)
        if y + estimated_height > page_h - margin_bottom:
            draw.text((margin_x, page_h - 58), f"EcoGuardian AI Project Report | Page {page_num}", font=footer_font, fill=(80, 80, 80))
            pages.append(image)
            page_num += 1
            image, draw, y = new_page()

        font = title_font if section_title.startswith("EcoGuardian AI") else section_font
        draw.text((margin_x, y), section_title, font=font, fill=(15, 82, 55))
        y += font.size + 26

        for line in lines:
            if y > page_h - margin_bottom - 60:
                draw.text((margin_x, page_h - 58), f"EcoGuardian AI Project Report | Page {page_num}", font=footer_font, fill=(80, 80, 80))
                pages.append(image)
                page_num += 1
                image, draw, y = new_page()

            color = (30, 41, 59)
            if line.endswith(":") and not line.startswith("-"):
                y = draw_wrapped(draw, line, (margin_x, y), body_font, (14, 116, 144), page_w - 2 * margin_x)
            else:
                y = draw_wrapped(draw, line, (margin_x, y), body_font, color, page_w - 2 * margin_x)

        y += 28

    draw.text((margin_x, page_h - 58), f"EcoGuardian AI Project Report | Page {page_num}", font=footer_font, fill=(80, 80, 80))
    pages.append(image)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    first, rest = pages[0], pages[1:]
    first.save(OUTPUT, "PDF", resolution=100.0, save_all=True, append_images=rest)
    print(OUTPUT)


if __name__ == "__main__":
    render_pdf()
