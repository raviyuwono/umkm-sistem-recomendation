"""
UMKM API - With Trained Model
Load trained ABSA model dan return prediksi REAL
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import uvicorn
import pickle
import re
from pathlib import Path

app = FastAPI(
    title="UMKM Sentiment & Recommendation API (With Trained Model)",
    description="API dengan model ABSA yang sudah di-training",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://backend.sentinela.my.id",
        "https://absa.sentinela.my.id"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# LOAD TRAINED MODELS
# ============================================================================

MODEL_PATH = Path("data/trained_models")

print("="*80)
print("🔄 LOADING TRAINED MODELS...")
print("="*80)

try:
    # Load vectorizer
    with open(MODEL_PATH / "vectorizer.pkl", 'rb') as f:
        vectorizer = pickle.load(f)
    print("✅ Vectorizer loaded")
    
    # Load models
    models = {}
    for aspect in ['food_quality', 'service', 'price']:
        with open(MODEL_PATH / f"model_{aspect}.pkl", 'rb') as f:
            models[aspect] = pickle.load(f)
        print(f"✅ Model loaded: {aspect}")
    
    # Load label map
    with open(MODEL_PATH / "label_map.pkl", 'rb') as f:
        label_map = pickle.load(f)
    reverse_label_map = {v: k for k, v in label_map.items()}
    print("✅ Label map loaded")
    
    MODEL_LOADED = True
    print("\n🎉 ALL MODELS LOADED SUCCESSFULLY!")
    print("="*80)
    
except Exception as e:
    print(f"\n⚠️  WARNING: Could not load models: {e}")
    print("   API will return mock data")
    print("   Run 'python train_model.py' first to train models")
    print("="*80)
    MODEL_LOADED = False

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def clean_text(text: str) -> str:
    """Clean text (same as training)"""
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+|@\S+|#\S+', '', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def predict_sentiment_real(text: str) -> Dict:
    """Predict sentiment using trained model"""
    if not MODEL_LOADED:
        # Return mock data if model not loaded
        return {
            'food_quality': {'sentiment': 'positive', 'confidence': 0.85},
            'service': {'sentiment': 'positive', 'confidence': 0.80},
            'price': {'sentiment': 'neutral', 'confidence': 0.70}
        }
    
    # Clean text
    text_clean = clean_text(text)
    
    # Vectorize
    text_vec = vectorizer.transform([text_clean])
    
    # Predict for each aspect
    results = {}
    for aspect, model in models.items():
        pred = model.predict(text_vec)[0]
        proba = model.predict_proba(text_vec)[0]
        
        results[aspect] = {
            'sentiment': reverse_label_map[pred],
            'confidence': float(proba[pred])
        }
    
    return results

# ============================================================================
# REQUEST/RESPONSE MODELS
# ============================================================================

class SentimentRequest(BaseModel):
    text: str
    
class BatchSentimentRequest(BaseModel):
    texts: List[str]

class ContentRequest(BaseModel):
    sentiment_analysis: Dict[str, str]
    location: Optional[str] = None
    theme: str = "product"

# ============================================================================
# ENDPOINTS
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "api": "UMKM Sentiment & Recommendation API",
        "version": "2.0.0",
        "model_status": "loaded" if MODEL_LOADED else "not_loaded",
        "message": "Trained model loaded!" if MODEL_LOADED else "Run 'python train_model.py' first",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check"""
    return {
        "status": "healthy",
        "model_loaded": MODEL_LOADED,
        "service": "UMKM API v2.0"
    }

@app.get("/model/status")
async def model_status():
    """Check model status"""
    if MODEL_LOADED:
        return {
            "status": "loaded",
            "models": list(models.keys()),
            "vectorizer": "TF-IDF",
            "message": "Models ready for prediction"
        }
    else:
        return {
            "status": "not_loaded",
            "message": "Run 'python train_model.py' to train models",
            "using": "mock_data"
        }

# ============================================================================
# SENTIMENT ANALYSIS
# ============================================================================

