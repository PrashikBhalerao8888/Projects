#!/usr/bin/env python3
"""
Test Script for Ultra Simple Data Analytics Project
Tests all functionality to ensure everything works correctly
"""

import os
import json
import csv
from pathlib import Path

def test_file_existence():
    """Test that all expected files exist"""
    print("🔍 Testing file existence...")
    
    expected_files = [
        "data/sample_data/shipments.csv",
        "data/sample_data/vehicles.csv", 
        "data/sample_data/routes.csv",
        "data/processed/insights.json",
        "data/processed/report.html",
        "data/processed/data_summary.txt"
    ]
    
    all_exist = True
    for file_path in expected_files:
        if Path(file_path).exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path}")
            all_exist = False
    
    return all_exist

def test_csv_data():
    """Test that CSV files contain valid data"""
    print("\n📊 Testing CSV data...")
    
    csv_files = [
        "data/sample_data/shipments.csv",
        "data/sample_data/vehicles.csv",
        "data/sample_data/routes.csv"
    ]
    
    all_valid = True
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                if rows:
                    print(f"  ✅ {csv_file}: {len(rows)} rows")
                else:
                    print(f"  ❌ {csv_file}: No data")
                    all_valid = False
        except Exception as e:
            print(f"  ❌ {csv_file}: Error - {e}")
            all_valid = False
    
    return all_valid

def test_insights_json():
    """Test that insights JSON is valid and contains expected data"""
    print("\n📈 Testing insights JSON...")
    
    try:
        with open("data/processed/insights.json", 'r') as f:
            insights = json.load(f)
        
        expected_keys = [
            'total_shipments', 'delivered_shipments', 'delivery_rate',
            'avg_weight', 'avg_cost', 'total_distance',
            'total_vehicles', 'vehicles_needing_service',
            'avg_capacity', 'avg_fuel_efficiency',
            'total_routes', 'avg_estimated_time', 'avg_actual_time', 'time_accuracy'
        ]
        
        missing_keys = [key for key in expected_keys if key not in insights]
        if missing_keys:
            print(f"  ❌ Missing keys: {missing_keys}")
            return False
        
        print(f"  ✅ Insights JSON: All {len(insights)} expected keys present")
        print(f"     Sample data: {insights['total_shipments']} shipments, {insights['total_vehicles']} vehicles")
        return True
        
    except Exception as e:
        print(f"  ❌ Error reading insights: {e}")
        return False

def test_html_report():
    """Test that HTML report exists and is readable"""
    print("\n🌐 Testing HTML report...")
    
    try:
        with open("data/processed/report.html", 'r', encoding='utf-8') as f:
            content = f.read()
        
        if len(content) > 1000:  # Basic size check
            print(f"  ✅ HTML report: {len(content)} characters")
            return True
        else:
            print(f"  ❌ HTML report: Too small ({len(content)} characters)")
            return False
            
    except Exception as e:
        print(f"  ❌ Error reading HTML report: {e}")
        return False

def test_data_summary():
    """Test that data summary exists and is readable"""
    print("\n📝 Testing data summary...")
    
    try:
        with open("data/processed/data_summary.txt", 'r', encoding='utf-8') as f:
            content = f.read()
        
        if len(content) > 500:  # Basic size check
            print(f"  ✅ Data summary: {len(content)} characters")
            return True
        else:
            print(f"  ❌ Data summary: Too small ({len(content)} characters)")
            return False
            
    except Exception as e:
        print(f"  ❌ Error reading data summary: {e}")
        return False

def run_performance_test():
    """Run a simple performance test"""
    print("\n⚡ Running performance test...")
    
    import time
    start_time = time.time()
    
    # Simulate processing 1000 records
    test_data = [{'id': i, 'value': i * 2} for i in range(1000)]
    
    # Test CSV writing
    csv_start = time.time()
    with open("data/processed/test_performance.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'value'])
        writer.writeheader()
        writer.writerows(test_data)
    csv_time = time.time() - csv_start
    
    # Test JSON writing
    json_start = time.time()
    with open("data/processed/test_performance.json", 'w') as f:
        json.dump(test_data, f)
    json_time = time.time() - json_start
    
    total_time = time.time() - start_time
    
    print(f"  ✅ CSV write: {csv_time:.4f}s for 1000 records")
    print(f"  ✅ JSON write: {json_time:.4f}s for 1000 records")
    print(f"  ✅ Total time: {total_time:.4f}s")
    
    # Clean up test files
    Path("data/processed/test_performance.csv").unlink(missing_ok=True)
    Path("data/processed/test_performance.json").unlink(missing_ok=True)
    
    return total_time < 1.0  # Should complete in under 1 second

def main():
    """Run all tests"""
    print("🧪 Testing Ultra Simple Data Analytics Project")
    print("=" * 60)
    
    tests = [
        ("File Existence", test_file_existence),
        ("CSV Data", test_csv_data),
        ("Insights JSON", test_insights_json),
        ("HTML Report", test_html_report),
        ("Data Summary", test_data_summary),
        ("Performance", run_performance_test)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ❌ {test_name}: Exception - {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📋 TEST RESULTS SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Project is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
