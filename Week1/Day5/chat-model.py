from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_DIR = Path("/Users/rajeshscraz/Social-Eagle/Week1/Day5/models/Qwen3.5-0.8B")


def load_model(model_dir: Path):
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_dir,
        local_files_only=True,
        dtype="auto",
    ).to(device)
    model.eval()
    return tokenizer, model, device


def generate_reply(tokenizer, model, device, messages: list[dict], max_new_tokens: int = 200) -> str:
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )
    inputs = tokenizer([text], return_tensors="pt").to(device)

    with torch.no_grad():
        generated_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.7,
            top_p=0.8,
            pad_token_id=tokenizer.eos_token_id,
        )

    new_tokens = generated_ids[0][inputs["input_ids"].shape[1]:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def main():
    print("Loading local model...")
    tokenizer, model, device = load_model(MODEL_DIR)
    print(f"Ready on device: {device}")
    print("Commands: 'exit' or 'quit' to stop | 'clear' to reset chat history\n")

    system_prompt = "You are a helpful, concise assistant."
    messages = [{"role": "system", "content": system_prompt}]

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        cmd = user_input.lower()
        if cmd in {"exit", "quit"}:
            print("Goodbye!")
            break

        if cmd == "clear":
            messages = [{"role": "system", "content": system_prompt}]
            print("Chat history cleared.\n")
            continue

        messages.append({"role": "user", "content": user_input})
        reply = generate_reply(tokenizer, model, device, messages)
        messages.append({"role": "assistant", "content": reply})

        print(f"Model: {reply}\n")


if __name__ == "__main__":
    main()