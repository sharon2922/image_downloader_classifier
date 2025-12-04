from typing import Any

class ImageClassifier:
    def __init__(self, model_name: str = "resnet18"):
        self.model_name = model_name
        self.model: Any = None  # Will be loaded later

    def load_pretrained(self) -> None:
        """
        Load pretrained image model.
        """
        raise NotImplementedError("load_pretrained() not implemented yet.")

    def predict(self, image_path: str) -> str:
        """
        Predict the class label of a given image.
        """
        raise NotImplementedError("predict() not implemented yet.")
