import machine
import time

# Define the pin for the buzzer
buzzer_pin = machine.Pin(13, machine.Pin.OUT)
buzzer = machine.PWM(buzzer_pin)

# Note frequencies (Hz)
# Frequency Map for Moonlight Sonata
NOTES = {
    'E5': 659.26,
    'D#5': 622.25,
    'B4': 493.88,
    'D5': 587.33,
    'C5': 523.25,
    'A4': 440.00,
    'E4': 329.63, # Used in the left hand/bass later
    'OFF': 0
}

# Melody: (Note, Duration in seconds)
fur_elise_intro = [
    ('E5', 0.15), ('D#5', 0.15), ('E5', 0.15), ('D#5', 0.15), ('E5', 0.15),
    ('B4', 0.15), ('D5', 0.15), ('C5', 0.15), ('A4', 0.30)
]

def play_tone(frequency, duration, volume=512, pause=0.06):
    """
    frequency: Hz from your NOTES dictionary
    duration: seconds to hold the note
    volume: 0 to 1023 (duty cycle)
    pause: gap between notes (0.01 for smooth, 0.1 for bouncy)
    """
    if frequency == 0:
        buzzer.duty(0)
    else:
        # Pass the Hz value from your chart to the PWM hardware
        buzzer.freq(int(frequency)) 
        # Set volume: 512 is 50% duty (loud), 50 is very soft (pp)
        buzzer.duty(volume) 
        
    time.sleep(duration)
    
    # Brief silence to separate notes
    buzzer.duty(0)
    time.sleep(pause)

print("Playing melody...")

try:
    for note, duration in fur_elise_intro:
        freq = NOTES.get(note, 0) 
        play_tone(freq, duration, volume=200) 
finally:
    buzzer.deinit() 