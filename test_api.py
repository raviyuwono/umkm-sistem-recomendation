"""
Test Script untuk UMKM API dengan Trained Model
Test API endpoints dengan model REAL
"""

import requests
import json

API_URL = "http://localhost:8000"

print("="*80)
print("🧪 TESTING UMKM API - WITH TRAINED MODEL")
print("="*80)

# ============================================================================
# TEST 1: Model Status
# ============================================================================
print("\n[TEST 1] Check Model Status")
print("-"*80)

try:
    response = requests.get(f"{API_URL}/model/status")
    data = response.json()
    print(f"Status: {data['status']}")
    
    if data['status'] == 'loaded':
        print("✅ Model LOADED - Will return REAL predictions!")
        print(f"   Models: {data['models']}")
    else:
        print("⚠️  Model NOT loaded - Will return mock data")
        print("   Run: python train_model.py")
except Exception as e:
    print(f"❌ Error: {e}")

# ============================================================================
# TEST 2: Single Prediction
# ============================================================================
print("\n[TEST 2] Single Sentiment Prediction")
print("-"*80)

test_text = "Makanannya enak banget, pelayanan ramah, tapi harganya agak mahal"
print(f"Input: {test_text}")

try:
    response = requests.post(
        f"{API_URL}/api/sentiment/predict",
        json={"text": test_text}
    )
    data = response.json()
    
    print(f"\nStatus: {data['status']}")
    print(f"Data Source: {data['metadata']['data_source']}")
    print(f"\nPredictions:")
    
    for aspect, pred in data['predictions'].items():
        sentiment = pred['sentiment']
        confidence = pred['confidence']
        print(f"  {aspect:15s}: {sentiment:8s} (confidence: {confidence:.2f})")
    
    if data['metadata']['data_source'] == 'trained_model':
        print("\n✅ Using TRAINED MODEL!")
    else:
        print("\n⚠️  Using MOCK DATA")
        
except Exception as e:
    print(f"❌ Error: {e}")

# ============================================================================
# TEST 3: Batch Prediction
# ============================================================================
print("\n[TEST 3] Batch Sentiment Prediction")
print("-"*80)

test_texts = [
    "Enak dan murah!",
    "Pelayanan lambat, makanan dingin",
    "Biasa aja, harga standar"
]

print("Input texts:")
for i, text in enumerate(test_texts, 1):
    print(f"  {i}. {text}")

try:
    response = requests.post(
        f"{API_URL}/api/sentiment/predict-batch",
        json={"texts": test_texts}
    )
    data = response.json()
    
    print(f"\nProcessed: {data['count']} texts")
    print(f"Data Source: {data['metadata']['model']}")
    
    print("\nResults:")
    for i, result in enumerate(data['results'], 1):
        print(f"\n  [{i}] {result['text']}")
        for aspect, pred in result['predictions'].items():
            print(f"      {aspect}: {pred['sentiment']} ({pred['confidence']:.2f})")
    
    print("\n✅ Batch prediction working!")
    
except Exception as e:
    print(f"❌ Error: {e}")

# ============================================================================
# TEST 4: Content Generation
# ============================================================================
print("\n[TEST 4] Content Generation")
print("-"*80)

sentiment_data = {
    "food_quality": "positive",
    "service": "positive",
    "price": "neutral"
}

print(f"Sentiment Input: {sentiment_data}")

try:
    response = requests.post(
        f"{API_URL}/api/content/complete",
        json={
            "sentiment_analysis": sentiment_data,
            "location": "Malang",
            "theme": "product"
        }
    )
    data = response.json()
    
    content = data['content_package']
    
    print("\n📝 Generated Captions:")
    for i, caption in enumerate(content['captions'], 1):
        print(f"  {i}. {caption}")
    
    print("\n#️⃣  Generated Hashtags:")
    print(f"  {' '.join(content['hashtags'][:10])}")
    
    print("\n⏰ Optimal Posting Times:")
    for time in content['posting_times'][:2]:
        print(f"  {time['time']} ({time['day']}) - {time['reason']}")
    
    print("\n✅ Content generation working!")
    
except Exception as e:
    print(f"❌ Error: {e}")

# ============================================================================
# TEST 5: Compare Multiple Texts
# ============================================================================
print("\n[TEST 5] Compare Different Sentiments")
print("-"*80)

compare_texts = [
    ("Positive", "Makanannya enak, pelayanan ramah, harga terjangkau!"),
    ("Mixed", "Enak tapi pelayanan lambat dan harga mahal"),
    ("Negative", "Makanan tidak enak, pelayanan buruk, harga mahal")
]

print("Comparing sentiments:\n")

for label, text in compare_texts:
    try:
        response = requests.post(
            f"{API_URL}/api/sentiment/predict",
            json={"text": text}
        )
        data = response.json()
        preds = data['predictions']
        
        print(f"[{label}] {text[:50]}...")
        print(f"  Food: {preds['food_quality']['sentiment']:8s} ({preds['food_quality']['confidence']:.2f})")
        print(f"  Service: {preds['service']['sentiment']:8s} ({preds['service']['confidence']:.2f})")
        print(f"  Price: {preds['price']['sentiment']:8s} ({preds['price']['confidence']:.2f})")
        print()
        
    except Exception as e:
        print(f"❌ Error: {e}\n")

print("✅ Comparison complete!")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*80)
print("📊 TEST SUMMARY")
print("="*80)

try:
    # Check if model is loaded
    response = requests.get(f"{API_URL}/model/status")
    model_status = response.json()
    
    if model_status['status'] == 'loaded':
        print("\n✅ API is using TRAINED MODEL")
        print("   Predictions are REAL with actual confidence scores")
        print("\n🎉 System ready for production!")
    else:
        print("\n⚠️  API is using MOCK DATA")
        print("   To use trained model:")
        print("   1. Run: python train_model.py")
        print("   2. Restart: python main.py")
    
except Exception as e:
    print(f"\n❌ Could not connect to API")
    print("   Make sure server is running: python main.py")

print("\n" + "="*80)
