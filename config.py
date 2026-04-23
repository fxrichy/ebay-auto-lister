#!/usr/bin/env python3
"""
eBay API Configuration
Sandbox Environment
Set environment variables:
  EBAY_APP_ID=your_app_id
  EBAY_CERT_ID=your_cert_id  
  EBAY_DEV_ID=your_dev_id
"""

import os

EBAY_CONFIG = {
    'app_id': os.getenv('EBAY_APP_ID', ''),
    'dev_id': os.getenv('EBAY_DEV_ID', ''),
    'cert_id': os.getenv('EBAY_CERT_ID', ''),
    'sandbox': True,
    'auth_url': 'https://api.sandbox.ebay.com/identity/v1/oauth2/token',
    'api_url': 'https://api.sandbox.ebay.com/sell/inventory/v1'
}

MARKETPLACES = {
    'US': 'EBAY_US',
    'UK': 'EBAY_GB', 
    'AU': 'EBAY_AU',
    'DE': 'EBAY_DE'
}
