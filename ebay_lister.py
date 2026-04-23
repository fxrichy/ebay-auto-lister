#!/usr/bin/env python3
"""
eBay Auto Product Lister
Requires environment variables:
  EBAY_APP_ID=your_app_id
  EBAY_CERT_ID=your_cert_id
  EBAY_DEV_ID=your_dev_id
"""

import os
import base64
import json
import urllib.request
import urllib.parse
import ssl
from datetime import datetime

class eBayConnector:
    """eBay API Connector for automatic product listing"""
    
    def __init__(self):
        self.client_id = os.getenv('EBAY_APP_ID', '')
        self.client_secret = os.getenv('EBAY_CERT_ID', '')
        self.dev_id = os.getenv('EBAY_DEV_ID', '')
        self.access_token = None
        
        self.ssl_context = ssl.create_default_context()
        self.ssl_context.check_hostname = False
        self.ssl_context.verify_mode = ssl.CERT_NONE
    
    def get_access_token(self):
        """Authenticate with eBay"""
        if not all([self.client_id, self.client_secret]):
            print("❌ Set EBAY_APP_ID and EBAY_CERT_ID environment variables")
            return False
            
        credentials = base64.b64encode(
            f"{self.client_id}:{self.client_secret}".encode()
        ).decode()
        
        headers = {
            "Authorization": f"Basic {credentials}",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        
        data = urllib.parse.urlencode({
            "grant_type": "client_credentials",
            "scope": "https://api.ebay.com/oauth/api_scope/sell.inventory"
        }).encode()
        
        try:
            req = urllib.request.Request(
                "https://api.sandbox.ebay.com/identity/v1/oauth2/token",
                data=data,
                headers=headers,
                method="POST"
            )
            
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                result = json.loads(response.read().decode())
                self.access_token = result.get("access_token")
                print("✅ eBay Connected Successfully!")
                return True
                
        except Exception as e:
            print(f"❌ Connection Error: {e}")
            return False
    
    def list_product(self, title, description, price, quantity=10):
        """Auto-list a product on eBay"""
        if not self.access_token:
            if not self.get_access_token():
                return False
        
        sku = f"AUTO_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        payload = {
            "availability": {
                "shipToLocationAvailability": {
                    "quantity": quantity
                }
            },
            "condition": "NEW",
            "product": {
                "title": title[:80],
                "description": description,
                "aspects": {
                    "Brand": ["Unbranded"],
                    "Type": ["Generic"]
                }
            },
            "price": {
                "currency": "USD",
                "value": str(price)
            },
            "sku": sku
        }
        
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json",
                "Content-Language": "en-US"
            }
            
            data = json.dumps(payload).encode()
            
            req = urllib.request.Request(
                f"https://api.sandbox.ebay.com/sell/inventory/v1/inventory_item/{sku}",
                data=data,
                headers=headers,
                method="PUT"
            )
            
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                print(f"✅ Product Listed: {title}")
                print(f"   SKU: {sku}")
                print(f"   Price: ${price}")
                return True
                
        except Exception as e:
            print(f"❌ Listing Error: {e}")
            return False

if __name__ == '__main__':
    ebay = eBayConnector()
    
    if ebay.get_access_token():
        print("\n🚀 eBay Auto-Lister Ready!")
        print("   Usage: ebay.list_product('Title', 'Desc', 99.99)")
    else:
        print("\n⚠️ Set environment variables first:")
        print("   export EBAY_APP_ID='your_app_id'")
        print("   export EBAY_CERT_ID='your_cert_id'")