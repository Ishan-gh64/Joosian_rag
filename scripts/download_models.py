"""Download BGE-M3 and save the embedding model and tokenizer under ./models.

Idempotent: a marker file is written only after everything succeeded, so later
runs skip the download, and an interrupted run is resumed on the next start.
"""

import logging
from pathlib import Path

from huggingface_hub import snapshot_download
from transformers import AutoTokenizer

MODEL_ID = "BAAI/bge-m3"
EMBEDDING_DIR = Path("models/embeddings/bge-m3")
TOKENIZER_DIR = Path("models/tokenizers/bge-m3")
DONE_MARKER = Path("models/.bge-m3.done")

logger = logging.getLogger(__name__)


def main() -> None:
    if DONE_MARKER.exists():
        logger.info("Models already present (%s), skipping download", DONE_MARKER)
        return

    snapshot_download(
        repo_id=MODEL_ID,
        local_dir=EMBEDDING_DIR,
        ignore_patterns=["onnx/*", "imgs/*", "*.jpg", "*.png"],
    )
    logger.info("Saved embedding model to %s", EMBEDDING_DIR)

    tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_DIR)
    tokenizer.save_pretrained(TOKENIZER_DIR)
    logger.info("Saved tokenizer to %s", TOKENIZER_DIR)

    DONE_MARKER.write_text(MODEL_ID)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    main()
