import streamlit as st
from transformers import pipeline

class BrochureLLM:
    def __init__(self):
        # Run model locally instead of API
        self.generator = pipeline("text-generation", model="gpt2")

    def generate_brochure_content(self, company, topic, bg_color):
        prompt = f"""
        You are a professional marketing content generator.
        Company: {company}
        Topic: {topic}
        Background: {bg_color}
        Generate JSON:
        {{
            "title": "Sample",
            "content": "Sample Content"
        }}
        """
        return self.generator(prompt, max_length=300, num_return_sequences=1)[0]["generated_text"]


# ✅ Cache the object creation, not the class itself
@st.cache_resource
def get_brochure_llm():
    return BrochureLLM()



