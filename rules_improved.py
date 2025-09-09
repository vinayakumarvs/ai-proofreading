import re

def correct_a_an(sentence: str) -> str:
    """
    Corrects the use of 'a' and 'an' in a sentence based on vowel/consonant sounds.
    """
    # Common exceptions where spelling ≠ sound
    vowel_sound_exceptions = {"hour", "honest", "honor", "heir"}
    consonant_sound_exceptions = {"university", "unicorn", "european", "one", "useful", "user"}

    pattern = re.compile(r'\b(a|an)\s+([a-zA-Z]+)', re.IGNORECASE)

    def replacer(match):
        article = match.group(1)
        word = match.group(2)
        word_lower = word.lower()

        # Default: vowel if starts with aeiou
        if word_lower[0] in "aeiou":
            correct_article = "an"
        else:
            correct_article = "a"

        # Handle vowel-sound exceptions (need "an" even if consonant start)
        if word_lower in vowel_sound_exceptions:
            correct_article = "an"

        # Handle consonant-sound exceptions (need "a" even if vowel start)
        if word_lower in consonant_sound_exceptions:
            correct_article = "a"

        # Preserve capitalization
        if article[0].isupper():
            correct_article = correct_article.capitalize()

        return f"{correct_article} {word}"

    return pattern.sub(replacer, sentence)


def correct_its_it_is(sentence: str) -> str:
    """
    Corrects the use of 'its' vs 'it's' in a sentence.
    """
    # Pattern to find its/it's
    pattern = re.compile(r'\b(it\'s|its)\b', re.IGNORECASE)
    
    def replacer(match):
        word = match.group(1)
        word_lower = word.lower()
        
        # Context analysis - look for patterns that indicate contraction vs possessive
        start_pos = match.start()
        end_pos = match.end()
        
        # Get context before and after
        before_context = sentence[max(0, start_pos-20):start_pos].lower()
        after_context = sentence[end_pos:min(len(sentence), end_pos+20)].lower()
        
        # If followed by a verb (is, has, was, will, etc.), it should be "it's"
        verb_patterns = r'\s+(is|has|was|will|would|should|could|might|must|can|may|going|been|done|made|taken|given|seen|heard|felt|known|said|told|asked|called|tried|started|stopped|finished|begun|ended)\s+'
        if re.search(verb_patterns, after_context):
            correct_word = "it's"
        # If followed by a noun/adjective (possessive), it should be "its"
        elif re.search(r'\s+[a-z]+(ing|ed|ly|tion|sion|ness|ment|s)\s+', after_context):
            correct_word = "its"
        # If preceded by "of" or similar, likely possessive
        elif re.search(r'\s+(of|for|with|from)\s+$', before_context):
            correct_word = "its"
        # If it's at the beginning of a sentence or after punctuation, likely "it's"
        elif re.search(r'^[^a-z]*$', before_context) or re.search(r'[.!?]\s*$', before_context):
            correct_word = "it's"
        # Default to original if unclear
        else:
            correct_word = word
        
        # Preserve capitalization
        if word[0].isupper():
            correct_word = correct_word.capitalize()
        
        return correct_word
    
    return pattern.sub(replacer, sentence)


def correct_there_their_theyre(sentence: str) -> str:
    """
    Corrects the use of 'there', 'their', and 'they're' in a sentence.
    """
    # Pattern to find there/their/they're
    pattern = re.compile(r'\b(there|their|they\'re)\b', re.IGNORECASE)
    
    def replacer(match):
        word = match.group(1)
        word_lower = word.lower()
        
        start_pos = match.start()
        end_pos = match.end()
        
        # Get context
        before_context = sentence[max(0, start_pos-30):start_pos].lower()
        after_context = sentence[end_pos:min(len(sentence), end_pos+30)].lower()
        
        # If followed by a verb (are, were, will, etc.), it should be "they're"
        if re.search(r'\s+(are|were|will|would|should|could|might|must|can|may|have|had|been|going|doing|making|taking|giving|seeing|hearing|feeling|knowing|saying|telling|asking|calling|trying|starting|stopping|finishing|beginning|ending)\s+', after_context):
            correct_word = "they're"
        # If followed by a noun (possessive), it should be "their"
        elif re.search(r'\s+[a-z]+(s|ing|ed|tion|sion|ness|ment)\s+', after_context):
            correct_word = "their"
        # If it's a location or existence indicator, it should be "there"
        elif re.search(r'\s+(is|was|are|were|will|would|should|could|might|must|can|may)\s+', after_context):
            correct_word = "there"
        # If it's at the beginning of a sentence, likely "there"
        elif re.search(r'^[^a-z]*$', before_context) or re.search(r'[.!?]\s*$', before_context):
            correct_word = "there"
        # Default to original if unclear
        else:
            correct_word = word
        
        # Preserve capitalization
        if word[0].isupper():
            correct_word = correct_word.capitalize()
        
        return correct_word
    
    return pattern.sub(replacer, sentence)


