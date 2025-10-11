#!/usr/bin/env python3
"""
Quick test to validate Matrix bot fixes
"""

import sys
import os

# Add core to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'core'))

def test_neosis_unified():
    """Test NeosisRibitUnified class"""
    print("🧪 Testing NeosisRibitUnified...")
    
    try:
        from neosis_ribit_unified import NeosisRibitUnified
        
        # Create instance
        system = NeosisRibitUnified()
        print("✅ NeosisRibitUnified created successfully")
        
        # Test get_capabilities method
        if hasattr(system, 'get_capabilities'):
            print("✅ get_capabilities method exists")
            caps = system.get_capabilities()
            print(f"   Available capabilities: {caps}")
        else:
            print("❌ get_capabilities method missing")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ NeosisRibitUnified test failed: {e}")
        return False

def test_matrix_bot():
    """Test Matrix bot import"""
    print("\n🧪 Testing Matrix bot...")
    
    try:
        from matrix.neosis_matrix_bot import NeosisMatrixBot
        
        # Create instance
        bot = NeosisMatrixBot()
        print("✅ NeosisMatrixBot created successfully")
        
        # Test mock neosis creation
        mock_system = bot._create_mock_neosis()
        print("✅ Mock Neosis system created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Matrix bot test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🔧 Quick Fix Validation Test\n")
    
    test1 = test_neosis_unified()
    test2 = test_matrix_bot()
    
    print(f"\n📊 Test Results:")
    print(f"   NeosisRibitUnified: {'✅ PASS' if test1 else '❌ FAIL'}")
    print(f"   Matrix Bot: {'✅ PASS' if test2 else '❌ FAIL'}")
    
    if test1 and test2:
        print("\n🎉 All tests passed! Matrix bot should work now.")
        return True
    else:
        print("\n❌ Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
