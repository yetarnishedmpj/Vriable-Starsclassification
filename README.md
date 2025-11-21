# **Variable Star Data Analysis & FFT Spectrum Plotter**

## **Overview**

This software provides a computational framework for the analysis of variable star light curves. Utilizing Fast Fourier Transform (FFT) algorithms, the tool processes time-domain luminosity data to identify dominant pulsation frequencies. Furthermore, it derives fundamental stellar parameters—specifically effective temperature and radius—based on luminosity variations and the Stefan-Boltzmann law.

## **Key Features**

* **Spectral Analysis:** Implementation of FFT to transform time-series brightness data into frequency-domain power spectra.  
* **Periodicity Detection:** Automated identification of primary and secondary pulsation periods within the light curve.  
* **Stellar Parameter Estimation:** Calculation of stellar temperature (Kelvin) and radius (solar radii) utilizing blackbody radiation models.  
* **Data Visualization:** Generation of logarithmic power spectrum plots for the visual assessment of frequency peaks.

## **System Requirements**

To execute this script, the following Python environment and dependencies are required:

* **Python 3.x**  
* **NumPy:** For numerical operations and FFT computations.  
* **Matplotlib:** For data visualization and plotting.

Install the dependencies via pip:

pip install numpy matplotlib

## **Data Acquisition and Formatting**

The software requires an input CSV file designated as vsd2.csv. The following sections detail the acquisition sources and the required data schema.

### **Data Sources**

Observational data for variable stars may be retrieved from the following standard astronomical archives:

* **AAVSO (American Association of Variable Star Observers):** [Data Download Portal](https://www.aavso.org/data-download).  
* **ASAS-SN (All-Sky Automated Survey for Supernovae):** [Variable Stars Database](https://asas-sn.osu.edu/variables).  
* **NASA Exoplanet Archive:** For high-precision photometric data from missions such as Kepler or TESS.

### **Data Formatting Specification**

The input file must strictly adhere to the following CSV schema.

* **Filename:** vsd2.csv (or modify the file\_path variable within the source code).  
* **Structure:** Two distinct columns without headers (headers are skipped by the loader, but column order is critical).  
  * **Column 1:** Phase, Time, or Julian Date.  
  * **Column 2:** Brightness Magnitude or Flux.

**Example Schema (vsd2.csv):**

Phase,Brightness  
0.1,10.5  
0.2,10.8  
0.3,11.2  
0.4,10.9  
...

### **Formatting Procedures**

#### **Method A: Processing Raw Observational Data**

When utilizing raw datasets (e.g., from AAVSO), the file must be pre-processed:

1. Import the raw data into a spreadsheet application (e.g., Excel).  
2. Isolate the **Julian Date (JD)** and **Magnitude** columns.  
3. Remove all extraneous metadata and columns.  
4. Export the cleaned dataset as vsd2.csv.

#### **Method B: Digitization of Graphical Data**

In instances where raw data is unavailable, data points may be extracted from published light curves:

1. Access a digitization tool such as [**WebPlotDigitizer**](https://automeris.io/WebPlotDigitizer/).  
2. Upload the source image of the light curve.  
3. Calibrate the coordinate system by defining reference points on the X and Y axes.  
4. Extract data points along the curve.  
5. Export the dataset to CSV format and rename columns to match the required schema.

## **Configuration**

Prior to execution, the source code must be configured to reference the local directory of the dataset.

Locate the following definition in trialvsdfinalfinalv3.py:

file\_path \= os.path.expanduser(r"C:\\Users\\mahar\\Downloads\\vsd2.csv")

Update the absolute path to correspond with the location of vsd2.csv on the host machine.

**Example (Unix/Linux/macOS):**

file\_path \= os.path.expanduser(r"\~/Downloads/vsd2.csv")

## **Usage**

1. Ensure vsd2.csv is located at the specified path.  
2. Execute the script via the command line interface:  
   python trialvsdfinalfinalv3.py

## **Output Interpretation**

Upon successful execution, the software provides both console output and a graphical interface.

**Console Metrics:**

* **Dominant Frequency:** The primary oscillation frequency derived from the power spectrum (cycles/phase).  
* **Dominant Period:** The inverse of the dominant frequency, representing the full cycle duration.  
* **Estimated Temperature:** Theoretical effective temperature derived from luminosity variance.  
* **Estimated Radius:** Theoretical stellar radius derived relative to the solar radius.

Graphical Output:  
A logarithmic plot displaying Power vs. Frequency. The dominant periodicity is denoted by a vertical indicator, signifying the primary mode of pulsation.