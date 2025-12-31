# 📡 UMKM API Documentation - Untuk Frontend Developer

## Base URL
```
Development: http://localhost:8000
Production: https://your-app.herokuapp.com
```

---

## 🔐 Authentication (Opsional - bisa ditambahkan nanti)

Saat ini API **tidak pakai authentication** untuk simplicity.

Jika mau ditambahkan nanti:
```
Header: Authorization: Bearer <token>
```

---

## 📊 API Endpoints

### **1. Health Check**

#### `GET /health`
Check API status

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "service": "UMKM API v2.0"
}
```

---

### **2. Sentiment Analysis**

#### `POST /api/sentiment/predict`
Analyze sentiment untuk single text

**Request Body:**
```json
{
  "text": "Makanannya enak banget, pelayanan ramah, harga murah!"
}
```

**Response:**
```json
{
  "status": "success",
  "text": "Makanannya enak banget, pelayanan ramah, harga murah!",
  "predictions": {
    "food_quality": {
      "sentiment": "positive",
      "confidence": 0.94
    },
    "service": {
      "sentiment": "positive",
      "confidence": 0.89
    },
    "price": {
      "sentiment": "positive",
      "confidence": 0.87
    }
  },
  "metadata": {
    "model": "Logistic Regression + TF-IDF",
    "model_loaded": true,
    "data_source": "trained_model"
  }
}
```

**Response Fields:**
- `sentiment`: "positive" | "neutral" | "negative"
- `confidence`: float (0.0 - 1.0)

---

#### `POST /api/sentiment/predict-batch`
Analyze sentiment untuk multiple texts

**Request Body:**
```json
{
  "texts": [
    "Makanan enak",
    "Pelayanan lambat",
    "Harga terjangkau"
  ]
}
```

**Response:**
```json
{
  "status": "success",
  "count": 3,
  "results": [
    {
      "text": "Makanan enak",
      "predictions": {
        "food_quality": {"sentiment": "positive", "confidence": 0.92},
        "service": {"sentiment": "neutral", "confidence": 0.65},
        "price": {"sentiment": "neutral", "confidence": 0.58}
      }
    },
    ...
  ]
}
```

---

### **3. Content Generation**

#### `POST /api/content/caption`
Generate caption suggestions

**Request Body:**
```json
{
  "sentiment_analysis": {
    "food_quality": "positive",
    "service": "positive",
    "price": "neutral"
  },
  "location": "Malang",
  "theme": "product"
}
```

**Response:**
```json
{
  "status": "success",
  "captions": [
    "Nikmati kelezatan yang menggugah selera dengan pelayanan prima di Malang! 😋 Buruan mampir!",
    "Coba menu spesial yang bikin nagih, staf yang ramah di Malang! 🔥 Yuk langsung datang!",
    "Must try hidangan berkualitas premium dengan pelayanan profesional di Malang! 💯"
  ],
  "count": 3,
  "metadata": {
    "based_on": {...},
    "theme": "product"
  }
}
```

---

#### `POST /api/content/hashtags`
Generate hashtag recommendations

**Request Body:**
```json
{
  "sentiment_analysis": {
    "food_quality": "positive",
    "service": "positive",
    "price": "positive"
  },
  "location": "Malang"
}
```

**Response:**
```json
{
  "status": "success",
  "hashtags": [
    "#umkm",
    "#kuliner",
    "#makanenak",
    "#foodporn",
    "#pelayananramah",
    "#murah",
    "#kulinermalang",
    "#makananmalang"
  ],
  "count": 8
}
```

---

#### `POST /api/content/posting-time`
Get optimal posting time suggestions

**Request Body:** (empty or optional)
```json
{}
```

**Response:**
```json
{
  "status": "success",
  "suggestions": [
    {
      "time": "11:00-13:30",
      "day": "All days",
      "reason": "Peak lunch time - engagement tertinggi",
      "engagement_potential": "very_high",
      "best_content": "Menu makan siang, promo lunch"
    },
    {
      "time": "17:30-20:00",
      "day": "All days",
      "reason": "Dinner planning - orang cari inspirasi",
      "engagement_potential": "very_high",
      "best_content": "Menu dinner, promo malam"
    }
  ],
  "count": 5
}
```

---

#### `POST /api/content/complete`
Generate complete content package (ALL IN ONE!)

**Request Body:**
```json
{
  "sentiment_analysis": {
    "food_quality": "positive",
    "service": "positive",
    "price": "neutral"
  },
  "location": "Malang",
  "theme": "product"
}
```

**Response:**
```json
{
  "status": "success",
  "content_package": {
    "captions": [
      "Caption 1...",
      "Caption 2...",
      "Caption 3..."
    ],
    "hashtags": [
      "#umkm",
      "#kuliner",
      ...
    ],
    "posting_times": [
      {
        "time": "11:00-13:30",
        "day": "All days",
        "reason": "Peak lunch time",
        "engagement_potential": "very_high"
      },
      ...
    ],
    "content_strategy": [
      "✅ Fokus highlight: food_quality, service",
      "💡 Strategi: Maksimalkan promosi aspek positif",
      "🎯 Overall: Sentiment positif dominan"
    ]
  },
  "metadata": {
    "sentiment_analysis": {...},
    "location": "Malang",
    "theme": "product",
    "generation_method": "fully_automated"
  }
}
```

---

### **4. Analytics (Optional)**

#### `GET /api/analytics/summary`
Get analytics summary

**Response:**
```json
{
  "status": "success",
  "summary": {
    "total_predictions": 0,
    "model_version": "2.0.0",
    "model_type": "Logistic Regression + TF-IDF",
    "model_loaded": true
  }
}
```

---

## 🔄 Typical Frontend Flow

### **Flow 1: Analyze Review → Generate Content**

```javascript
// Step 1: Analyze sentiment
const analyzeSentiment = async (reviewText) => {
  const response = await fetch('http://localhost:8000/api/sentiment/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({text: reviewText})
  });
  
  const data = await response.json();
  return data.predictions;
};

