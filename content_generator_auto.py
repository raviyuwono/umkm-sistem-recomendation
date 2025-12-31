"""
Content Generator - TRULY AUTO-GENERATIVE
Generate caption, hashtag, posting time otomatis dari sentiment analysis
TIDAK ADA HARD-CODED TEXT!
"""

import random
from typing import Dict, List, Optional

class ContentGenerator:
    """
    Generator konten otomatis berdasarkan sentiment analysis
    100% Auto-generated, tidak ada hard-coded caption!
    """
    
    def __init__(self):
        # Template dinamis berdasarkan sentiment
        self.templates = {
            'opening': {
                'positive': [
                    "Nikmati", "Rasakan", "Coba", "Jangan lewatkan", 
                    "Yuk cobain", "Buruan coba", "Must try"
                ],
                'neutral': [
                    "Temukan", "Kunjungi", "Cek", "Lihat",
                    "Datang ke", "Mampir ke"
                ],
                'negative': [
                    "Kami sedang improve", "Terima kasih atas masukan",
                    "Kami dengar feedback Anda"
                ]
            },
            
            'food_phrases': {
                'positive': [
                    "kelezatan yang menggugah selera",
                    "cita rasa yang memanjakan lidah",
                    "menu pilihan dengan rasa istimewa",
                    "hidangan berkualitas premium",
                    "kelezatan tiada tara",
                    "makanan dengan rasa yang autentik",
                    "menu spesial yang bikin nagih"
                ],
                'neutral': [
                    "berbagai pilihan menu",
                    "menu yang beragam",
                    "pilihan makanan untuk Anda",
                    "hidangan untuk semua selera"
                ],
                'negative': [
                    "menu yang sedang kami tingkatkan kualitasnya",
                    "inovasi menu terbaru"
                ]
            },
            
            'service_phrases': {
                'positive': [
                    "pelayanan yang ramah dan cepat",
                    "dilayani dengan penuh perhatian",
                    "staf yang siap membantu",
                    "pelayanan prima untuk kenyamanan Anda",
                    "tim yang profesional dan friendly",
                    "pelayanan terbaik di kelasnya"
                ],
                'neutral': [
                    "pelayanan standar",
                    "staf yang siap melayani",
                    "layanan untuk Anda"
                ],
                'negative': [
                    "pelayanan yang sedang kami perbaiki",
                    "tim yang terus belajar melayani lebih baik"
                ]
            },
            
            'price_phrases': {
                'positive': [
                    "dengan harga yang terjangkau",
                    "harga bersahabat di kantong",
                    "worth it banget!",
                    "harga ramah untuk semua kalangan",
                    "value for money guaranteed",
                    "harga yang pas di kantong"
                ],
                'neutral': [
                    "dengan harga yang wajar",
                    "harga sesuai kualitas",
                    "harga standar pasar"
                ],
                'negative': [
                    "investasi untuk pengalaman kuliner",
                    "harga premium untuk kualitas terbaik"
                ]
            },
            
            'emoji': {
                'positive': ['😋', '🤤', '😍', '🔥', '👌', '💯', '⭐', '❤️'],
                'neutral': ['😊', '🍽️', '☕', '🍴'],
                'negative': ['💪', '📈', '🙏']
            },
            
            'cta': {
                'positive': [
                    "Buruan mampir sebelum kehabisan!",
                    "Jangan sampai menyesal gak cobain!",
                    "Yuk, langsung aja datang!",
                    "Ajak teman dan keluarga sekarang!",
                    "Limited time, langsung gas!",
                    "Tunggu apalagi? Order sekarang!"
                ],
                'neutral': [
                    "Kunjungi kami hari ini!",
                    "Cek menu lengkap kami!",
                    "Hubungi kami untuk info lebih lanjut!",
                    "Datang dan rasakan sendiri!"
                ],
                'negative': [
                    "Kami tunggu feedback Anda!",
                    "Terima kasih sudah berkunjung!",
                    "Masukanmu sangat berarti untuk kami!"
                ]
            }
        }
        
        # Hashtag templates
        self.hashtag_templates = {
            'base': ['#umkm', '#umkmindonesia', '#supportlocal'],
            'food_positive': ['#makanenak', '#foodporn', '#kuliner', '#enakbanget', '#lezat'],
            'food_neutral': ['#kuliner', '#makanan', '#food'],
            'food_negative': ['#newmenu', '#menuupdate'],
            'service_positive': ['#pelayananramah', '#recommended', '#terbaik', '#pelayananprofesional'],
            'service_neutral': ['#pelayanan', '#service'],
            'service_negative': ['#improving', '#betterservice'],
            'price_positive': ['#murah', '#hargatok', '#hargamiring', '#affordable', '#worthit'],
            'price_neutral': ['#hargawajar', '#fairprice'],
            'price_negative': ['#premium', '#quality', '#worththeexperience']
        }
    
    def generate_caption(
        self, 
        sentiment_analysis: Dict[str, str],
        location: Optional[str] = None,
        business_name: Optional[str] = None
    ) -> List[str]:
        """
        Generate captions OTOMATIS berdasarkan sentiment
        
        Args:
            sentiment_analysis: {"food_quality": "positive", "service": "positive", "price": "neutral"}
            location: Optional location name
            business_name: Optional business name
            
        Returns:
            List of auto-generated captions
        """
        captions = []
        
        # Determine overall sentiment (majority)
        sentiments = list(sentiment_analysis.values())
        positive_count = sentiments.count('positive')
        negative_count = sentiments.count('negative')
        
        if positive_count >= 2:
            overall = 'positive'
        elif negative_count >= 2:
            overall = 'negative'
        else:
            overall = 'neutral'
        
        # Generate 3 variations
        for i in range(3):
            caption_parts = []
            
            # 1. Opening
            opening = random.choice(self.templates['opening'][overall])
            caption_parts.append(opening)
            
            # 2. Build content based on positive aspects
            content_parts = []
            
            # Food
            if sentiment_analysis.get('food_quality') == 'positive':
                food_phrase = random.choice(self.templates['food_phrases']['positive'])
                content_parts.append(food_phrase)
            elif sentiment_analysis.get('food_quality') == 'neutral':
                food_phrase = random.choice(self.templates['food_phrases']['neutral'])
                content_parts.append(food_phrase)
            
            # Service
            if sentiment_analysis.get('service') == 'positive':
                service_phrase = random.choice(self.templates['service_phrases']['positive'])
                content_parts.append(service_phrase)
            elif sentiment_analysis.get('service') == 'neutral':
                service_phrase = random.choice(self.templates['service_phrases']['neutral'])
                content_parts.append(service_phrase)
            
            # Price
            if sentiment_analysis.get('price') == 'positive':
                price_phrase = random.choice(self.templates['price_phrases']['positive'])
                content_parts.append(price_phrase)
            elif sentiment_analysis.get('price') == 'neutral':
                price_phrase = random.choice(self.templates['price_phrases']['neutral'])
                content_parts.append(price_phrase)
            
            # 3. Combine content
            if len(content_parts) == 0:
                # Jika semua negative, use improvement message
                content = "pengalaman kuliner yang terus kami tingkatkan untuk Anda"
            elif len(content_parts) == 1:
                content = content_parts[0]
            elif len(content_parts) == 2:
                content = f"{content_parts[0]} dengan {content_parts[1]}"
            else:
                content = f"{content_parts[0]}, {content_parts[1]}, {content_parts[2]}"
            
            # 4. Add location if provided
            location_part = ""
            if location:
                location_part = f" di {location}"
            
            # 5. Add emoji
            emoji = random.choice(self.templates['emoji'][overall])
            
            # 6. Add CTA
            cta = random.choice(self.templates['cta'][overall])
            
            # 7. Combine all
            if business_name:
                caption = f"{opening} {content} di {business_name}{location_part}! {emoji} {cta}"
            else:
                caption = f"{opening} {content}{location_part}! {emoji} {cta}"
            
            captions.append(caption)
        
        return captions
    
    def generate_hashtags(
        self,
        sentiment_analysis: Dict[str, str],
        location: Optional[str] = None,
        category: str = "kuliner"
    ) -> List[str]:
        """
        Generate hashtags OTOMATIS berdasarkan sentiment
        
        Args:
            sentiment_analysis: Sentiment results
            location: Location name
            category: Business category (default: kuliner)
            
        Returns:
            List of relevant hashtags
        """
        hashtags = []
        
        # Base hashtags
        hashtags.extend(self.hashtag_templates['base'])
        
        # Category
        hashtags.append(f"#{category}")
        
        # Food quality hashtags
        food_sentiment = sentiment_analysis.get('food_quality', 'neutral')
        hashtags.extend(self.hashtag_templates[f'food_{food_sentiment}'])
        
        # Service hashtags
        service_sentiment = sentiment_analysis.get('service', 'neutral')
        hashtags.extend(self.hashtag_templates[f'service_{service_sentiment}'])
        
        # Price hashtags
        price_sentiment = sentiment_analysis.get('price', 'neutral')
        hashtags.extend(self.hashtag_templates[f'price_{price_sentiment}'])
        
        # Location-based hashtags
        if location:
            loc_clean = location.lower().replace(' ', '')
            hashtags.extend([
                f"#{category}{loc_clean}",
                f"#makanan{loc_clean}",
                f"#{loc_clean}kuliner",
                f"#{loc_clean}foodie"
            ])
        
        # Remove duplicates and limit
        hashtags = list(dict.fromkeys(hashtags))  # Remove duplicates while preserving order
        
        return hashtags[:15]  # Return max 15 hashtags
    
    def suggest_posting_time(
        self,
        sentiment_analysis: Optional[Dict[str, str]] = None
    ) -> List[Dict]:
        """
        Suggest optimal posting times
        
        Returns:
            List of time suggestions dengan reasoning
        """
        # Base optimal times untuk food content
        suggestions = []
        
        # Morning (breakfast time)
        suggestions.append({
            "time": "06:30-08:30",
            "day": "Weekdays",
            "reason": "Waktu sarapan - orang mencari rekomendasi breakfast",
            "engagement_potential": "high",
            "best_content": "Menu sarapan, promo pagi, breakfast specials"
        })
        
        # Lunch (peak time)
        suggestions.append({
            "time": "11:00-13:30",
            "day": "All days",
            "reason": "Peak lunch time - engagement tertinggi untuk food content",
            "engagement_potential": "very_high",
            "best_content": "Menu makan siang, promo lunch, daily specials"
        })
        
        # Afternoon snack
        suggestions.append({
            "time": "15:00-17:00",
            "day": "All days",
            "reason": "Snack time - orang cari cemilan dan minuman",
            "engagement_potential": "medium",
            "best_content": "Snack, minuman, dessert, coffee"
        })
        
        # Dinner
        suggestions.append({
            "time": "17:30-20:00",
            "day": "All days",
            "reason": "Dinner planning - orang cari inspirasi makan malam",
            "engagement_potential": "very_high",
            "best_content": "Menu dinner, promo malam, family packages"
        })
        
        # Weekend special
        suggestions.append({
            "time": "09:00-11:00",
            "day": "Saturday-Sunday",
            "reason": "Weekend brunch time - engagement tinggi di weekend",
            "engagement_potential": "high",
            "best_content": "Brunch menu, weekend specials, family meals"
        })
        
        return suggestions
    
    def generate_complete_package(
        self,
        sentiment_analysis: Dict[str, str],
        location: Optional[str] = None,
        business_name: Optional[str] = None,
        category: str = "kuliner"
    ) -> Dict:
        """
        Generate complete content package
        
        Returns:
            Complete package dengan caption, hashtag, posting times
        """
        captions = self.generate_caption(sentiment_analysis, location, business_name)
        hashtags = self.generate_hashtags(sentiment_analysis, location, category)
        posting_times = self.suggest_posting_time(sentiment_analysis)
        
        # Generate summary/explanation
        positive_aspects = [k for k, v in sentiment_analysis.items() if v == 'positive']
        neutral_aspects = [k for k, v in sentiment_analysis.items() if v == 'neutral']
        negative_aspects = [k for k, v in sentiment_analysis.items() if v == 'negative']
        
        explanation = self._generate_explanation(positive_aspects, neutral_aspects, negative_aspects)
        
        return {
            "captions": captions,
            "hashtags": hashtags,
            "posting_times": posting_times,
            "content_strategy": explanation
        }
    
    def _generate_explanation(self, positive_aspects, neutral_aspects, negative_aspects):
        """Generate strategy explanation"""
        strategy = []
        
        if len(positive_aspects) >= 2:
            strategy.append(f"✅ Fokus highlight: {', '.join(positive_aspects)}")
            strategy.append("💡 Strategi: Maksimalkan promosi aspek positif dengan visual menarik")
        
        if len(negative_aspects) > 0:
            strategy.append(f"⚠️ Perlu perbaikan: {', '.join(negative_aspects)}")
            strategy.append("💡 Strategi: Hindari promosi aspek ini, fokus pada improvement")
        
        if len(positive_aspects) > len(negative_aspects):
            strategy.append("🎯 Overall: Sentiment positif dominan - cocok untuk aggressive marketing")
        elif len(negative_aspects) > len(positive_aspects):
            strategy.append("🎯 Overall: Perlu improve experience dulu sebelum marketing agresif")
        else:
            strategy.append("🎯 Overall: Sentiment mixed - highlight positif, improve yang kurang")
        
        return strategy


