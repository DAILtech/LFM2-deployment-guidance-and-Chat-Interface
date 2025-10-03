from transformers import AutoModelForCausalLM, AutoTokenizer

# Load model and tokenizer from model directory
import os
model_id = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model")  # Use model directory
print("Loading model and tokenizer...")

try:
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        device_map="auto",
        torch_dtype="bfloat16",
        # attn_implementation="flash_attention_2"  # uncomment on compatible GPU
    )
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    print("Model loaded successfully!")
    
    # Generate answer
    prompt = "What is C. elegans?"
    print(f"\nPrompt: {prompt}")
    
    input_ids = tokenizer.apply_chat_template(
        [{"role": "user", "content": prompt}],
        add_generation_prompt=True,
        return_tensors="pt",
        tokenize=True,
    ).to(model.device)
    
    print("Generating response...")
    output = model.generate(
        input_ids,
        do_sample=True,
        temperature=0.3,
        min_p=0.15,
        repetition_penalty=1.05,
        max_new_tokens=512,
    )
    
    print("\n" + "="*50)
    print("Generated Response:")
    print("="*50)
    print(tokenizer.decode(output[0], skip_special_tokens=False))

except Exception as e:
    print(f"Error: {e}")
    print("Make sure you have the required dependencies installed:")
    print("pip install torch transformers accelerate")


