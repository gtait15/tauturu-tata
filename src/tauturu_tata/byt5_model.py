from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, GenerationConfig
import torch
from tauturu_tata.text_cleaning import(
    standardize_line_breaks,
    remove_diacritics,
    split_directional_particles,
    standardize_glottals
)

TEST = ["Spell: Kia orana tatou katoatoa","Spell: Kia orana koe"]

class ByT5Model:
    DEFAULT_MAX_TOKENS = 392
    DEFAULT_MIN_TOKENS = 1

    def __init__(self, model_path:str):
        self.max_length = self.DEFAULT_MAX_TOKENS
        self.min_length = self.DEFAULT_MIN_TOKENS
        self.tokenizer = self.load_tokenizer(model_path)
        self.model = self.load_model(model_path)
        self.config = self.load_config(self.min_length, self.max_length)

    def load_tokenizer(self, model_path:str) -> AutoTokenizer:
        return AutoTokenizer.from_pretrained(model_path)

    #theoretically compiled model + static kv cache speed up generation
    def load_model(self, model_path:str) -> AutoModelForSeq2SeqLM:
        model = AutoModelForSeq2SeqLM.from_pretrained(model_path, device_map='auto')
        return torch.compile(model, mode="reduce-overhead", fullgraph=True)

    def load_config(self, min_length, max_new_tokens) -> GenerationConfig:
        return GenerationConfig(min_length=min_length,
                                max_new_tokens=max_new_tokens,
                                cache_implementation='static')

    #ByT5 model expects a task prefix "spell: ", so we need to add it on
    def prepend_prefix(self, sent:str) -> str:
        return "spell: " + sent

    def small_infer(self, sents:list) -> list:
        input_ids = self.tokenizer(sents, max_length=self.max_length,
            truncation=True,
            padding='max_length', return_tensors="pt").to(self.model.device)
        with torch.no_grad():
            output = self.model.generate(**input_ids, generation_config=self.config)
        return self.tokenizer.batch_decode(output, skip_special_tokens=True)

    def preprocess_text(self, text:str) -> list:
        text = standardize_glottals(text)
        text = split_directional_particles(text)
        text = remove_diacritics(text)
        sents = standardize_line_breaks(text).strip().split()
        sents = [self.prepend_prefix(sent) for sent in sents]
        return sents

    def infer_line(self, text: str) -> str:
        prediction = ""
        batch = self.preprocess_text(text)
        if not batch:
            return ""
        preds = self.small_infer(batch)
        for pred in preds:
            prediction += pred + " "
        return prediction

    def plain_text_infer(self, text: str) -> str:
        prediction = ""
        paragraphs = text.split("\n")
        for paragraph in paragraphs:
            prediction += self.infer_line(paragraph)
            #add "\n" that got eaten by first split. streamlit wants double \n
            prediction += "\n\n"      
        return prediction.strip()

    def list_infer(self, lines:list) -> list:
        predictions = []
        for line in lines:
            predictions.append(self.infer_line(line)+"\n")
        return predictions