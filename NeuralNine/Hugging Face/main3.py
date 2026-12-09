
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# Model Hugging Face
MODEL = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL)

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(
    MODEL,
    torch_dtype="auto",
    device_map="auto"
)

print("Model loaded !")

# Chat loop
messages = [
    {
        "role": "system",
        "content": "You are an intelligent assistant"
    }
]

while True:

    user_input = input("\nUser: ")

    if user_input.lower() in ["/exit", "/quit", "/stop"]:
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    # Format prompt
    inputs = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_tensors="pt",
        return_dict=True
    )

    # Move inputs to model device
    inputs = inputs.to(model.device)

    # Generate response
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=256,
            max_length=None,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            pad_token_id=tokenizer.eos_token_id
        )

    # Decode only generated tokens
    input_length = inputs["input_ids"].shape[-1]

    response = tokenizer.decode(
        outputs[0][input_length:],
        skip_special_tokens=True
    )

    print("\nAssistant :", response)

    messages.append({
        "role": "assistant",
        "content": response
    })

