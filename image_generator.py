import torch
from diffusers import StableDiffusionPipeline

# Cache the Stable Diffusion model so it loads only once
pipe = None

def load_model():
    global pipe
    if pipe is None:
        model_id = "runwayml/stable-diffusion-v1-5"
        pipe = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float32  # use float16 if you have a GPU with enough VRAM
        )
        device = "cuda" if torch.cuda.is_available() else "cpu"
        pipe = pipe.to(device)
    return pipe

def generate_image(company: str, topic: str, bg_color: str, output_file: str = "brochure_image.png") -> str:
    """Generate an AI image for the brochure and save it."""
    pipe = load_model()
    prompt = f"Professional brochure design for {company}, theme: {topic}, background color {bg_color}, modern, clean style"
    
    image = pipe(prompt, guidance_scale=7.5).images[0]
    image.save(output_file)
    return output_file  # return path so Streamlit can load it
