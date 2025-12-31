import comfy.sample as comfy_sample
import numpy as np
import torch
from kokoro_onnx import Kokoro
import logging
import os
import requests
from tqdm import tqdm

logger = logging.getLogger(__name__)



AVAILABLE_SPEAKERS = [
    "af_heart",
    "af_alloy",
    "af_aoede",
    "af_bella",
    "af_jessica",
    "af_kore",
    "af_nicole",
    "af_nova",
    "af_river",
    "af_sarah",
    "af_sky",
    "am_adam",
    "am_echo",
    "am_eric",
    "am_fenrir",
    "am_liam",
    "am_michael",
    "am_onyx",
    "am_puck",
    "am_santa",
    "bf_alice",
    "bf_emma",
    "bf_isabella",
    "bf_lily",
    "bm_daniel",
    "bm_fable",
    "bm_george",
    "bm_lewis",
    "jf_alpha",
    "jf_gongitsune",
    "jf_nezumi",
    "jf_tebukuro",
    "jm_kumo",
    "zf_xiaobei",
    "zf_xiaoni",
    "zf_xiaoxiao",
    "zf_xiaoyi",
    "zm_yunjian",
    "zm_yunxi",
    "zm_yunxia",
    "zm_yunyang",
    "ef_dora",
    "em_alex",
    "em_santa",
    "ff_siwis",
    "hf_alpha",
    "hf_beta",
    "hm_omega",
    "hm_psi",
    "if_sara",
    "im_nicola",
    "pf_dora",
    "pm_alex",
    "pm_santa",
]

class KokoroTextToSpeech:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "text": ("STRING", {}),  # Removed multiline and default to make it a parameter input
                "speaker": (AVAILABLE_SPEAKERS, {"default": "af_sarah"}),
            },
        }

    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("audio",)
    FUNCTION = "generate"
    CATEGORY = "kokoro"

    def __init__(self):
        self.kokoro = None
        logger.info("Initializing KokoroTextToSpeech class.")
        # Get the directory where this file is located
        self.node_dir = os.path.dirname(os.path.abspath(__file__))
        comfy_path = os.path.dirname(os.path.dirname(self.node_dir))
        models_path = os.path.join(comfy_path, "models", "Kokorotts")
        self.model_path = os.path.join(models_path, "kokoro-v1.0.onnx")
        self.voices_path = os.path.join(models_path, "voices-v1.0.bin")

    def _check_files_exist(self):
        """Check if required model and voice files exist"""
        if not os.path.exists(self.model_path) or not os.path.exists(self.voices_path):
            logger.error(
                f"ERROR: model or voice file not found. Please download them manually from "
                f"Model and Voices place them in the ComfyUI/models/Kokorotts folder. "
                f"model_path: {self.model_path}, voices_path: {self.voices_path}"
            )
            return False
        return True

    def _initialize_kokoro(self):
        """Initialize Kokoro TTS engine"""
        try:
            return Kokoro(model_path=self.model_path, voices_path=self.voices_path)
        except Exception as e:
            logger.error(f"ERROR: could not load kokoro-onnx in generate: {e}")
            return None

    def _create_audio(self, kokoro, text, speaker):
        """Generate audio from text"""
        try:
            return kokoro.create(text, voice=speaker, speed=1.0, lang="en-us")
        except Exception as e:
            logger.error(f"ERROR: could not generate speech using kokoro.create. Error: {e}")
            return None, None

    def generate(self, text, speaker):
        if not self._check_files_exist():
            return (None,)

        kokoro = self._initialize_kokoro()
        if not kokoro:
            return (None,)

        audio, sample_rate = self._create_audio(kokoro, text, speaker)
        if audio is None:
            logger.error("ERROR: the text-to-speech generation did not return audio. Make sure you have a valid text string.")
            return (None,)

        # Convert the numpy array to the format expected by comfy audio output
        audio_tensor = torch.from_numpy(audio).unsqueeze(0).unsqueeze(0).float()

        logger.info(f"Successfully generated audio. Audio shape: {audio_tensor.shape}. Audio length: {len(audio)}")
        return ({"waveform": audio_tensor, "sample_rate": sample_rate},)

    @classmethod
    def IS_CHANGED(cls, text, speaker):
        return hash((text, speaker))

NODE_CLASS_MAPPINGS = {
    "Kokoro TextToSpeech": KokoroTextToSpeech,
}
