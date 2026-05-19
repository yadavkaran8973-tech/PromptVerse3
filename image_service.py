from diffusers import AutoPipelineForText2Image
import torch

device="cuda" if torch.cuda.is_available() else "cpu"

pipe=AutoPipelineForText2Image.from_pretrained(
"black-forest-labs/FLUX.1-schnell"
)

pipe=pipe.to(device)

print("Running:",device)