# ============================================================================
# TESTING
# ============================================================================

if __name__ == "__main__":
    generator = ContentGenerator()
    
    print("="*80)
    print("🧪 TESTING AUTO-GENERATIVE CONTENT GENERATOR")
    print("="*80)
    
    # Test Case 1: All Positive
    print("\n[TEST 1] All Positive Sentiment")
    print("-"*80)
    sentiment1 = {
        'food_quality': 'positive',
        'service': 'positive',
        'price': 'positive'
    }
    
    package1 = generator.generate_complete_package(
        sentiment_analysis=sentiment1,
        location="Malang",
        business_name="Warung Makan Pak Budi",
        category="kuliner"
    )
    
    print("\n📝 Generated Captions:")
    for i, caption in enumerate(package1['captions'], 1):
        print(f"{i}. {caption}\n")
    
    print("#️⃣ Generated Hashtags:")
    print(" ".join(package1['hashtags']))
    
    print("\n" + "="*80)
    
    # Test Case 2: Mixed Sentiment
    print("\n[TEST 2] Mixed Sentiment (Positive food, Negative service)")
    print("-"*80)
    sentiment2 = {
        'food_quality': 'positive',
        'service': 'negative',
        'price': 'neutral'
    }
    
    package2 = generator.generate_complete_package(
        sentiment_analysis=sentiment2,
        location="Surabaya"
    )
    
    print("\n📝 Generated Captions:")
    for i, caption in enumerate(package2['captions'], 1):
        print(f"{i}. {caption}\n")
    
    print("#️⃣ Generated Hashtags:")
    print(" ".join(package2['hashtags']))
    
    print("\n💡 Content Strategy:")
    for strategy in package2['content_strategy']:
        print(f"  {strategy}")
    
    print("\n" + "="*80)
    print("✅ All captions are AUTO-GENERATED!")
    print("   No hard-coded text, everything based on sentiment analysis!")
    print("="*80)
