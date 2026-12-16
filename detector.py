"""Student module (TODOs 1-2): loads the pretrained object detector and runs it on a photo."""
from vision import load_model


def initialize_detector():
    return load_model()


def detect_objects(model, photo):
    return model.predict(photo)
