"""
Database Models
SQLAlchemy models untuk PostgreSQL
"""

from sqlalchemy import Column, String, Integer, Float, DateTime, Text, JSON, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
import enum

from backend.database.connection import Base

# Enums
class PlatformEnum(str, enum.Enum):
    instagram = "instagram"
    facebook = "facebook"

class MediaTypeEnum(str, enum.Enum):
    image = "image"
    carousel = "carousel"
    video = "video"
    reel = "reel"

class SentimentEnum(str, enum.Enum):
    positive = "positive"
    neutral = "neutral"
    negative = "negative"

# ============================================================================
# USERS TABLE (UMKM)
# ============================================================================

class User(Base):
    """
    Table untuk menyimpan data UMKM
    """
    __tablename__ = "users"
    
    user_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    business_name = Column(String(255), nullable=False)
    instagram_handle = Column(String(100))
    facebook_page_id = Column(String(100))
    category = Column(String(100))  # F&B, Fashion, etc
    followers_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    posts = relationship("Post", back_populates="user", cascade="all, delete-orphan")
    recommendations = relationship("Recommendation", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User {self.business_name}>"

# ============================================================================
# POSTS TABLE
# ============================================================================

class Post(Base):
    """
    Table untuk menyimpan data posting media sosial
    """
    __tablename__ = "posts"
    
    post_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    platform = Column(Enum(PlatformEnum), nullable=False)
    media_type = Column(Enum(MediaTypeEnum))
    
    # Content
    caption = Column(Text)
    posted_at = Column(DateTime, nullable=False)
    
    # Engagement metrics
    likes_count = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    shares_count = Column(Integer, default=0)
    reach = Column(Integer, default=0)
    impressions = Column(Integer, default=0)
    engagement_rate = Column(Float, default=0.0)
    
    # Sentiment analysis results (stored as JSON)
    sentiment_results = Column(JSON)  # {"food_quality": "positive", ...}
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Post {self.post_id} on {self.platform}>"

# ============================================================================
# COMMENTS TABLE
# ============================================================================

class Comment(Base):
    """
    Table untuk menyimpan komentar
    """
    __tablename__ = "comments"
    
    comment_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.post_id"), nullable=False)
    
    # Comment content
    text = Column(Text, nullable=False)
    commenter_username = Column(String(100))
    
    # Sentiment analysis results
    overall_sentiment = Column(Enum(SentimentEnum))
    food_quality_sentiment = Column(Enum(SentimentEnum))
    service_sentiment = Column(Enum(SentimentEnum))
    price_sentiment = Column(Enum(SentimentEnum))
    confidence_score = Column(Float)
    
    # Timestamps
    commented_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    post = relationship("Post", back_populates="comments")
    
    def __repr__(self):
        return f"<Comment {self.comment_id}>"

# ============================================================================
# RECOMMENDATIONS TABLE
# ============================================================================

class Recommendation(Base):
    """
    Table untuk menyimpan rekomendasi konten
    """
    __tablename__ = "recommendations"
    
    recommendation_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    
    # Recommendation content
    content_type = Column(String(100))  # caption, hashtag, posting_time
    recommended_theme = Column(String(255))
    recommended_captions = Column(JSON)  # Array of caption suggestions
    recommended_hashtags = Column(JSON)  # Array of hashtags
    optimal_posting_time = Column(String(50))
    
    # Predicted metrics
    predicted_engagement = Column(Float)
    
    # Based on sentiment
    based_on_sentiment = Column(JSON)  # Sentiment data yang digunakan
    
    # Status
    status = Column(String(50), default="pending")  # pending, implemented, rejected
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    implemented_at = Column(DateTime)
    
    # Relationships
    user = relationship("User", back_populates="recommendations")
    
    def __repr__(self):
        return f"<Recommendation {self.recommendation_id}>"

# ============================================================================
# ANALYTICS TABLE (Optional - untuk tracking)
# ============================================================================

class Analytics(Base):
    """
    Table untuk menyimpan analytics data
    """
    __tablename__ = "analytics"
    
    analytics_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    
    # Metrics
    date = Column(DateTime, nullable=False)
    total_posts = Column(Integer, default=0)
    total_engagement = Column(Integer, default=0)
    avg_engagement_rate = Column(Float, default=0.0)
    follower_growth = Column(Integer, default=0)
    
    # Sentiment distribution
    positive_comments_pct = Column(Float, default=0.0)
    neutral_comments_pct = Column(Float, default=0.0)
    negative_comments_pct = Column(Float, default=0.0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Analytics {self.date}>"
