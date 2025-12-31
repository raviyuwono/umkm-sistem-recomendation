"""
Training Script untuk ABSA Model - ROBUST VERSION
Handle missing values, invalid labels, dan edge cases
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import pickle
import re
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Path configuration
DATA_PATH = Path("data/raw/dataset_absa_-_Sheet1.csv")
MODEL_PATH = Path("data/trained_models")
MODEL_PATH.mkdir(parents=True, exist_ok=True)

print("="*80)
print("🚀 TRAINING ABSA MODEL - ROBUST VERSION")
print("="*80)

# ============================================================================
# 1. LOAD DATASET
# ============================================================================
print("\n📂 Loading dataset...")

try:
    df = pd.read_csv(DATA_PATH)
    print(f"✅ Dataset loaded: {len(df)} samples")
    print(f"   Columns: {list(df.columns)}")
except Exception as e:
    print(f"❌ Error loading dataset: {e}")
    exit(1)

# ============================================================================
# 2. DATA CLEANING & VALIDATION
# ============================================================================
print("\n🔍 Cleaning and validating data...")

# Check required columns
required_cols = ['review', 'food_quality', 'service', 'price']
missing_cols = [col for col in required_cols if col not in df.columns]
if missing_cols:
    print(f"❌ Missing columns: {missing_cols}")
    exit(1)

print(f"✅ All required columns present")

# Initial data info
print(f"\n📊 Initial data:")
print(f"   Total rows: {len(df)}")
print(f"   Missing values:")
for col in required_cols:
    missing = df[col].isna().sum()
    print(f"     {col}: {missing} ({missing/len(df)*100:.1f}%)")

# Step 1: Drop rows with missing values
df = df.dropna(subset=required_cols)
print(f"\n✅ After dropping NaN: {len(df)} samples")

# Step 2: Convert to string and strip whitespace
for col in required_cols:
    df[col] = df[col].astype(str).str.strip()

# Step 3: Remove empty strings
df = df[df['review'] != '']
df = df[df['food_quality'] != '']
df = df[df['service'] != '']
df = df[df['price'] != '']
print(f"✅ After removing empty strings: {len(df)} samples")

# Step 4: Validate labels
valid_labels = {'positive', 'neutral', 'negative'}

# Convert labels to lowercase for consistency
df['food_quality'] = df['food_quality'].str.lower()
df['service'] = df['service'].str.lower()
df['price'] = df['price'].str.lower()

# Check invalid labels
invalid_food = df[~df['food_quality'].isin(valid_labels)]
invalid_service = df[~df['service'].isin(valid_labels)]
invalid_price = df[~df['price'].isin(valid_labels)]

if len(invalid_food) > 0:
    print(f"⚠️  Found {len(invalid_food)} invalid food_quality labels")
    print(f"   Unique invalid values: {invalid_food['food_quality'].unique()}")

if len(invalid_service) > 0:
    print(f"⚠️  Found {len(invalid_service)} invalid service labels")
    print(f"   Unique invalid values: {invalid_service['service'].unique()}")

if len(invalid_price) > 0:
    print(f"⚠️  Found {len(invalid_price)} invalid price labels")
    print(f"   Unique invalid values: {invalid_price['price'].unique()}")

# Remove rows with invalid labels
df = df[df['food_quality'].isin(valid_labels)]
df = df[df['service'].isin(valid_labels)]
df = df[df['price'].isin(valid_labels)]
print(f"✅ After label validation: {len(df)} samples")

# Check if we have enough data
if len(df) < 100:
    print(f"❌ Not enough data: {len(df)} samples")
    print("   Need at least 100 samples for training")
    exit(1)

# ============================================================================
# 3. PREPROCESS TEXT
# ============================================================================
print("\n🔄 Preprocessing text...")

def clean_text(text):
    """Simple text cleaning"""
    text = str(text).lower()
    # Remove URLs, mentions, hashtags
    text = re.sub(r'http\S+|www\S+|@\S+|#\S+', '', text)
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-z\s]', ' ', text)
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df['review_clean'] = df['review'].apply(clean_text)

# Remove empty reviews after cleaning
df = df[df['review_clean'] != '']
print(f"✅ Text preprocessing done: {len(df)} samples")

if len(df['review_clean'].iloc[0]) > 0:
    print(f"   Example: '{df['review'].iloc[0][:50]}...'")
    print(f"   Clean:   '{df['review_clean'].iloc[0][:50]}...'")

# ============================================================================
# 4. PREPARE LABELS
# ============================================================================
print("\n🏷️  Preparing labels...")

# Label mapping: positive=0, neutral=1, negative=2
label_map = {'positive': 0, 'neutral': 1, 'negative': 2}

# Map labels
df['food_label'] = df['food_quality'].map(label_map)
df['service_label'] = df['service'].map(label_map)
df['price_label'] = df['price'].map(label_map)

# Verify mapping worked
if df['food_label'].isna().any():
    print("❌ Error: Some food labels could not be mapped")
    exit(1)

# Convert to int
df['food_label'] = df['food_label'].astype(int)
df['service_label'] = df['service_label'].astype(int)
df['price_label'] = df['price_label'].astype(int)

print(f"✅ Labels mapped successfully")

# Distribution
print("\n📊 Label distribution:")
for aspect in ['food_quality', 'service', 'price']:
    dist = df[aspect].value_counts()
    print(f"\n{aspect.upper()}:")
    for label, count in dist.items():
        pct = (count / len(df)) * 100
        print(f"  {label:8s}: {count:4d} ({pct:.1f}%)")

# Check class balance
min_class_count = min(
    df['food_quality'].value_counts().min(),
    df['service'].value_counts().min(),
    df['price'].value_counts().min()
)

if min_class_count < 10:
    print(f"\n⚠️  WARNING: Smallest class has only {min_class_count} samples")
    print("   Model might not perform well on minority class")

# ============================================================================
# 5. SPLIT DATASET
# ============================================================================
print("\n✂️  Splitting dataset...")

X = df['review_clean']
y_food = df['food_label']
y_service = df['service_label']
y_price = df['price_label']

try:
    # Split with stratification
    X_train, X_temp, y_food_train, y_food_temp = train_test_split(
        X, y_food, test_size=0.3, random_state=42, stratify=y_food
    )
    X_val, X_test, y_food_val, y_food_test = train_test_split(
        X_temp, y_food_temp, test_size=0.5, random_state=42, stratify=y_food_temp
    )
    
    # Get corresponding labels for other aspects
    train_idx = X_train.index
    val_idx = X_val.index
    test_idx = X_test.index
    
    y_service_train = y_service.loc[train_idx]
    y_service_val = y_service.loc[val_idx]
    y_service_test = y_service.loc[test_idx]
    
    y_price_train = y_price.loc[train_idx]
    y_price_val = y_price.loc[val_idx]
    y_price_test = y_price.loc[test_idx]
    
    print(f"✅ Train: {len(X_train)} samples")
    print(f"✅ Val:   {len(X_val)} samples")
    print(f"✅ Test:  {len(X_test)} samples")
    
except Exception as e:
    print(f"❌ Error splitting data: {e}")
    print("   Trying without stratification...")
    
    # Fallback: split without stratification
    X_train, X_temp, y_food_train, y_food_temp = train_test_split(
        X, y_food, test_size=0.3, random_state=42
    )
    X_val, X_test, y_food_val, y_food_test = train_test_split(
        X_temp, y_food_temp, test_size=0.5, random_state=42
    )
    
    train_idx = X_train.index
    val_idx = X_val.index
    test_idx = X_test.index
    
    y_service_train = y_service.loc[train_idx]
    y_service_val = y_service.loc[val_idx]
    y_service_test = y_service.loc[test_idx]
    
    y_price_train = y_price.loc[train_idx]
    y_price_val = y_price.loc[val_idx]
    y_price_test = y_price.loc[test_idx]
    
    print(f"✅ Train: {len(X_train)} samples")
    print(f"✅ Val:   {len(X_val)} samples")
    print(f"✅ Test:  {len(X_test)} samples")

# ============================================================================
# 6. VECTORIZE TEXT (TF-IDF)
# ============================================================================
print("\n🔢 Vectorizing text with TF-IDF...")

try:
    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=2
    )
    
    X_train_vec = vectorizer.fit_transform(X_train)
    X_val_vec = vectorizer.transform(X_val)
    X_test_vec = vectorizer.transform(X_test)
    
    print(f"✅ TF-IDF shape: {X_train_vec.shape}")
    print(f"   Features: {len(vectorizer.get_feature_names_out())}")
    
except Exception as e:
    print(f"❌ Error vectorizing: {e}")
    exit(1)

# ============================================================================
# 7. TRAIN MODELS
# ============================================================================
print("\n🎓 Training models...")

models = {}

# Train Food Quality model
print("\n[1/3] Training FOOD QUALITY model...")
try:
    model_food = LogisticRegression(
        max_iter=1000, 
        random_state=42, 
        class_weight='balanced',
        solver='liblinear'  # Better for small datasets
    )
    model_food.fit(X_train_vec, y_food_train)
    val_acc_food = model_food.score(X_val_vec, y_food_val)
    print(f"✅ Validation accuracy: {val_acc_food:.4f}")
    models['food_quality'] = model_food
except Exception as e:
    print(f"❌ Error training food model: {e}")
    exit(1)

# Train Service model
print("\n[2/3] Training SERVICE model...")
try:
    model_service = LogisticRegression(
        max_iter=1000, 
        random_state=42, 
        class_weight='balanced',
        solver='liblinear'
    )
    model_service.fit(X_train_vec, y_service_train)
    val_acc_service = model_service.score(X_val_vec, y_service_val)
    print(f"✅ Validation accuracy: {val_acc_service:.4f}")
    models['service'] = model_service
except Exception as e:
    print(f"❌ Error training service model: {e}")
    exit(1)

# Train Price model
print("\n[3/3] Training PRICE model...")
try:
    model_price = LogisticRegression(
        max_iter=1000, 
        random_state=42, 
        class_weight='balanced',
        solver='liblinear'
    )
    model_price.fit(X_train_vec, y_price_train)
    val_acc_price = model_price.score(X_val_vec, y_price_val)
    print(f"✅ Validation accuracy: {val_acc_price:.4f}")
    models['price'] = model_price
except Exception as e:
    print(f"❌ Error training price model: {e}")
    exit(1)

# ============================================================================
# 8. EVALUATE ON TEST SET
# ============================================================================
print("\n" + "="*80)
print("📊 EVALUATION ON TEST SET")
print("="*80)

label_names = ['positive', 'neutral', 'negative']

# Food Quality
print("\n[FOOD QUALITY]")
y_pred_food = model_food.predict(X_test_vec)
acc_food = accuracy_score(y_food_test, y_pred_food)
print(f"Accuracy: {acc_food:.4f}")
print("\nClassification Report:")
print(classification_report(y_food_test, y_pred_food, target_names=label_names, zero_division=0))

# Service
print("\n[SERVICE]")
y_pred_service = model_service.predict(X_test_vec)
acc_service = accuracy_score(y_service_test, y_pred_service)
print(f"Accuracy: {acc_service:.4f}")
print("\nClassification Report:")
print(classification_report(y_service_test, y_pred_service, target_names=label_names, zero_division=0))

# Price
print("\n[PRICE]")
y_pred_price = model_price.predict(X_test_vec)
acc_price = accuracy_score(y_price_test, y_pred_price)
print(f"Accuracy: {acc_price:.4f}")
print("\nClassification Report:")
print(classification_report(y_price_test, y_pred_price, target_names=label_names, zero_division=0))

# ============================================================================
# 8.5 GENERATE CONFUSION MATRIX VISUALIZATIONS
# ============================================================================
print("\n" + "="*80)
print("📊 GENERATING CONFUSION MATRIX VISUALIZATIONS")
print("="*80)

try:
    from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
    import matplotlib.pyplot as plt
    
    # Create output directory for confusion matrices
    cm_output_dir = Path("gambar")
    cm_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Food Quality Confusion Matrix
    print("\n[1/3] Generating Food Quality confusion matrix...")
    cm_food = confusion_matrix(y_food_test, y_pred_food)
    disp_food = ConfusionMatrixDisplay(
        confusion_matrix=cm_food, 
        display_labels=['Positive', 'Neutral', 'Negative']
    )
    fig_food, ax_food = plt.subplots(figsize=(8, 6))
    disp_food.plot(cmap='Blues', ax=ax_food)
    ax_food.set_title('Confusion Matrix - Food Quality', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(cm_output_dir / 'confusion-matrix-food.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✅ Saved: {cm_output_dir / 'confusion-matrix-food.png'}")
    
    # Service Confusion Matrix
    print("\n[2/3] Generating Service confusion matrix...")
    cm_service = confusion_matrix(y_service_test, y_pred_service)
    disp_service = ConfusionMatrixDisplay(
        confusion_matrix=cm_service, 
        display_labels=['Positive', 'Neutral', 'Negative']
    )
    fig_service, ax_service = plt.subplots(figsize=(8, 6))
    disp_service.plot(cmap='Greens', ax=ax_service)
    ax_service.set_title('Confusion Matrix - Service', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(cm_output_dir / 'confusion-matrix-service.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✅ Saved: {cm_output_dir / 'confusion-matrix-service.png'}")
    
    # Price Confusion Matrix
    print("\n[3/3] Generating Price confusion matrix...")
    cm_price = confusion_matrix(y_price_test, y_pred_price)
    disp_price = ConfusionMatrixDisplay(
        confusion_matrix=cm_price, 
        display_labels=['Positive', 'Neutral', 'Negative']
    )
    fig_price, ax_price = plt.subplots(figsize=(8, 6))
    disp_price.plot(cmap='Oranges', ax=ax_price)
    ax_price.set_title('Confusion Matrix - Price', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(cm_output_dir / 'confusion-matrix-price.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✅ Saved: {cm_output_dir / 'confusion-matrix-price.png'}")
    
    print("\n✅ All confusion matrices saved successfully!")
    print(f"   Location: {cm_output_dir.absolute()}")
    
except Exception as e:
    print(f"⚠️  Warning: Could not generate confusion matrices: {e}")
    print("   Training will continue without visualization")

# ============================================================================
# 9. SAVE MODELS
# ============================================================================
print("\n" + "="*80)
print("💾 SAVING MODELS")
print("="*80)

try:
    # Save vectorizer
    vectorizer_path = MODEL_PATH / "vectorizer.pkl"
    with open(vectorizer_path, 'wb') as f:
        pickle.dump(vectorizer, f)
    print(f"✅ Vectorizer saved: {vectorizer_path}")
    
    # Save models
    for aspect, model in models.items():
        model_path = MODEL_PATH / f"model_{aspect}.pkl"
        with open(model_path, 'wb') as f:
            pickle.dump(model, f)
        print(f"✅ Model saved: {model_path}")
    
    # Save label map
    label_map_path = MODEL_PATH / "label_map.pkl"
    with open(label_map_path, 'wb') as f:
        pickle.dump(label_map, f)
    print(f"✅ Label map saved: {label_map_path}")
    
except Exception as e:
    print(f"❌ Error saving models: {e}")
    exit(1)

# ============================================================================
# 10. TEST PREDICTION
# ============================================================================
print("\n" + "="*80)
print("🧪 TEST PREDICTION")
print("="*80)

def predict_sentiment(text):
    """Predict sentiment for a text"""
    # Clean text
    text_clean = clean_text(text)
    
    # Vectorize
    text_vec = vectorizer.transform([text_clean])
    
    # Predict
    results = {}
    reverse_label_map = {v: k for k, v in label_map.items()}
    
    for aspect, model in models.items():
        pred = model.predict(text_vec)[0]
        proba = model.predict_proba(text_vec)[0]
        
        results[aspect] = {
            'sentiment': reverse_label_map[pred],
            'confidence': float(proba[pred])
        }
    
    return results

# Test examples
test_texts = [
    "Makanannya enak banget, pelayanannya ramah, harganya murah!",
    "Rasa biasa aja, pelayanan lambat, harga mahal",
    "Enak tapi pelayanan kurang, harga standar"
]

for i, text in enumerate(test_texts, 1):
    print(f"\n[Example {i}]")
    print(f"Text: {text}")
    result = predict_sentiment(text)
    print("Predictions:")
    for aspect, pred in result.items():
        print(f"  {aspect:12s}: {pred['sentiment']:8s} ({pred['confidence']:.2f})")

# ============================================================================
# 11. SUMMARY
# ============================================================================
print("\n" + "="*80)
print("✅ TRAINING COMPLETED!")
print("="*80)
print(f"\n📊 Final Test Accuracy:")
print(f"  Food Quality: {acc_food:.4f}")
print(f"  Service:      {acc_service:.4f}")
print(f"  Price:        {acc_price:.4f}")
print(f"  Average:      {(acc_food + acc_service + acc_price) / 3:.4f}")

print(f"\n💾 Models saved in: {MODEL_PATH}")
print(f"  - vectorizer.pkl")
print(f"  - model_food_quality.pkl")
print(f"  - model_service.pkl")
print(f"  - model_price.pkl")
print(f"  - label_map.pkl")

print(f"\n🎉 Ready to use in API!")
print("="*80)
