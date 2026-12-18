# VEX-V5-midi-to-motors
Takes a one-track midi input and returns a C++ program to be used with VEX V5 Smart Motors.

# Dependencies
- Python 3.14
- pretty_midi
- VEXCode V5

# Usage

<code>python converter.py input.mid</code>

.v5cpp files are weird, so it just outputs a .cpp file that you can copy-and-paste into VEXCode V5. The motor is set to Port 1 by default.

# Disclaimer
Made using ChatGPT
