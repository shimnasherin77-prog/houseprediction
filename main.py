from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import numpy as np
from sklearn.linear_model import LinearRegression

app = FastAPI()

# Serve static files (CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates folder
templates = Jinja2Templates(directory="templates")

# Sample ML model (replace with your trained model)
model = LinearRegression()
model.coef_ = np.array([50, 10000, 15000, 20000])  # example coefficients
model.intercept_ = 50000

# Location mapping
location_mapping = {
    0: "Aluva",
    1: "Edapally",
    2: "Kakkanad",
    3: "Panampilly Nagar",
    4: "Vyttila"
}

# Home  page - GET route
@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Predict route - POST
@app.post("/predict")
async def predict(
    request: Request,
    area: float = Form(...),
    bedrooms: int = Form(...),
    bathrooms: int = Form(...),
    location: int = Form(...)
):
    # Prepare input for ML model
    features = np.array([[area, bedrooms, bathrooms, location]])
    predicted_price = model.predict(features)[0]

    # Map numeric location to name
    location_name = location_mapping.get(location, "Unknown")

    # Render template with prediction
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "predicted_price": round(predicted_price, 2),
            "area": area,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "location": location
        }
    )


