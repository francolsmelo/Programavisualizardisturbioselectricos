import streamlit as st
import plotly.graph_objects as go
from power_quality import PowerQualityAnalyzer


st.set_page_config(page_title="Power Quality Analyzer", layout="wide")

st.title("Power Quality Visualization Tool")
st.write("Analyze various power disturbances on a 60 Hz sinusoidal wave")

# Initialize the analyzer
analyzer = PowerQualityAnalyzer()

# Sidebar controls
st.sidebar.header("Disturbance Controls")

# Base wave parameters
base_voltage = st.sidebar.number_input("Nominal Voltage (V)", min_value=100, max_value=140, value=120)
analyzer.voltage = base_voltage

# Flicker controls
flicker_enabled = st.sidebar.checkbox("Enable Flicker")
if flicker_enabled:
    flicker_freq = st.sidebar.slider("Flicker Frequency (Hz)", 1, 20, 10)
    flicker_depth = st.sidebar.slider("Flicker Depth", 0.0, 0.5, 0.1)

# Harmonics controls
harmonics_enabled = st.sidebar.checkbox("Enable Harmonics")
if harmonics_enabled:
    h3_amplitude = st.sidebar.slider("3rd Harmonic Amplitude (%)", 0, 50, 20) / 100
    h5_amplitude = st.sidebar.slider("5th Harmonic Amplitude (%)", 0, 30, 10) / 100
    h7_amplitude = st.sidebar.slider("7th Harmonic Amplitude (%)", 0, 20, 5) / 100

# Notching controls
notching_enabled = st.sidebar.checkbox("Enable Notching")
if notching_enabled:
    notch_depth = st.sidebar.slider("Notch Depth", 0.0, 0.5, 0.3)
    notch_width = st.sidebar.slider("Notch Width (ms)", 0.1, 2.0, 1.0) / 1000

# Generate base wave
wave = analyzer.generate_base_wave()

# Apply disturbances
if flicker_enabled:
    wave = analyzer.add_flicker(wave, flicker_freq, flicker_depth)

if harmonics_enabled:
    wave = analyzer.add_harmonics(wave, 
                                harmonic_numbers=[3, 5, 7],
                                amplitudes=[h3_amplitude, h5_amplitude, h7_amplitude])

if notching_enabled:
    wave = analyzer.add_notching(wave, notch_depth, notch_width)

# Create the plot
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=analyzer.time * 1000,  # Convert to milliseconds
    y=wave,
    mode='lines',
    name='Voltage',
    line=dict(color='blue')
))

fig.update_layout(
    title='Voltage Waveform Analysis',
    xaxis_title='Time (ms)',
    yaxis_title='Voltage (V)',
    showlegend=True,
    height=600,
    xaxis=dict(
        rangeslider=dict(visible=True),
        type="linear"
    )
)

# Display the plot
st.plotly_chart(fig, use_container_width=True)

# Information section
st.markdown("""
### About Power Quality Disturbances

1. **Voltage Flicker**: 
   - Systematic variation of the voltage envelope
   - Can cause visible light fluctuations
   
2. **Harmonics**: 
   - Additional frequency components that are multiples of the fundamental frequency
   - Can cause equipment heating and malfunction
   
3. **Notching**: 
   - Periodic voltage disturbances caused by electronic device operation
   - Can indicate power electronic switching issues
""")
