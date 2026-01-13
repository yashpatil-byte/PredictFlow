"""
Real-time feature engineering and computation.
"""

import logging
from typing import Dict, Any
import time
from datetime import datetime

logger = logging.getLogger(__name__)


class RealTimeFeatureEngineer:
    """Real-time feature engineering."""
    
    def __init__(self):
        """Initialize feature engineer."""
        self.feature_cache = {}
        logger.info("Real-time feature engineer initialized")
    
    def compute_features(
        self,
        user_id: str,
        raw_features: Dict[str, Any],
        historical_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Compute real-time features.
        
        Args:
            user_id: User identifier
            raw_features: Raw input features
            historical_data: Historical user data (optional)
            
        Returns:
            Enriched feature dictionary
        """
        features = raw_features.copy()
        
        # Add timestamp features
        features["timestamp"] = time.time()
        features["hour_of_day"] = datetime.now().hour
        features["day_of_week"] = datetime.now().weekday()
        
        # Add derived features
        if "age" in features and "purchase_history" in features:
            features["purchase_rate"] = features["purchase_history"] / max(features["age"], 1)
        
        if "session_duration" in features:
            features["session_duration_minutes"] = features["session_duration"] / 60
            features["is_long_session"] = 1 if features["session_duration"] > 1800 else 0
        
        # Add historical features if available
        if historical_data:
            features["total_purchases"] = historical_data.get("total_purchases", 0)
            features["avg_purchase_value"] = historical_data.get("avg_purchase_value", 0.0)
            features["last_purchase_days_ago"] = historical_data.get("last_purchase_days_ago", 999)
        
        # Normalize features
        features = self._normalize_features(features)
        
        return features
    
    def _normalize_features(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize feature values."""
        normalized = features.copy()
        
        # Normalize session duration (0-1 scale)
        if "session_duration" in normalized:
            normalized["session_duration_normalized"] = min(
                normalized["session_duration"] / 3600, 1.0
            )
        
        # Normalize age (0-1 scale, assuming max age 100)
        if "age" in normalized:
            normalized["age_normalized"] = min(normalized["age"] / 100, 1.0)
        
        return normalized

