import unittest
from decimal import Decimal, ROUND_HALF_UP

class PremiumCalculator:
    """Insurance premium calculation engine"""
    
    BASE_RATE = Decimal('0.001')  # Base rate per R1000 coverage
    
    @staticmethod
    def calculate_age_from_id(id_number):
        """Calculate age from SA ID number"""
        year = int(id_number[0:2])
        current_year = 2024
        
        # Determine century
        if year > 24:
            year += 1900
        else:
            year += 2000
        
        return current_year - year
    
    @classmethod
    def calculate_monthly_premium(cls, coverage_amount, id_number, risk_factors=None):
        """Calculate monthly insurance premium"""
        coverage = Decimal(str(coverage_amount))
        age = cls.calculate_age_from_id(id_number)
        
        # Base premium
        premium = coverage * cls.BASE_RATE
        
        # Age adjustment
        if age < 30:
            premium *= Decimal('0.8')  # 20% discount
        elif age < 50:
            premium *= Decimal('1.0')  # Standard rate
        elif age < 65:
            premium *= Decimal('1.5')  # 50% increase
        else:
            premium *= Decimal('2.0')  # Double rate
        
        # Risk factors
        if risk_factors:
            if risk_factors.get('smoker'):
                premium *= Decimal('1.3')
            if risk_factors.get('high_risk_occupation'):
                premium *= Decimal('1.2')
        
        # Round to 2 decimal places
        return premium.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

class PremiumCalculationTests(unittest.TestCase):
    """Test suite for premium calculations"""
    
    def test_age_calculation_from_id(self):
        """Test age extraction from SA ID number"""
        # ID: 8501015800080 = born 1985
        age = PremiumCalculator.calculate_age_from_id("8501015800080")
        self.assertEqual(age, 39)
        print("✅ Age calculation from ID: PASSED")
    
    def test_young_person_premium_discount(self):
        """Test premium discount for under 30"""
        # ID for 25-year-old
        premium = PremiumCalculator.calculate_monthly_premium(
            500000, 
            "9901015800090"
        )
        
        # Expected: 500000 * 0.001 * 0.8 = 400
        self.assertEqual(premium, Decimal('400.00'))
        print("✅ Young person discount: PASSED")
    
    def test_standard_rate_premium(self):
        """Test standard rate for 30-49 age group"""
        # ID for 40-year-old
        premium = PremiumCalculator.calculate_monthly_premium(
            500000,
            "8401015800080"
        )
        
        # Expected: 500000 * 0.001 * 1.0 = 500
        self.assertEqual(premium, Decimal('500.00'))
        print("✅ Standard rate premium: PASSED")
    
    def test_higher_age_premium(self):
        """Test increased premium for 50-64 age group"""
        # ID for 55-year-old
        premium = PremiumCalculator.calculate_monthly_premium(
            500000,
            "6901015800060"
        )
        
        # Expected: 500000 * 0.001 * 1.5 = 750
        self.assertEqual(premium, Decimal('750.00'))
        print("✅ Higher age premium: PASSED")
    
    def test_risk_factor_adjustment(self):
        """Test premium adjustment for risk factors"""
        premium = PremiumCalculator.calculate_monthly_premium(
            500000,
            "8401015800080",
            risk_factors={'smoker': True}
        )
        
        # Expected: 500000 * 0.001 * 1.0 * 1.3 = 650
        self.assertEqual(premium, Decimal('650.00'))
        print("✅ Risk factor adjustment: PASSED")
    
    def test_premium_rounding(self):
        """Test financial rounding accuracy"""
        # Test case that requires rounding
        premium = PremiumCalculator.calculate_monthly_premium(
            333333,
            "8401015800080"
        )
        
        # Should round to 2 decimal places
        self.assertEqual(str(premium).count('.'), 1)
        self.assertTrue(len(str(premium).split('.')[1]) <= 2)
        print("✅ Premium rounding: PASSED")

if __name__ == '__main__':
    unittest.main()