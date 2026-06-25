from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch


def load_summarizer(model_name: str = "sshleifer/distilbart-cnn-12-6"):
    """Load tokenizer and seq2seq model for summarization.

    Returns a small dict containing the tokenizer, model, and device flag.
    """
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
    model.to(device)

    return {"tokenizer": tokenizer, "model": model, "device": device}


def generate_summary(summarizer, text: str, max_length: int = 200, min_length: int = 50, do_sample: bool = False, num_beams: int = 4):
    """Generate a summary using the loaded seq2seq model.

    `summarizer` is the dict returned by `load_summarizer()`.
    """
    if not text or not text.strip():
        return ""

    tokenizer = summarizer["tokenizer"]
    model = summarizer["model"]
    device = summarizer["device"]

    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=1024)
    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        summary_ids = model.generate(
            **inputs,
            max_length=max_length,
            min_length=min_length,
            do_sample=do_sample,
            num_beams=num_beams,
            early_stopping=True,
        )

    summary = tokenizer.batch_decode(summary_ids, skip_special_tokens=True)[0]
    return summary
