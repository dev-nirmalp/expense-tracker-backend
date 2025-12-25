import re

def clean_text(text: str) -> str:
    cleaned_text = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", "", str(text).lower())).strip()
    
    if cleaned_text.startswith("upi"):
        cleaned_text = cleaned_text[3:].strip()
    
    return cleaned_text



def clean_text_BERT(text):
    """
    Clean and preprocess text for BERT embedding
    
    Args:
        text: Input text to clean
        
    Returns:
        Cleaned text string
    """
    # Convert words to lower case.
    text = text.lower()

    # Remove special characters and numbers. This also removes the dates 
    # which are not important in classifying expenses
    text = re.sub(r'[^\w\s]|https?://\S+|www\.\S+|https?:/\S+|[^\x00-\x7F]+|\d+', '', str(text).strip())
  
    # Tokenise 
    text_list = word_tokenize(text)
    result = ' '.join(text_list)
    result = result.split("upi")[1] if "upi" in result else result
    print("Cleaned Text:", result)
    return result