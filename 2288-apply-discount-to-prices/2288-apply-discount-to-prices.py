class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        # Helper function to check if a word is a valid price
        # A valid price must start with '$' and all remaining characters must be digits
        def valid_price(s: str) -> bool:
            s = s[1:]  # skip the '$'
            if s == '':   # case like "$" with no digits
                return False
            for ch in s:
                if not ch.isnumeric():
                    return False
            return True

        # Split the sentence into words
        words = sentence.split(' ')
        
        for i in range(len(words)):
            # If the word starts with '$' and is a valid price
            if words[i].startswith('$') and valid_price(words[i]):
                # Extract the numeric part, convert to int
                price = int(words[i][1:])
                # Apply the discount: new_price = price * (100 - discount) / 100
                discounted = price * (100 - discount) / 100
                # Format back to string with 2 decimal places
                words[i] = f'${discounted:.2f}'
        
        # Join words back into a sentence and return
        return ' '.join(words)