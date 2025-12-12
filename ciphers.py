class Encode_Decode:    
    def __init__(self) -> None:
        self.__keyword: str = 'Cipher' 
        self.__shift: int = 3 
        self.__NegShift: int = -3 
    def base64_encode(self, string: str) -> str:
        """Encode a string to Base64.
        
        Converts the input string to binary, groups bits into 6-bit chunks,
        and maps them to Base64 characters with appropriate padding.
        
        Args:
            string: The plaintext string to encode
            
        Returns:
            The Base64-encoded string
        """
        # Base64 character set for mapping numeric values to characters
        base64_chars: list[str] = [
            'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H',
            'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
            'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
            'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f',
            'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
            'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
            'w', 'x', 'y', 'z', '0', '1', '2', '3',
            '4', '5', '6', '7', '8', '9', '+', '/'
        ]
        base64_str: str = ''
        
        # Convert each character to 8-bit binary representation
        binary_str1: list[str] = [bin(ord(byte))[2:].zfill(8) for byte in string]
        
        # Concatenate all binary strings
        binary_str: str = ''.join(binary_str1)
        
        # Pad binary string with zeros to make length divisible by 6
        while len(binary_str) % 6 != 0:
            binary_str += '0'
        
        # Convert 6-bit binary chunks to Base64 characters
        for i in range(0, len(binary_str), 6):
            sixs: str = binary_str[i:i + 6]
            # Convert binary to decimal (0-63) and map to Base64 character
            dec: int = int(sixs, 2)
            base64_str += base64_chars[dec]
            
        # Add padding '=' characters to make output length divisible by 4
        while len(base64_str) % 4 != 0:
            base64_str += '='

        return base64_str

    def base64_decode(self, encoded: str) -> str:
        """Decode a Base64-encoded string.
        
        Reverses the Base64 encoding process by converting Base64 characters
        to 6-bit binary, grouping into 8-bit bytes, and converting back to text.
        
        Args:
            encoded: The Base64-encoded string to decode
            
        Returns:
            The decoded plaintext string
        """
        # Base64 character set for decoding
        base64_chars: list[str] = [
            'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H',
            'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
            'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
            'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f',
            'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
            'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
            'w', 'x', 'y', 'z', '0', '1', '2', '3',
            '4', '5', '6', '7', '8', '9', '+', '/'
        ]
        
        # Remove padding characters from the encoded string
        padding: int = encoded.count('=')
        encoded = encoded.rstrip('=')

        # Convert Base64 characters to 6-bit binary representations
        binary_string: str = ''
        for char in encoded:
            binary_string += format(base64_chars.index(char), '06b')
        
        # Group binary string into 8-bit bytes and convert to integers
        decoded_bytes: list[int] = []
        for i in range(0, len(binary_string), 8):
            byte: str = binary_string[i:i+8]
            # Only process complete 8-bit bytes
            if len(byte) == 8:
                decoded_bytes.append(int(byte, 2))
        
        # Convert bytes to characters and join into string
        decoded_string: str = ''.join(chr(b) for b in decoded_bytes)
        
        return decoded_string
    def caesar_encode(self, string):
        """Encode a string using Caesar cipher.
        
        Shifts each alphabetic character by a fixed amount (default 3),
        preserving case and leaving non-alphabetic characters unchanged.
        
        Args:
            string: The plaintext string to encode
            
        Returns:
            The Caesar-encoded string
        """
        encoded: str = ''
        
        # Process each character in the input string
        for char in string:
            if char.isalpha():
                # Determine ASCII start position (uppercase or lowercase)
                start: int = ord('A') if char.isupper() else ord('a')
                # Shift the character and wrap around using modulo 26
                encoded += chr((ord(char) - start + self.__shift) % 26 + start)
            else:
                # Preserve non-alphabetic characters unchanged
                encoded += char
        
        return encoded

    def caesar_decode(self, string: str) -> str:
        """Decode a Caesar-cipher-encoded string.
        
        Shifts each alphabetic character back by the fixed shift amount (default 3),
        reversing the encoding process.
        
        Args:
            string: The Caesar-encoded string to decode
            
        Returns:
            The decoded plaintext string
        """
        decode = ''
        for char in string:
            if char.isalpha():
                # Determine if uppercase or lowercase
                start = ord('A') if char.isupper() else ord('a')
                # Shift the character and wrap around if needed
                decode += chr((ord(char) - start + self.__NegShift) % 26 + start)
            else:
                # Keep non-alphabetic characters unchanged
                decode += char
        return decode
       


    def vigenere_encode(self, string: str) -> str:
        """Encode a string using Vigenere cipher.
        
        Uses a keyword to determine variable shift amounts for each character.
        The keyword is repeated as needed and only incremented for alphabetic characters.
        
        Args:
            string: The plaintext string to encode
            
        Returns:
            The Vigenere-encoded string
        """
        encoded = ''
        keyword = self.__keyword.upper()
        key_index = 0
        
        for char in string:
            if char.isalpha():
                # Get the shift value from the keyword
                shift = ord(keyword[key_index % len(keyword)]) - ord('A')
                # Determine if uppercase or lowercase
                start = ord('A') if char.isupper() else ord('a')
                # Shift the character
                encoded += chr((ord(char) - start + shift) % 26 + start)
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                encoded += char
        return encoded

    def vigenere_decode(self, string: str) -> str:
        """Decode a Vigenere-cipher-encoded string.
        
        Reverses the Vigenere encoding by using the same keyword to determine
        shift amounts and subtracting them from the encoded characters.
        
        Args:
            string: The Vigenere-encoded string to decode
            
        Returns:
            The decoded plaintext string
        """
        decoded = ''
        keyword = self.__keyword.upper()
        key_index = 0
        
        for char in string:
            if char.isalpha():
                # Get the shift value from the keyword
                shift = ord(keyword[key_index % len(keyword)]) - ord('A')
                # Determine if uppercase or lowercase
                start = ord('A') if char.isupper() else ord('a')
                # Shift the character back
                decoded += chr((ord(char) - start - shift) % 26 + start)
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                decoded += char
        return decoded