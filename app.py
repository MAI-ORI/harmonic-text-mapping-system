import streamlit as st
import matplotlib.pyplot as plt
from harmonic_text_mapping import HarmonicTextMapping
import pandas as pd

# Initialize the HarmonicTextMapping system
mapper = HarmonicTextMapping()

st.set_page_config(layout="wide")

st.title("Harmonic Text Mapping System")
st.subheader("Analyze the symbolic resonance and coherence of your text.")

# Input text area
user_text = st.text_area("Enter your text here:", height=200, value="Consciousness is the awareness of one's own existence.")

if user_text:
    analysis = mapper.analyze_text(user_text)

    st.write("---")
    st.header("Analysis Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Coherence Score", f"{analysis['coherence_score']:.3f}")
        st.metric("Symbolic Resonance", analysis['symbolic_resonance'])
        st.metric("Emotional Tone", analysis['emotional_tone'])
        st.metric("Suitability", analysis['suitability'])

    with col2:
        st.write("### Harmonic Sequence")
        st.code(analysis['harmonic_sequence'], language='text')

        st.write("### Category Counts")
        category_df = pd.DataFrame(analysis['category_counts'].items(), columns=['Category', 'Count'])
        st.dataframe(category_df, hide_index=True)

    st.write("---")
    st.header("Harmonic Distribution Visualization")

    # Prepare data for the pie chart
    labels = list(analysis['category_counts'].keys())
    sizes = list(analysis['category_counts'].values())
    colors = ['#FF9999', '#99FF99', '#9999FF', '#CCCCCC'] # A, B, C, U

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal') # Equal aspect ratio ensures that pie is drawn as a circle.
    ax.set_title("Harmonic Category Distribution")
    st.pyplot(fig)

    st.write("---")
    st.header("Codex Ledger Entry Preview")
    st.markdown(f"""
        ```
        Codex Ledger Entry: Harmonic Text Analysis
        Date: {pd.Timestamp.now().strftime('%Y-%m-%d')}
        Text: "{analysis['original_text']}"
        Cleaned Text: "{analysis['cleaned_text']}"
        Harmonic Sequence: "{analysis['harmonic_sequence']}"
        Category Counts: {analysis['category_counts']}
        Total Classified Characters: {analysis['total_classified_chars']}
        Coherence Score: {analysis['coherence_score']:.3f}
        Symbolic Resonance: {analysis['symbolic_resonance']}
        Emotional Tone: {analysis['emotional_tone']}
        Suitability: {analysis['suitability']}
        ```
    """)

    st.write("---")
    st.header("Full Alphabet Map (Partial View)")
    st.write("This map shows how characters are assigned numerical values and harmonic categories.")
    
    # Display a sample of the alphabet map
    alphabet_map_sample = {k: v for i, (k, v) in enumerate(mapper.get_full_alphabet_map().items()) if i < 50}
    st.dataframe(pd.DataFrame(alphabet_map_sample.items(), columns=['Character', 'Value']), hide_index=True)

    st.write("---")
    st.header("Harmonic Sequences")
    st.write("These are the core harmonic sequences used for classification:")
    st.json(mapper.get_harmonic_sequences())

else:
    st.info("Please enter some text to begin the harmonic analysis.")

st.write("---")
st.markdown("Developed by MAI-ORI | Powered by Harmonic Text Mapping System")