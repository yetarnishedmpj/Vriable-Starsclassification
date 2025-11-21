import numpy as np
import matplotlib.pyplot as plt
import os

# Constants
STEFAN_BOLTZMANN_CONSTANT = 5.670374419e-8  # W/m^2/K^4
SUN_LUMINOSITY = 3.828e26  # Watts
SUN_RADIUS = 6.955e8  # meters

# Load data from CSV file
file_path = os.path.expanduser(r"C:\Users\mahar\Downloads\vsd2.csv")

try:
    data = np.loadtxt(file_path, delimiter=',', skiprows=1)
except Exception as e:
    raise RuntimeError(f"Error loading file: {e}")

# Extract phase and brightness data
phase, brightness = data[:, 0], data[:, 1]

# Normalize brightness
brightness_normalized = (brightness - np.mean(brightness)) / np.std(brightness)

# Perform FFT analysis
n = len(brightness_normalized)
fft_result = np.fft.fft(brightness_normalized)
power_spectrum = np.abs(fft_result) ** 2

# Compute frequency values
frequencies = np.fft.fftfreq(n, d=1/n)

# Consider only positive frequencies
positive_mask = frequencies > 0
positive_frequencies = frequencies[positive_mask]
positive_power_spectrum = power_spectrum[positive_mask]

# Identify dominant frequency and period
dominant_index = np.argmax(positive_power_spectrum)
dominant_frequency = positive_frequencies[dominant_index]
dominant_period = 1 / dominant_frequency if dominant_frequency != 0 else np.inf

# Identify secondary peak (if applicable)
sorted_indices = np.argsort(positive_power_spectrum)[::-1]
secondary_index = sorted_indices[1] if len(sorted_indices) > 1 else None
secondary_frequency = positive_frequencies[secondary_index] if secondary_index else None

# Estimate temperature (blackbody radiation model)
luminosity_variation = np.max(brightness) - np.min(brightness)
try:
    estimated_temperature = (luminosity_variation * SUN_LUMINOSITY /
                             (4 * np.pi * SUN_RADIUS**2 * STEFAN_BOLTZMANN_CONSTANT)) ** 0.25
except Exception as e:
    estimated_temperature = float('nan')
    print(f"Error estimating temperature: {e}")

# Estimate stellar radius
try:
    estimated_radius = np.sqrt(luminosity_variation * SUN_LUMINOSITY /
                               (4 * np.pi * STEFAN_BOLTZMANN_CONSTANT * estimated_temperature**4))
except Exception as e:
    estimated_radius = float('nan')
    print(f"Error estimating radius: {e}")

# Plot power spectrum with log scale
plt.figure(figsize=(10, 5))
plt.plot(positive_frequencies, positive_power_spectrum, label='Power Spectrum', color='black')
plt.axvline(x=dominant_frequency, color='blue', linestyle='-.',
            label=f'Dominant: {dominant_frequency:.2f} cycles/phase')

# Mark secondary peak (if present)
if secondary_index is not None:
    plt.axvline(x=secondary_frequency, color='red', linestyle='--',
                label=f'Secondary: {secondary_frequency:.2f} cycles/phase')

plt.yscale("log")
plt.title('Power Spectrum Analysis')
plt.xlabel('Frequency (cycles/phase)')
plt.ylabel('Power (log scale)')
plt.legend()
plt.grid(True)
plt.xlim(0, max(positive_frequencies))
plt.show()

# Print results
print(f'Dominant Frequency: {dominant_frequency:.4f} cycles/phase')
print(f'Dominant Period: {dominant_period:.4f} phases (or cycles)')
if secondary_index is not None:
    print(f'Secondary Frequency: {secondary_frequency:.4f} cycles/phase')
else:
    print("No secondary peak found")
print(f'Estimated Temperature: {estimated_temperature:.2f} K')
print(f'Estimated Radius: {estimated_radius / SUN_RADIUS:.2f} times the Sun\'s radius')