// Step 2: Generate content based on sentiment
const generateContent = async (sentimentResults, location) => {
  // Extract just sentiment labels
  const sentimentSimple = {
    food_quality: sentimentResults.food_quality.sentiment,
    service: sentimentResults.service.sentiment,
    price: sentimentResults.price.sentiment
  };
  
  const response = await fetch('http://localhost:8000/api/content/complete', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      sentiment_analysis: sentimentSimple,
      location: location
    })
  });
  
  return await response.json();
};

// Usage
const sentiment = await analyzeSentiment("Makanan enak, pelayanan bagus!");
const content = await generateContent(sentiment, "Malang");

console.log(content.content_package.captions);
console.log(content.content_package.hashtags);
```

---

## 🎨 UI Components yang Dibutuhkan

### **1. Sentiment Analysis Page**
- Input textarea untuk review
- Button "Analyze"
- Result display:
  - Food Quality: badge (positive/neutral/negative) + confidence bar
  - Service: badge + confidence bar
  - Price: badge + confidence bar

### **2. Content Generator Page**
- Display sentiment results (from analysis)
- Location input field
- Theme selector (dropdown)
- Button "Generate Content"
- Result display:
  - Caption suggestions (3 variants) - copyable
  - Hashtags - copyable as group
  - Posting times - table with recommendations
  - Strategy advice - list

### **3. Dashboard Page** (optional)
- Total predictions count
- Model status indicator
- Recent analyses (if saved to DB)

---

## 🛠️ Frontend Tech Stack (Rekomendasi)

### **React:**
```bash
npx create-react-app umkm-frontend
cd umkm-frontend
npm install axios react-router-dom
```

### **API Service (React):**
```javascript
// src/services/api.js
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export const api = {
  analyzeSentiment: (text) => 
    axios.post(`${API_BASE_URL}/api/sentiment/predict`, {text}),
  
  generateContent: (sentimentAnalysis, location) =>
    axios.post(`${API_BASE_URL}/api/content/complete`, {
      sentiment_analysis: sentimentAnalysis,
      location
    }),
  
  healthCheck: () => 
    axios.get(`${API_BASE_URL}/health`)
};
```

---

## ⚠️ CORS Configuration

Backend API **sudah enable CORS** untuk semua origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all (development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Untuk production, ganti `allow_origins` dengan domain frontend yang spesifik!**

---

## 🧪 Testing API (sebelum integrate)

### **Via Swagger UI:**
Buka: http://localhost:8000/docs

### **Via cURL:**
```bash
# Test sentiment
curl -X POST "http://localhost:8000/api/sentiment/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "Makanan enak!"}'

# Test content generation
curl -X POST "http://localhost:8000/api/content/complete" \
  -H "Content-Type: application/json" \
  -d '{
    "sentiment_analysis": {
      "food_quality": "positive",
      "service": "positive",
      "price": "neutral"
    },
    "location": "Malang"
  }'
```

### **Via Postman:**
Import OpenAPI schema dari: http://localhost:8000/openapi.json

---

## 📦 Response Status Codes

- `200 OK` - Success
- `400 Bad Request` - Invalid input
- `422 Unprocessable Entity` - Validation error
- `500 Internal Server Error` - Server error

---

## 🐛 Error Response Format

```json
{
  "detail": "Error message here"
}
```

---

## 📞 Contact Backend Developer

Jika ada pertanyaan atau butuh endpoint tambahan:
- Check Swagger docs: http://localhost:8000/docs
- Check ReDoc: http://localhost:8000/redoc

---

## ✅ Checklist Frontend Developer

- [ ] Setup React project
- [ ] Test API dengan cURL/Postman
- [ ] Create API service layer
- [ ] Build Sentiment Analysis page
- [ ] Build Content Generator page
- [ ] Handle loading states
- [ ] Handle errors
- [ ] Style dengan Tailwind/Material-UI
- [ ] Test integration end-to-end
- [ ] Deploy frontend

---

**API sudah siap! Tinggal consume dari frontend!** 🚀
