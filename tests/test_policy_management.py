import unittest
from datetime import datetime
from decimal import Decimal

class Policy:
    """Insurance policy management"""
    def __init__(self, policy_number, holder_name, holder_id, coverage_amount):
        self.policy_number = policy_number
        self.holder_name = holder_name
        self.holder_id = holder_id
        self.coverage_amount = Decimal(str(coverage_amount))
        self.status = "Active"
        self.created_date = datetime.now()
        self.beneficiaries = []
    
    def add_beneficiary(self, name, relationship, percentage):
        """Add policy beneficiary"""
        if sum(b['percentage'] for b in self.beneficiaries) + percentage > 100:
            raise ValueError("Total beneficiary percentage cannot exceed 100%")
        
        self.beneficiaries.append({
            'name': name,
            'relationship': relationship,
            'percentage': percentage
        })
    
    def cancel_policy(self):
        """Cancel the policy"""
        self.status = "Cancelled"
    
    def renew_policy(self):
        """Renew policy"""
        if self.status == "Active":
            self.created_date = datetime.now()
            return True
        return False

class PolicyManagementTests(unittest.TestCase):
    """Test suite for insurance policy management"""
    
    def test_create_valid_policy(self):
        """Test creating a valid insurance policy"""
        policy = Policy("POL001", "John Doe", "8501015800080", 500000)
        
        self.assertEqual(policy.policy_number, "POL001")
        self.assertEqual(policy.holder_name, "John Doe")
        self.assertEqual(policy.coverage_amount, Decimal('500000'))
        self.assertEqual(policy.status, "Active")
        print("✅ Create valid policy: PASSED")
    
    def test_policy_cancellation(self):
        """Test policy cancellation"""
        policy = Policy("POL002", "Jane Smith", "9002020800090", 300000)
        policy.cancel_policy()
        
        self.assertEqual(policy.status, "Cancelled")
        print("✅ Policy cancellation: PASSED")
    
    def test_beneficiary_management(self):
        """Test adding beneficiaries"""
        policy = Policy("POL003", "Mike Johnson", "7503031800070", 1000000)
        
        policy.add_beneficiary("Sarah Johnson", "Spouse", 60)
        policy.add_beneficiary("Tom Johnson", "Child", 40)
        
        self.assertEqual(len(policy.beneficiaries), 2)
        self.assertEqual(policy.beneficiaries[0]['percentage'], 60)
        print("✅ Beneficiary management: PASSED")
    
    def test_beneficiary_percentage_limit(self):
        """Test beneficiary percentage validation"""
        policy = Policy("POL004", "Alice Brown", "8804041800080", 750000)
        
        policy.add_beneficiary("Bob Brown", "Spouse", 70)
        
        # Should raise error - total would exceed 100%
        with self.assertRaises(ValueError):
            policy.add_beneficiary("Charlie Brown", "Child", 50)
        
        print("✅ Beneficiary percentage limit: PASSED")
    
    def test_policy_renewal(self):
        """Test policy renewal"""
        policy = Policy("POL005", "David Lee", "7205051800070", 600000)
        
        result = policy.renew_policy()
        
        self.assertTrue(result)
        self.assertEqual(policy.status, "Active")
        print("✅ Policy renewal: PASSED")

if __name__ == '__main__':
    unittest.main()