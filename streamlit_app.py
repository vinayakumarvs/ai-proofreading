#!/usr/bin/env python3
"""
Streamlit UI for AI Proofreading MCP Server
Provides an interactive interface for proofreading text with highlighting of changes.
"""

import streamlit as st
import difflib
import re
from typing import List, Tuple
from rules import apply_all_rules, correct_a_an, correct_its_it_is, correct_there_their_theyre, correct_youre_your, correct_double_spaces, correct_apostrophes, correct_common_mistakes

# Page configuration
st.set_page_config(
    page_title="AI Proofreading Tool",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for highlighting
st.markdown("""
<style>
.highlight-add {
    background-color: #d4edda;
    color: #155724;
    padding: 2px 4px;
    border-radius: 3px;
    font-weight: bold;
}

.highlight-remove {
    background-color: #f8d7da;
    color: #721c24;
    padding: 2px 4px;
    border-radius: 3px;
    text-decoration: line-through;
}

.highlight-change {
    background-color: #fff3cd;
    color: #856404;
    padding: 2px 4px;
    border-radius: 3px;
    font-weight: bold;
}

.original-text {
    background-color: #f8f9fa;
    padding: 15px;
    border-radius: 5px;
    border-left: 4px solid #007bff;
}

.corrected-text {
    background-color: #e8f5e8;
    padding: 15px;
    border-radius: 5px;
    border-left: 4px solid #28a745;
}

.stats-box {
    background-color: #e3f2fd;
    padding: 10px;
    border-radius: 5px;
    border: 1px solid #2196f3;
}
</style>
""", unsafe_allow_html=True)

def highlight_differences(original: str, corrected: str) -> str:
    """
    Create HTML with highlighted differences between original and corrected text.
    """
    # Split into words for better granularity
    original_words = original.split()
    corrected_words = corrected.split()
    
    # Use difflib to find differences
    differ = difflib.unified_diff(original_words, corrected_words, lineterm="")
    diff = list(differ)
    
    # Create highlighted HTML
    result = []
    i = 0
    j = 0
    
    while i < len(original_words) and j < len(corrected_words):
        if original_words[i] == corrected_words[j]:
            result.append(original_words[i])
            i += 1
            j += 1
        else:
            # Find the next match
            found_match = False
            for k in range(j + 1, min(j + 5, len(corrected_words))):
                if original_words[i] == corrected_words[k]:
                    # Add missing words as additions
                    for l in range(j, k):
                        result.append(f'<span class="highlight-add">{corrected_words[l]}</span>')
                    j = k
                    found_match = True
                    break
            
            if not found_match:
                # Check if it's a modification
                if i < len(original_words) and j < len(corrected_words):
                    # Simple word-by-word comparison
                    if len(original_words[i]) > 0 and len(corrected_words[j]) > 0:
                        result.append(f'<span class="highlight-change">{corrected_words[j]}</span>')
                    else:
                        result.append(f'<span class="highlight-add">{corrected_words[j]}</span>')
                    i += 1
                    j += 1
                else:
                    break
    
    # Add remaining corrected words
    while j < len(corrected_words):
        result.append(f'<span class="highlight-add">{corrected_words[j]}</span>')
        j += 1
    
    return " ".join(result)

def get_detailed_changes(original: str, corrected: str) -> List[Tuple[str, str, str]]:
    """
    Get detailed information about changes made.
    Returns list of (rule_name, original_text, corrected_text) tuples.
    """
    changes = []
    
    # Test each rule individually
    rules = [
        ("Double Spaces", correct_double_spaces),
        ("Apostrophes", correct_apostrophes),
        ("Common Mistakes", correct_common_mistakes),
        ("A/An Articles", correct_a_an),
        ("Its/It's", correct_its_it_is),
        ("There/Their/They're", correct_there_their_theyre),
        ("You're/Your", correct_youre_your)
    ]
    
    current_text = original
    for rule_name, rule_func in rules:
        corrected_by_rule = rule_func(current_text)
        if corrected_by_rule != current_text:
            changes.append((rule_name, current_text, corrected_by_rule))
            current_text = corrected_by_rule
    
    return changes

def main():
    """
    Main Streamlit application.
    """
    # Header
    st.title("📝 AI Proofreading Tool")
    st.markdown("**Correct grammar, spelling, and style issues in your text**")
    
    # Sidebar for options
    with st.sidebar:
        st.header("⚙️ Options")
        
        # Rule selection
        st.subheader("Select Rules to Apply")
        apply_all = st.checkbox("Apply All Rules", value=True)
        
        if not apply_all:
            st.write("Select specific rules:")
            rule_a_an = st.checkbox("A/An Articles", value=True)
            rule_its = st.checkbox("Its/It's", value=True)
            rule_there = st.checkbox("There/Their/They're", value=True)
            rule_youre = st.checkbox("You're/Your", value=True)
            rule_spaces = st.checkbox("Double Spaces", value=True)
            rule_apostrophes = st.checkbox("Apostrophes", value=True)
            rule_common = st.checkbox("Common Mistakes", value=True)
        
        # Display options
        st.subheader("Display Options")
        show_highlighting = st.checkbox("Show Changes Highlighted", value=True)
        show_detailed_changes = st.checkbox("Show Detailed Changes", value=True)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📥 Input Text")
        input_text = st.text_area(
            "Enter your text here:",
            height=300,
            placeholder="Type or paste your text here for proofreading...",
            help="Enter any text that needs proofreading. The tool will correct grammar, spelling, and style issues."
        )
    
    with col2:
        st.subheader("📤 Corrected Text")
        
        if input_text.strip():
            # Apply proofreading rules
            if apply_all:
                corrected_text = apply_all_rules(input_text)
            else:
                corrected_text = input_text
                if rule_spaces:
                    corrected_text = correct_double_spaces(corrected_text)
                if rule_apostrophes:
                    corrected_text = correct_apostrophes(corrected_text)
                if rule_common:
                    corrected_text = correct_common_mistakes(corrected_text)
                if rule_a_an:
                    corrected_text = correct_a_an(corrected_text)
                if rule_its:
                    corrected_text = correct_its_it_is(corrected_text)
                if rule_there:
                    corrected_text = correct_there_their_theyre(corrected_text)
                if rule_youre:
                    corrected_text = correct_youre_your(corrected_text)
            
            # Display corrected text
            if show_highlighting and input_text != corrected_text:
                highlighted_html = highlight_differences(input_text, corrected_text)
                st.markdown(highlighted_html, unsafe_allow_html=True)
            else:
                st.text_area(
                    "Corrected text:",
                    value=corrected_text,
                    height=300,
                    disabled=True
                )
            
            # Statistics
            if input_text != corrected_text:
                st.markdown("### 📊 Statistics")
                col_stats1, col_stats2, col_stats3 = st.columns(3)
                
                with col_stats1:
                    st.metric("Original Length", len(input_text))
                
                with col_stats2:
                    st.metric("Corrected Length", len(corrected_text))
                
                with col_stats3:
                    changes_count = len([1 for orig, corr in zip(input_text.split(), corrected_text.split()) if orig != corr])
                    st.metric("Changes Made", changes_count)
        else:
            st.info("Enter some text in the left box to see corrections here.")
    
    # Detailed changes section
    if input_text.strip() and show_detailed_changes and input_text != corrected_text:
        st.markdown("---")
        st.subheader("🔍 Detailed Changes")
        
        changes = get_detailed_changes(input_text, corrected_text)
        
        if changes:
            for i, (rule_name, before, after) in enumerate(changes, 1):
                with st.expander(f"Rule {i}: {rule_name}"):
                    col_before, col_after = st.columns(2)
                    
                    with col_before:
                        st.markdown("**Before:**")
                        st.markdown(f'<div class="original-text">{before}</div>', unsafe_allow_html=True)
                    
                    with col_after:
                        st.markdown("**After:**")
                        st.markdown(f'<div class="corrected-text">{after}</div>', unsafe_allow_html=True)
        else:
            st.info("No changes were made to the text.")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**AI Proofreading Tool** - Powered by MCP Server | "
        "Corrects grammar, spelling, and style issues automatically"
    )

if __name__ == "__main__":
    main()
