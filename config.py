"""
Configuration management for AETI system.
Centralized configuration with environment variable support and validation.
"""
import os
import json
import logging
from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@dataclass
class Config:
    """Centralized configuration for AETI system."""
    
    # System Configuration
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = field(default_factory=lambda: os.getenv('ENVIRONMENT', 'development'))
    LOG_LEVEL: str = field(default_factory=lambda: os.getenv('LOG_LEVEL', 'INFO'))
    RUN_MODE: str = field(default_factory=lambda: os.getenv('RUN_MODE', 'continuous'))
    
    # Firebase Configuration (CRITICAL)
    FIREBASE_CREDENTIALS_PATH: str = field(
        default_factory=lambda: os.getenv('FIREBASE_CREDENTIALS_PATH', 'firebase_credentials.json')
    )
    FIREBASE_PROJECT_ID: str = field(
        default_factory=lambda: os.getenv('FIREBASE_PROJECT_ID', '')
    )
    
    # Trading Configuration
    ENABLE_LIVE_TRADING: bool = field(
        default_factory=lambda: os.getenv('ENABLE_LIVE_TRADING', 'false').lower() == 'true'
    )
    DEFAULT_EXCHANGE: str = field(default_factory=lambda: os.getenv('DEFAULT_EXCHANGE', 'binance'))
    DEFAULT_SYMBOLS: list = field(default_factory=lambda: os.getenv('DEFAULT_SYMBOLS', 'BTC/USDT,