#!/usr/bin/env python3
"""
Backend API Testing Script for Frontier Investments
Tests all API endpoints with proper error handling and detailed reporting
"""

import requests
import json
import sys
from datetime import datetime

# Base URL from frontend environment
BASE_URL = "https://wealth-tools-5.preview.emergentagent.com/api"

class APITester:
    def __init__(self):
        self.results = []
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def log_result(self, endpoint, method, status, message, response_data=None, error=None):
        """Log test result"""
        result = {
            'endpoint': endpoint,
            'method': method,
            'status': status,
            'message': message,
            'timestamp': datetime.now().isoformat(),
            'response_data': response_data,
            'error': error
        }
        self.results.append(result)
        
        status_symbol = "✅" if status == "PASS" else "❌"
        print(f"{status_symbol} {method} {endpoint}: {message}")
        if error:
            print(f"   Error: {error}")
        if response_data:
            print(f"   Response: {json.dumps(response_data, indent=2)}")
        print()
    
    def test_root_endpoint(self):
        """Test GET /api/ endpoint"""
        try:
            response = self.session.get(f"{BASE_URL}/")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("message") == "Hello World":
                    self.log_result("/", "GET", "PASS", "Root endpoint working correctly", data)
                    return True
                else:
                    self.log_result("/", "GET", "FAIL", f"Unexpected response content: {data}", data)
                    return False
            else:
                self.log_result("/", "GET", "FAIL", f"HTTP {response.status_code}: {response.text}", 
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/", "GET", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_contact_form(self):
        """Test POST /api/contact endpoint"""
        test_data = {
            "name": "Test User",
            "email": "test@example.com",
            "phone": "+91 9876543210",
            "service": "wealth-builder",
            "message": "I want to learn more about your services"
        }
        
        try:
            response = self.session.post(f"{BASE_URL}/contact", json=test_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    self.log_result("/contact", "POST", "PASS", "Contact form submission successful", data)
                    return True
                else:
                    self.log_result("/contact", "POST", "FAIL", f"Unexpected response: {data}", data)
                    return False
            else:
                self.log_result("/contact", "POST", "FAIL", f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/contact", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_newsletter_subscription(self):
        """Test POST /api/newsletter endpoint"""
        test_data = {
            "email": "subscriber@example.com"
        }
        
        try:
            response = self.session.post(f"{BASE_URL}/newsletter", json=test_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") in ["success", "info"]:  # info for already subscribed
                    self.log_result("/newsletter", "POST", "PASS", "Newsletter subscription successful", data)
                    return True
                else:
                    self.log_result("/newsletter", "POST", "FAIL", f"Unexpected response: {data}", data)
                    return False
            else:
                self.log_result("/newsletter", "POST", "FAIL", f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/newsletter", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_contact_submissions(self):
        """Test GET /api/contact-submissions endpoint"""
        try:
            response = self.session.get(f"{BASE_URL}/contact-submissions")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_result("/contact-submissions", "GET", "PASS", 
                                  f"Contact submissions retrieved successfully ({len(data)} items)", 
                                  {"count": len(data), "sample": data[:2] if data else []})
                    return True
                else:
                    self.log_result("/contact-submissions", "GET", "FAIL", 
                                  f"Expected list, got: {type(data)}", data)
                    return False
            else:
                self.log_result("/contact-submissions", "GET", "FAIL", 
                              f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/contact-submissions", "GET", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_sip_calculator(self):
        """Test POST /api/calculators/sip endpoint"""
        test_cases = [
            {
                "name": "Valid SIP calculation",
                "data": {
                    "monthly_investment": 10000,
                    "annual_return_rate": 12,
                    "years": 10
                },
                "expected_keys": ["future_value", "total_invested", "wealth_gained"]
            },
            {
                "name": "Edge case - Zero return rate",
                "data": {
                    "monthly_investment": 5000,
                    "annual_return_rate": 0,
                    "years": 5
                },
                "expected_keys": ["future_value", "total_invested", "wealth_gained"]
            },
            {
                "name": "Large investment amount",
                "data": {
                    "monthly_investment": 100000,
                    "annual_return_rate": 15,
                    "years": 20
                },
                "expected_keys": ["future_value", "total_invested", "wealth_gained"]
            }
        ]
        
        success_count = 0
        for test_case in test_cases:
            try:
                start_time = datetime.now()
                response = self.session.post(f"{BASE_URL}/calculators/sip", json=test_case["data"])
                response_time = (datetime.now() - start_time).total_seconds()
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("status") == "success" and "data" in data:
                        calc_data = data["data"]
                        # Verify all expected keys are present
                        if all(key in calc_data for key in test_case["expected_keys"]):
                            # Verify calculation logic for first test case
                            if test_case["name"] == "Valid SIP calculation":
                                expected_total = 10000 * 10 * 12  # 1,200,000
                                if abs(calc_data["total_invested"] - expected_total) < 1:
                                    self.log_result("/calculators/sip", "POST", "PASS", 
                                                  f"{test_case['name']} - Response time: {response_time:.3f}s", 
                                                  calc_data)
                                    success_count += 1
                                else:
                                    self.log_result("/calculators/sip", "POST", "FAIL", 
                                                  f"{test_case['name']} - Calculation error", calc_data)
                            else:
                                self.log_result("/calculators/sip", "POST", "PASS", 
                                              f"{test_case['name']} - Response time: {response_time:.3f}s", 
                                              calc_data)
                                success_count += 1
                        else:
                            self.log_result("/calculators/sip", "POST", "FAIL", 
                                          f"{test_case['name']} - Missing required fields", calc_data)
                    else:
                        self.log_result("/calculators/sip", "POST", "FAIL", 
                                      f"{test_case['name']} - Invalid response format", data)
                else:
                    self.log_result("/calculators/sip", "POST", "FAIL", 
                                  f"{test_case['name']} - HTTP {response.status_code}: {response.text}",
                                  error=f"Status code: {response.status_code}")
                    
            except Exception as e:
                self.log_result("/calculators/sip", "POST", "FAIL", 
                              f"{test_case['name']} - Request failed", error=str(e))
        
        return success_count == len(test_cases)
    
    def test_retirement_calculator(self):
        """Test POST /api/calculators/retirement endpoint"""
        test_data = {
            "current_age": 30,
            "retirement_age": 60,
            "monthly_expenses": 50000,
            "inflation_rate": 6,
            "post_retirement_return": 8,
            "life_expectancy": 85
        }
        
        try:
            start_time = datetime.now()
            response = self.session.post(f"{BASE_URL}/calculators/retirement", json=test_data)
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and "data" in data:
                    calc_data = data["data"]
                    required_keys = ["required_corpus", "future_monthly_expenses", "years_to_retirement"]
                    if all(key in calc_data for key in required_keys):
                        self.log_result("/calculators/retirement", "POST", "PASS", 
                                      f"Retirement calculation successful - Response time: {response_time:.3f}s", 
                                      calc_data)
                        return True
                    else:
                        self.log_result("/calculators/retirement", "POST", "FAIL", 
                                      "Missing required fields in response", calc_data)
                        return False
                else:
                    self.log_result("/calculators/retirement", "POST", "FAIL", 
                                  "Invalid response format", data)
                    return False
            else:
                self.log_result("/calculators/retirement", "POST", "FAIL", 
                              f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/calculators/retirement", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_goal_calculator(self):
        """Test POST /api/calculators/goal endpoint"""
        test_data = {
            "target_amount": 10000000,
            "years": 10,
            "annual_return_rate": 12
        }
        
        try:
            start_time = datetime.now()
            response = self.session.post(f"{BASE_URL}/calculators/goal", json=test_data)
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and "data" in data:
                    calc_data = data["data"]
                    required_keys = ["monthly_sip_required", "total_investment", "wealth_gained"]
                    if all(key in calc_data for key in required_keys):
                        self.log_result("/calculators/goal", "POST", "PASS", 
                                      f"Goal calculation successful - Response time: {response_time:.3f}s", 
                                      calc_data)
                        return True
                    else:
                        self.log_result("/calculators/goal", "POST", "FAIL", 
                                      "Missing required fields in response", calc_data)
                        return False
                else:
                    self.log_result("/calculators/goal", "POST", "FAIL", 
                                  "Invalid response format", data)
                    return False
            else:
                self.log_result("/calculators/goal", "POST", "FAIL", 
                              f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/calculators/goal", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_emergency_fund_calculator(self):
        """Test POST /api/calculators/emergency-fund endpoint"""
        test_data = {
            "monthly_expenses": 50000,
            "months_coverage": 6
        }
        
        try:
            start_time = datetime.now()
            response = self.session.post(f"{BASE_URL}/calculators/emergency-fund", json=test_data)
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and "data" in data:
                    calc_data = data["data"]
                    required_keys = ["emergency_fund_required", "breakdown"]
                    if all(key in calc_data for key in required_keys):
                        # Verify calculation: 50000 * 6 = 300000
                        expected_total = 50000 * 6
                        if abs(calc_data["emergency_fund_required"] - expected_total) < 1:
                            self.log_result("/calculators/emergency-fund", "POST", "PASS", 
                                          f"Emergency fund calculation successful - Response time: {response_time:.3f}s", 
                                          calc_data)
                            return True
                        else:
                            self.log_result("/calculators/emergency-fund", "POST", "FAIL", 
                                          "Calculation error in emergency fund", calc_data)
                            return False
                    else:
                        self.log_result("/calculators/emergency-fund", "POST", "FAIL", 
                                      "Missing required fields in response", calc_data)
                        return False
                else:
                    self.log_result("/calculators/emergency-fund", "POST", "FAIL", 
                                  "Invalid response format", data)
                    return False
            else:
                self.log_result("/calculators/emergency-fund", "POST", "FAIL", 
                              f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/calculators/emergency-fund", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_sip_vs_emi_calculator(self):
        """Test POST /api/calculators/sip-vs-emi endpoint"""
        test_data = {
            "amount": 1000000,
            "years": 5,
            "interest_rate": 10,
            "sip_return_rate": 12
        }
        
        try:
            start_time = datetime.now()
            response = self.session.post(f"{BASE_URL}/calculators/sip-vs-emi", json=test_data)
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and "data" in data:
                    calc_data = data["data"]
                    required_keys = ["emi", "sip", "comparison"]
                    if all(key in calc_data for key in required_keys):
                        # Verify structure of nested objects
                        emi_keys = ["monthly_emi", "total_paid", "total_interest"]
                        sip_keys = ["monthly_investment", "future_value", "wealth_gained"]
                        if (all(key in calc_data["emi"] for key in emi_keys) and 
                            all(key in calc_data["sip"] for key in sip_keys)):
                            self.log_result("/calculators/sip-vs-emi", "POST", "PASS", 
                                          f"SIP vs EMI calculation successful - Response time: {response_time:.3f}s", 
                                          calc_data)
                            return True
                        else:
                            self.log_result("/calculators/sip-vs-emi", "POST", "FAIL", 
                                          "Missing required nested fields", calc_data)
                            return False
                    else:
                        self.log_result("/calculators/sip-vs-emi", "POST", "FAIL", 
                                      "Missing required fields in response", calc_data)
                        return False
                else:
                    self.log_result("/calculators/sip-vs-emi", "POST", "FAIL", 
                                  "Invalid response format", data)
                    return False
            else:
                self.log_result("/calculators/sip-vs-emi", "POST", "FAIL", 
                              f"HTTP {response.status_code}: {response.text}",
                              error=f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_result("/calculators/sip-vs-emi", "POST", "FAIL", "Request failed", error=str(e))
            return False
    
    def test_invalid_inputs(self):
        """Test calculator endpoints with invalid inputs"""
        invalid_tests = [
            {
                "endpoint": "/calculators/sip",
                "data": {"monthly_investment": -1000, "annual_return_rate": 12, "years": 10},
                "name": "Negative investment"
            },
            {
                "endpoint": "/calculators/retirement", 
                "data": {"current_age": 65, "retirement_age": 60, "monthly_expenses": 50000},
                "name": "Current age > retirement age"
            },
            {
                "endpoint": "/calculators/goal",
                "data": {"target_amount": 0, "years": 10, "annual_return_rate": 12},
                "name": "Zero target amount"
            }
        ]
        
        success_count = 0
        for test in invalid_tests:
            try:
                response = self.session.post(f"{BASE_URL}{test['endpoint']}", json=test["data"])
                
                # Should return 400 or 422 for invalid input
                if response.status_code in [400, 422]:
                    self.log_result(test["endpoint"], "POST", "PASS", 
                                  f"Invalid input handling - {test['name']}: Correctly rejected with {response.status_code}")
                    success_count += 1
                else:
                    self.log_result(test["endpoint"], "POST", "FAIL", 
                                  f"Invalid input handling - {test['name']}: Should reject but got {response.status_code}")
                    
            except Exception as e:
                self.log_result(test["endpoint"], "POST", "FAIL", 
                              f"Invalid input test failed - {test['name']}", error=str(e))
        
        return success_count >= 2  # At least 2 out of 3 should pass
    
    def run_all_tests(self):
        """Run all API tests"""
        print(f"🚀 Starting Comprehensive API Tests for: {BASE_URL}")
        print("=" * 80)
        
        tests = [
            ("Root Endpoint", self.test_root_endpoint),
            ("Contact Form", self.test_contact_form),
            ("Newsletter Subscription", self.test_newsletter_subscription),
            ("Contact Submissions", self.test_contact_submissions),
            ("SIP Calculator", self.test_sip_calculator),
            ("Retirement Calculator", self.test_retirement_calculator),
            ("Goal Calculator", self.test_goal_calculator),
            ("Emergency Fund Calculator", self.test_emergency_fund_calculator),
            ("SIP vs EMI Calculator", self.test_sip_vs_emi_calculator),
            ("Invalid Input Handling", self.test_invalid_inputs)
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"Testing {test_name}...")
            if test_func():
                passed += 1
        
        print("=" * 80)
        print(f"📊 Test Results: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All tests passed!")
            return True
        else:
            print("⚠️  Some tests failed. Check the details above.")
            return False
    
    def get_summary(self):
        """Get test summary"""
        total = len(self.results)
        passed = sum(1 for r in self.results if r['status'] == 'PASS')
        failed = total - passed
        
        return {
            'total_tests': total,
            'passed': passed,
            'failed': failed,
            'success_rate': f"{(passed/total*100):.1f}%" if total > 0 else "0%",
            'results': self.results
        }

def main():
    """Main test execution"""
    tester = APITester()
    
    print("Frontier Investments API Test Suite")
    print("=" * 50)
    
    success = tester.run_all_tests()
    summary = tester.get_summary()
    
    print("\n📋 DETAILED SUMMARY:")
    print(f"Total Tests: {summary['total_tests']}")
    print(f"Passed: {summary['passed']}")
    print(f"Failed: {summary['failed']}")
    print(f"Success Rate: {summary['success_rate']}")
    
    # Print failed tests details
    failed_tests = [r for r in summary['results'] if r['status'] == 'FAIL']
    if failed_tests:
        print("\n❌ FAILED TESTS:")
        for test in failed_tests:
            print(f"  - {test['method']} {test['endpoint']}: {test['message']}")
            if test['error']:
                print(f"    Error: {test['error']}")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())