import torch, gradio as gr
from transformers import CLIPModel, CLIPProcessor
device="cuda" if torch.cuda.is_available() else "cpu"
processor=CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
model=CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(device).eval()
def match(image, labels):
    candidates=[x.strip() for x in labels.splitlines() if x.strip()]
    if image is None or not candidates: return {}
    inputs=processor(text=candidates,images=image.convert("RGB"),return_tensors="pt",padding=True).to(device)
    with torch.inference_mode(): scores=model(**inputs).logits_per_image.softmax(1)[0]
    return {label:float(score) for label,score in zip(candidates,scores.cpu())}
with gr.Blocks() as demo:
    gr.Markdown("# CLIP — compare an image with text descriptions")
    img=gr.Image(type="pil"); labels=gr.Textbox(value="a dog\na cat\na car\na landscape",lines=4,label="One candidate per line")
    btn=gr.Button("Compare"); out=gr.Label(num_top_classes=10); btn.click(match,[img,labels],out)
demo.launch()
