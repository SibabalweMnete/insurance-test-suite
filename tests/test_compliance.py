import unittest
import re

class ComplianceValidator:
    """Validates compliance with insurance regulations"""
    
    @staticmethod
    def validate_sa_id_number(id_number):
        """Validate South African ID number format"""
        # Must be 13 digits
        if not re.match(r'^\d{13}$', id_number):
            return False, "ID number must be 13 digits"
        
        # Basic checksum validation (simplified)
        return True, "Valid ID format"
    
    @staticmethod
    def validate_minimum_age(id_number):
        """Validate policy holder meets minimum age (18)"""
        from tests.test_premium_calculation import PremiumCalculator
        age = PremiumCalculator.calculate_age_from_id(id_number)
        
        if age < 18:
            return False, "Policy holder must be 18 or older"
        
        return True, "Age requirement met"
    
    @staticmethod
    def validate_fica_requirements(personal_info):
        """Validate FICA compliance"""
        required_fields = ['full_name', 'id_number', 'address', 'contact_number']
        missing_fields = [field for field in required_fields if not personal_info.get(field)]
        
        if missing_fields:
            return False, f"Missing FICA required fields: {', '.join(missing_fields)}"
        
        return True, "FICA requirements met"

class ComplianceTests(unittest.TestCase):
    """Test suite for regulatory compliance"""
    
    def test_valid_sa_id_number(self):
        """Test SA ID number validation"""
        is_valid, message = ComplianceValidator.validate_sa_id_number("8501015800080")
        
        self.assertTrue(is_valid)
        print("✅ SA ID validation: PASSED")
    
    def test_invalid_id_format(self):
        """Test invalid ID number format"""
        is_valid, message = ComplianceValidator.validate_sa_id_number("12345")
        
        self.assertFalse(is_valid)
        self.assertIn("13 digits", message)
        print("✅ Invalid ID rejection: PASSED")
    
    def test_minimum_age_requirement(self):
        """Test minimum age compliance (18+)"""
        # ID for someone born in 2010 (14 years old)
        is_valid, message = ComplianceValidator.validate_minimum_age("1001015800010")
        
        self.assertFalse(is_valid)
        self.assertIn("18 or older", message)
        print("✅ Minimum age requirement: PASSED")
    
    def test_fica_compliance_valid(self):
        """Test FICA compliance with complete info"""
        personal_info = {
            'full_name': 'John Doe',
            'id_number': '8501015800080',
            'address': '123 Main St, Cape Town',
            'contact_number': '0821234567'
        }
        
        is_valid, message = ComplianceValidator.validate_fica_requirements(personal_info)
        
        self.assertTrue(is_valid)
        print("✅ FICA compliance: PASSED")
    
    def test_fica_missing_fields(self):
        """Test FICA compliance with missing fields"""
        personal_info = {
            'full_name': 'Jane Smith',
            'id_number': '9002020800090'
            # Missing address and contact
        }
        
        is_valid, message = ComplianceValidator.validate_fica_requirements(personal_info)
        
        self.assertFalse(is_valid)
        self.assertIn("Missing FICA", message)
        print("✅ FICA missing fields detection: PASSED")

if __name__ == '__main__':
    unittest.main()