def correct_youre_your(sentence: str) -> str:
    """
    Corrects the use of 'you're' vs 'your' in a sentence.
    """
    pattern = re.compile(r'\b(you\'re|your)\b', re.IGNORECASE)
    
    def replacer(match):
        word = match.group(1)
        word_lower = word.lower()
        
        start_pos = match.start()
        end_pos = match.end()
        
        after_context = sentence[end_pos:min(len(sentence), end_pos+20)].lower()
        
        # If followed by a verb (are, were, will, etc.), it should be "you're"
        if re.search(r'\s+(are|were|will|would|should|could|might|must|can|may|have|had|been|going|doing|making|taking|giving|seeing|hearing|feeling|knowing|saying|telling|asking|calling|trying|starting|stopping|finishing|beginning|ending)\s+', after_context):
            correct_word = "you're"
        # If followed by a noun (possessive), it should be "your"
        elif re.search(r'\s+[a-z]+(s|ing|ed|tion|sion|ness|ment)\s+', after_context):
            correct_word = "your"
        # Default to original if unclear
        else:
            correct_word = word
        
        # Preserve capitalization
        if word[0].isupper():
            correct_word = correct_word.capitalize()
        
        return correct_word
    
    return pattern.sub(replacer, sentence)


def correct_double_spaces(sentence: str) -> str:
    """
    Removes double spaces and normalizes whitespace.
    """
    # Replace multiple spaces with single space
    sentence = re.sub(r' +', ' ', sentence)
    # Remove spaces before punctuation
    sentence = re.sub(r'\s+([.!?,:;])', r'\1', sentence)
    # Remove spaces at beginning and end
    sentence = sentence.strip()
    return sentence


def correct_apostrophes(sentence: str) -> str:
    """
    Corrects common apostrophe mistakes.
    """
    # Fix common contractions
    contractions = {
        r"\bwont\b": "won't",
        r"\bcant\b": "can't",
        r"\bdont\b": "don't",
        r"\bdoesnt\b": "doesn't",
        r"\bhavent\b": "haven't",
        r"\bhasnt\b": "hasn't",
        r"\bhadnt\b": "hadn't",
        r"\bwouldnt\b": "wouldn't",
        r"\bshouldnt\b": "shouldn't",
        r"\bcouldnt\b": "couldn't",
        r"\bisnt\b": "isn't",
        r"\barent\b": "aren't",
        r"\bwasnt\b": "wasn't",
        r"\bwerent\b": "weren't",
        r"\byoure\b": "you're",
        r"\btheyre\b": "they're",
        r"\bwere\b": "we're"
    }
    
    for pattern, replacement in contractions.items():
        sentence = re.sub(pattern, replacement, sentence, flags=re.IGNORECASE)
    
    return sentence


def correct_common_mistakes(sentence: str) -> str:
    """
    Corrects common spelling and grammar mistakes.
    """
    # Common word corrections
    corrections = {
        r"\bteh\b": "the",
        r"\badn\b": "and",
        r"\byuo\b": "you",
        r"\bthier\b": "their",
        r"\bdefinately\b": "definitely",
        r"\bseperate\b": "separate",
        r"\boccured\b": "occurred",
        r"\boccurence\b": "occurrence",
        r"\bneccessary\b": "necessary",
        r"\baccomodate\b": "accommodate",
        r"\bembarass\b": "embarrass",
        r"\boccassion\b": "occasion",
        r"\boccassional\b": "occasional",
        r"\boccassionally\b": "occasionally"
    }
    
    for pattern, replacement in corrections.items():
        sentence = re.sub(pattern, replacement, sentence, flags=re.IGNORECASE)
    
    return sentence


def apply_all_rules(sentence: str) -> str:
    """
    Apply all proofreading rules to a sentence.
    """
    corrected = sentence
    
    # Apply rules in order
    corrected = correct_double_spaces(corrected)
    corrected = correct_apostrophes(corrected)
    corrected = correct_common_mistakes(corrected)
    corrected = correct_a_an(corrected)
    corrected = correct_its_it_is(corrected)
    corrected = correct_there_their_theyre(corrected)
    corrected = correct_youre_your(corrected)
    
    return corrected