@app.post("/api/sentiment/predict")
async def predict_sentiment(request: SentimentRequest):
    """
    Predict sentiment - REAL MODEL PREDICTION!
    """
    try:
        predictions = predict_sentiment_real(request.text)
        
        return {
            "status": "success",
            "text": request.text,
            "predictions": predictions,
            "metadata": {
                "model": "Logistic Regression + TF-IDF",
                "model_loaded": MODEL_LOADED,
                "data_source": "trained_model" if MODEL_LOADED else "mock_data"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/sentiment/predict-batch")
async def predict_sentiment_batch(request: BatchSentimentRequest):
    """
    Batch prediction - REAL MODEL!
    """
    try:
        results = []
        for text in request.texts:
            predictions = predict_sentiment_real(text)
            results.append({
                "text": text,
                "predictions": predictions
            })
        
        return {
            "status": "success",
            "count": len(results),
            "results": results,
            "metadata": {
                "model": "Logistic Regression + TF-IDF",
                "model_loaded": MODEL_LOADED
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# CONTENT GENERATION
# ============================================================================

@app.post("/api/content/caption")
async def generate_caption(request: ContentRequest):
    """
    Generate caption AUTO-GENERATIVE based on sentiment
    NO HARD-CODED TEXT!
    """
    from content_generator_auto import ContentGenerator
    
    generator = ContentGenerator()
    captions = generator.generate_caption(
        sentiment_analysis=request.sentiment_analysis,
        location=request.location
    )
    
    return {
        "status": "success",
        "captions": captions,
        "count": len(captions),
        "metadata": {
            "based_on": request.sentiment_analysis,
            "theme": request.theme,
            "generation_method": "auto_template_based"
        }
    }

@app.post("/api/content/hashtags")
async def generate_hashtags(request: ContentRequest):
    """
    Generate hashtags AUTO-GENERATIVE based on sentiment
    """
    from content_generator_auto import ContentGenerator
    
    generator = ContentGenerator()
    hashtags = generator.generate_hashtags(
        sentiment_analysis=request.sentiment_analysis,
        location=request.location,
        category="kuliner"
    )
    
    return {
        "status": "success",
        "hashtags": hashtags,
        "count": len(hashtags),
        "metadata": {
            "location": request.location,
            "based_on": request.sentiment_analysis,
            "generation_method": "sentiment_driven"
        }
    }

@app.post("/api/content/posting-time")
async def suggest_posting_time():
    """Suggest optimal posting times"""
    suggestions = [
        {
            "time": "07:00-09:00",
            "day": "Weekdays",
            "reason": "Waktu sarapan, audiens aktif mencari rekomendasi",
            "engagement_potential": "high"
        },
        {
            "time": "11:30-13:30",
            "day": "All days",
            "reason": "Peak lunch time, highest engagement untuk food content",
            "engagement_potential": "very_high"
        },
        {
            "time": "18:00-20:00",
            "day": "All days",
            "reason": "Dinner time, audiens mencari inspirasi makan malam",
            "engagement_potential": "high"
        }
    ]
    
    return {
        "status": "success",
        "suggestions": suggestions,
        "count": len(suggestions)
    }

@app.post("/api/content/complete")
async def generate_complete_content(request: ContentRequest):
    """
    Generate complete content package - FULLY AUTO-GENERATIVE!
    """
    from content_generator_auto import ContentGenerator
    
    generator = ContentGenerator()
    package = generator.generate_complete_package(
        sentiment_analysis=request.sentiment_analysis,
        location=request.location,
        category="kuliner"
    )
    
    return {
        "status": "success",
        "content_package": {
            "captions": package["captions"],
            "hashtags": package["hashtags"],
            "posting_times": package["posting_times"],
            "content_strategy": package["content_strategy"]
        },
        "metadata": {
            "sentiment_analysis": request.sentiment_analysis,
            "location": request.location,
            "theme": request.theme,
            "generation_method": "fully_automated"
        }
    }

# ============================================================================
# ANALYTICS
# ============================================================================

@app.get("/api/analytics/summary")
async def get_analytics_summary():
    """Get analytics summary"""
    return {
        "status": "success",
        "summary": {
            "total_predictions": 0,  # TODO: Track from database
            "model_version": "2.0.0",
            "model_type": "Logistic Regression + TF-IDF",
            "model_loaded": MODEL_LOADED
        }
    }

# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*80)
    print("🚀 UMKM API - WITH TRAINED MODEL")
    print("="*80)
    print()
    if MODEL_LOADED:
        print("✅ Models loaded successfully!")
        print("   Predictions will use TRAINED MODEL")
    else:
        print("⚠️  Models not loaded")
        print("   Run: python train_model.py")
        print("   API will return mock data for now")
    print()
    print("📡 Server: http://localhost:8000")
    print("📚 Docs:   http://localhost:8000/docs")
    print("="*80)
    print()
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
