#!/usr/bin/env python3
"""
Demo script for the AI Proofreading Tool.
Shows examples of how the proofreading rules work.
"""

from rules import apply_all_rules, correct_a_an, correct_its_it_is, correct_there_their_theyre, correct_youre_your

def demo_proofreading():
    """Demonstrate the proofreading capabilities."""
    
    print("=" * 60)
    print("📝 AI Proofreading Tool - Demo")
    print("=" * 60)
    
    # Example texts with various errors
    examples = [
        "Its a beautiful day and there going to the park.",
        "Youre going to have a great time with youre friends.",
        "Their going to see there favorite movie.",
        "Its been a long time since weve seen each other.",
        "There house is beautiful and there very happy.",
        "Youre going to love youre new job.",
        "Its important to remember that there always room for improvement.",
        "Their going to the store to buy there groceries.",
        "Youre going to need youre passport for the trip.",
        "Its a university and an hour away from here."
    ]
    
    print("\n🔍 Proofreading Examples:")
    print("-" * 40)
    
    for i, text in enumerate(examples, 1):
        corrected = apply_all_rules(text)
        print(f"\n{i}. Original:  {text}")
        print(f"   Corrected: {corrected}")
        
        if text != corrected:
            print("   ✅ Changes made")
        else:
            print("   ℹ️  No changes needed")
    
    print("\n" + "=" * 60)
    print("🎯 Individual Rule Tests:")
    print("=" * 60)
    
    # Test individual rules
    test_text = "Its a beautiful day and there going to the park. Youre going to have a great time!"
    
    print(f"\nOriginal text: {test_text}")
    print("\nApplying individual rules:")
    
    print(f"1. A/An articles:     {correct_a_an(test_text)}")
    print(f"2. Its/It's:          {correct_its_it_is(test_text)}")
    print(f"3. There/Their/They're: {correct_there_their_theyre(test_text)}")
    print(f"4. You're/Your:       {correct_youre_your(test_text)}")
    print(f"5. All rules:         {apply_all_rules(test_text)}")
    
    print("\n" + "=" * 60)
    print("🚀 Ready to use!")
    print("=" * 60)
    print("To start the web interface: python run_app.py web")
    print("To start the MCP server:   python run_app.py server")
    print("To run this demo:          python demo.py")

if __name__ == "__main__":
    demo_proofreading()
