from transformers import AutoTokenizer, GenerationConfig
from optimum.onnxruntime import ORTModelForSeq2SeqLM
import torch
from tauturu_tata.text_cleaning import(
    standardize_line_breaks,
    remove_diacritics,
    split_directional_particles,
    standardize_glottals
)

class ByT5Model:
    DEFAULT_MAX_TOKENS = 392
    DEFAULT_MIN_TOKENS = 1
    BATCH_SIZE = 32

    def __init__(self, model_path:str):
        self.max_length = self.DEFAULT_MAX_TOKENS
        self.min_length = self.DEFAULT_MIN_TOKENS
        self.tokenizer = self._load_tokenizer(model_path)
        self.model = self.load_model(model_path)
        self.config = self._load_config(self.min_length, self.max_length)

    def _load_tokenizer(self, model_path:str) -> AutoTokenizer:
        return AutoTokenizer.from_pretrained(model_path)

    #theoretically compiled model + static kv cache speed up generation
    def load_model(self, model_path:str) -> ORTModelForSeq2SeqLM:
       return ORTModelForSeq2SeqLM.from_pretrained(model_path)
        

    def _load_config(self, min_length, max_new_tokens) -> GenerationConfig:
        return GenerationConfig(min_length=min_length,
                                max_new_tokens=max_new_tokens)

    #ByT5 model expects a task prefix "spell: ", so we need to add it on
    def _prepend_prefix(self, sent:str) -> str:
        return "spell: " + sent

    def small_infer(self, sents:list) -> list:
        input_ids = self.tokenizer(sents, max_length=self.max_length,
            truncation=True,
            padding=True, return_tensors="pt").to(self.model.device)
        longest = input_ids["input_ids"].shape[1]
        with torch.no_grad():
            output = self.model.generate(**input_ids, generation_config=self.config,
                                          max_new_tokens=min(self.max_length, longest * 2))
        return self.tokenizer.batch_decode(output, skip_special_tokens=True)

    def preprocess_text(self, text:str) -> list:
        text = standardize_glottals(text)
        text = split_directional_particles(text)
        text = remove_diacritics(text)
        sents = standardize_line_breaks(text).strip().split("\n")
        sents = [self._prepend_prefix(sent) for sent in sents if sent.strip()]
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

    def infer_sentences(self, sents: list) -> list:
        order = sorted(range(len(sents)), key=lambda i: len(sents[i]))
        preds = [None] * len(sents)
        for start in range(0, len(order), self.BATCH_SIZE):
            idx = order[start:start + self.BATCH_SIZE]
            for i, p in zip(idx, self.small_infer([sents[i] for i in idx])):
                preds[i] = p
        return preds

    def _infer_paragraphs(self, paragraphs: list) -> list:
        batches = [self.preprocess_text(p) for p in paragraphs]
        preds = iter(self.infer_sentences([s for b in batches for s in b]))
        return [" ".join(next(preds) for _ in b) for b in batches]

    def plain_text_infer(self, text: str) -> str:
        return "\n\n".join(self._infer_paragraphs(text.split("\n"))).strip()

    def list_infer(self, lines: list) -> list:
        return [p + "\n" for p in self._infer_paragraphs(lines)]