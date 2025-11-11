import numpy as np
from scipy import signal

class PowerQualityAnalyzer:
    def __init__(self, frequency=60, voltage=120, sampling_rate=10000):
        self.frequency = frequency
        self.voltage = voltage
        self.sampling_rate = sampling_rate
        self.time = np.linspace(0, 0.1, int(sampling_rate * 0.1))  # 100ms duration
        
    def generate_base_wave(self):
        """Generate the base 60 Hz sinusoidal wave"""
        return self.voltage * np.sin(2 * np.pi * self.frequency * self.time)
    
    def add_flicker(self, wave, modulation_frequency=10, modulation_depth=0.1):
        """Add voltage flicker to the wave"""
        flicker_envelope = 1 + modulation_depth * np.sin(2 * np.pi * modulation_frequency * self.time)
        return wave * flicker_envelope
    
    def add_harmonics(self, wave, harmonic_numbers=[3, 5, 7], amplitudes=[0.2, 0.1, 0.05]):
        """Add harmonics to the wave"""
        harmonic_wave = np.zeros_like(wave)
        for harmonic, amplitude in zip(harmonic_numbers, amplitudes):
            harmonic_wave += self.voltage * amplitude * np.sin(2 * np.pi * self.frequency * harmonic * self.time)
        return wave + harmonic_wave
    
    def add_notching(self, wave, notch_depth=0.3, notch_width=0.001):
        """Add notching to the wave"""
        notched_wave = wave.copy()
        period = 1/self.frequency
        samples_per_period = int(period * self.sampling_rate)
        
        for i in range(int(len(self.time)/samples_per_period)):
            notch_center = i * samples_per_period + samples_per_period // 2
            notch_samples = int(notch_width * self.sampling_rate)
            start_idx = notch_center - notch_samples//2
            end_idx = notch_center + notch_samples//2
            
            if start_idx >= 0 and end_idx < len(notched_wave):
                notched_wave[start_idx:end_idx] *= (1 - notch_depth)
        
        return notched_wave
