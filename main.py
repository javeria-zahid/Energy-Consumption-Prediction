from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import pandas as pd
import joblib

# -----------------------------
# Load trained pipeline
# -----------------------------
model = joblib.load("model.joblib")

# -----------------------------
# Create FastAPI app
# -----------------------------
app = FastAPI(title="Energy Consumption Prediction")

# -----------------------------
# Mount Static Folder
# -----------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")

# -----------------------------
# Templates
# -----------------------------
templates = Jinja2Templates(directory="templates")


# =====================================================
# HOME PAGE
# =====================================================
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request,
        "home.html",
        {
        }
    )


# =====================================================
# DASHBOARD PAGE
# =====================================================
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):

    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {
        }
    )


# =====================================================
# PREDICTION PAGE (GET)
# =====================================================
@app.get("/predict", response_class=HTMLResponse)
async def predict_page(request: Request):

    return templates.TemplateResponse(
        request,
        "predict.html",
        {
            "prediction": None
        }
    )


# =====================================================
# PREDICTION PAGE (POST)
# =====================================================
@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,

    date: str = Form(...),

    Lagging_Current_Reactive_Power_kVarh: float = Form(...),

    Leading_Current_Reactive_Power_kVarh: float = Form(...),

    CO2_tCO2: float = Form(...),

    Lagging_Current_Power_Factor: float = Form(...),

    Leading_Current_Power_Factor: float = Form(...),

    NSM: int = Form(...),

    WeekStatus: str = Form(...),

    Day_of_week: str = Form(...),

    Load_Type: str = Form(...),

    Hour: int = Form(...),

    Day_of_Week: int = Form(...),

    Month: int = Form(...),

    Weekend: int = Form(...),

    Power_Factor_Ratio: float = Form(...),

    High_Load: int = Form(...)
):

    # ----------------------------------
    # Create dataframe
    # ----------------------------------

    data = pd.DataFrame({

        "date":[date],

        "Lagging_Current_Reactive.Power_kVarh":[Lagging_Current_Reactive_Power_kVarh],

        "Leading_Current_Reactive_Power_kVarh":[Leading_Current_Reactive_Power_kVarh],

        "CO2(tCO2)":[CO2_tCO2],

        "Lagging_Current_Power_Factor":[Lagging_Current_Power_Factor],

        "Leading_Current_Power_Factor":[Leading_Current_Power_Factor],

        "NSM":[NSM],

        "WeekStatus":[WeekStatus],

        "Day_of_week":[Day_of_week],

        "Load_Type":[Load_Type],

        "Hour":[Hour],

        "Day_of_Week":[Day_of_Week],

        "Month":[Month],

        "Weekend":[Weekend],

        "Power_Factor_Ratio":[Power_Factor_Ratio],

        "High_Load":[High_Load]

    })

    # ----------------------------------
    # Prediction
    # ----------------------------------

    prediction = model.predict(data)[0]

    return templates.TemplateResponse(
        request,
        "predict.html",

        {
            "prediction": round(float(prediction),2)

        }

    )
