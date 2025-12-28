import unittest
from decimal import Decimal
from datetime import datetime

class Claim:
    """Insurance claim processing"""
    def __init__(self, claim_id, policy, claim_amount, claim_type):
        self.claim_id = claim_id
        self.policy = policy
        self.claim_amount = Decimal(str(claim_amount))
        self.claim_type = claim_type
        self.status = "Pending"
        self.submitted_date = datetime.now()
    
    def validate_claim(self):
        """Validate claim against policy"""
        errors = []
        
        # Check policy is active
        if self.policy.status != "Active":
            errors.append("Policy is not active")
        
        # Check claim doesn't exceed coverage
        if self.claim_amount > self.policy.coverage_amount:
            errors.append("Claim amount exceeds coverage limit")
        
        # Check claim amount is positive
        if self.claim_amount <= 0:
            errors.append("Claim amount must be positive")
        
        return len(errors) == 0, errors
    
    def process_claim(self):
        """Process the claim"""
        is_valid, errors = self.validate_claim()
        
        if is_valid:
            self.status = "Approved"
            return True
        else:
            self.status = "Rejected"
            return False

class ClaimsProcessingTests(unittest.TestCase):
    """Test suite for claims processing"""
    
    def setUp(self):
        """Set up test fixtures"""
        from tests.test_policy_management import Policy
        self.active_policy = Policy("POL001", "John Doe", "8501015800080", 500000)
    
    def test_valid_claim_submission(self):
        """Test submitting a valid claim"""
        claim = Claim("CLM001", self.active_policy, 100000, "Medical")
        
        is_valid, errors = claim.validate_claim()
        
        self.assertTrue(is_valid)
        self.assertEqual(len(errors), 0)
        print("✅ Valid claim submission: PASSED")
    
    def test_claim_exceeds_coverage(self):
        """Test claim exceeding coverage limit"""
        claim = Claim("CLM002", self.active_policy, 600000, "Medical")
        
        is_valid, errors = claim.validate_claim()
        
        self.assertFalse(is_valid)
        self.assertIn("exceeds coverage", errors[0])
        print("✅ Claim exceeds coverage: PASSED")
    
    def test_claim_on_cancelled_policy(self):
        """Test claim on cancelled policy"""
        self.active_policy.cancel_policy()
        claim = Claim("CLM003", self.active_policy, 100000, "Medical")
        
        is_valid, errors = claim.validate_claim()
        
        self.assertFalse(is_valid)
        self.assertIn("not active", errors[0])
        print("✅ Claim on cancelled policy: PASSED")
    
    def test_claim_processing_approval(self):
        """Test claim approval process"""
        from tests.test_policy_management import Policy
        policy = Policy("POL002", "Jane Smith", "9002020800090", 300000)
        claim = Claim("CLM004", policy, 150000, "Accident")
        
        result = claim.process_claim()
        
        self.assertTrue(result)
        self.assertEqual(claim.status, "Approved")
        print("✅ Claim approval processing: PASSED")
    
    def test_negative_claim_amount(self):
        """Test negative claim amount validation"""
        claim = Claim("CLM005", self.active_policy, -10000, "Medical")
        
        is_valid, errors = claim.validate_claim()
        
        self.assertFalse(is_valid)
        self.assertIn("must be positive", errors[0])
        print("✅ Negative claim amount rejection: PASSED")

if __name__ == '__main__':
    unittest.main()