from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout,
    QLabel, QLineEdit, QPushButton, QRadioButton, QButtonGroup
)
from PyQt6.QtCore import Qt
from ciphers import Encode_Decode


class MyGui(QWidget):
    """Main GUI class for the cipher application.
    
    Provides a user interface to select cipher types, input text,
    and perform encoding/decoding operations.
    """
    def __init__(self, parent=None) -> None:
        """Initialize the GUI window and components."""
        super().__init__(parent)
        self.output_text: str = ''
        self.cipher: Encode_Decode = Encode_Decode()
        
        self.setWindowTitle('Ciphers')
        self.setGeometry(100, 100, 600, 400)
        
        # Initialize the user interface components
        main_layout: QVBoxLayout = QVBoxLayout()
        
        # Create and configure title label
        title: QLabel = QLabel('DECODE OR ENCODE')
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet('font-weight: bold; font-size: 14px;')
        main_layout.addWidget(title)
        
        # Create cipher selection section
        cipher_layout: QGridLayout = QGridLayout()
        
        cipher_layout.addWidget(QLabel('Cipher Type:'), 0, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        
        # Create radio buttons for cipher selection
        rb_layout: QHBoxLayout = QHBoxLayout()
        self.cipher_group: QButtonGroup = QButtonGroup(self)
        
        # Create cipher type radio buttons
        self.rb_shift10: QRadioButton = QRadioButton('Base64')
        self.rb_shift15: QRadioButton = QRadioButton('Caesar Cipher')
        self.rb_shift20: QRadioButton = QRadioButton('Vigenere Cipher')
        
        rb_layout.addWidget(self.rb_shift10)
        rb_layout.addWidget(self.rb_shift15)
        rb_layout.addWidget(self.rb_shift20)
        
        # Add buttons to group with IDs for later identification
        self.cipher_group.addButton(self.rb_shift10, 1)  # Base64
        self.cipher_group.addButton(self.rb_shift15, 2)  # Caesar
        self.cipher_group.addButton(self.rb_shift20, 3)  # Vigenere
        
        # Set Base64 as the default cipher
        self.rb_shift10.setChecked(True)
        
        cipher_layout.addLayout(rb_layout, 0, 1)
        main_layout.addLayout(cipher_layout)
        
        # Create text input field
        form: QFormLayout = QFormLayout()
        self.text_input: QLineEdit = QLineEdit()
        self.text_input.setPlaceholderText('Enter text to encode or decode...')
        form.addRow('Text:', self.text_input)
        main_layout.addLayout(form)
        
        # Create output display label
        self.output_label: QLabel = QLabel(self.output_text)
        self.output_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.output_label.setStyleSheet('font-size: 12px; padding: 10px; border-radius: 4px;')
        self.output_label.setWordWrap(True)
        main_layout.addWidget(self.output_label)
        
        # Create action buttons for encoding and decoding
        button_layout: QHBoxLayout = QHBoxLayout()
        
        # Encode button connected to encode method
        encode_btn: QPushButton = QPushButton('Encode')
        encode_btn.clicked.connect(self.encode)
        button_layout.addWidget(encode_btn)
        
        # Decode button connected to decode method
        decode_btn: QPushButton = QPushButton('Decode')
        decode_btn.clicked.connect(self.decode)
        button_layout.addWidget(decode_btn)
        main_layout.addLayout(button_layout)
        
        # Add stretch to push buttons to top
        main_layout.addStretch()
        self.setLayout(main_layout)

    
    def encode(self) -> None:
        """Encode the input text using the selected cipher method.
        
        Retrieves the input text and selected cipher type, performs encoding,
        and displays the result in the output label.
        """
        # Get the input text from the text field
        text: str = self.text_input.text()
        
        # Get the ID of the selected cipher type
        encode_id: int = self.cipher_group.checkedId()
        
        # Perform encoding based on selected cipher
        if encode_id == 1:
            # Base64 encoding
            self.output_text = self.cipher.base64_encode(text)
        elif encode_id == 2:
            # Caesar cipher encoding
            self.output_text = self.cipher.caesar_encode(text)
        elif encode_id == 3:
            # Vigenere cipher encoding
            self.output_text = self.cipher.vigenere_encode(text)
        else:
            print('something went wrong')
        
        # Update the output label with the encoded text
        self.output_label.setText(self.output_text)

    def decode(self) -> None:
        """Decode the input text using the selected cipher method.
        
        Retrieves the input text and selected cipher type, performs decoding,
        and displays the result in the output label.
        """
        # Get the input text from the text field
        text: str = self.text_input.text()
        
        # Get the ID of the selected cipher type
        decode_id: int = self.cipher_group.checkedId()
        
        # Perform decoding based on selected cipher
        if decode_id == 1:
            # Base64 decoding
            self.output_text = self.cipher.base64_decode(text)
        elif decode_id == 2:
            # Caesar cipher decoding
            self.output_text = self.cipher.caesar_decode(text)
        elif decode_id == 3:
            # Vigenere cipher decoding
            self.output_text = self.cipher.vigenere_decode(text)
        else:
            print('something went wrong')
        
        # Update the output label with the decoded text
        self.output_label.setText(self.output_text)




if __name__ == '__main__':
    # This allows gui.py to be run directly for testing
    app: QApplication = QApplication([])
    window: MyGui = MyGui()
    window.show()
    app.exec()
