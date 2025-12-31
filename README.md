# Kokoro TextToSpeech Node for ComfyUI

A custom node for ComfyUI that provides Text-to-Speech capabilities using the Kokoro TTS engine.

![image](https://github.com/user-attachments/assets/825b2c91-adc2-45da-a515-12ae288386d1)
The basic TTS 

![image](https://github.com/user-attachments/assets/aab8476a-e0cb-4110-ab62-7e80b79dce0f)
TTS with LatentSync for Lipsync


https://github.com/user-attachments/assets/55a1cd18-ec8f-4127-8ee6-62c68e493b30

Example Result.

## Features

- High-quality text-to-speech synthesis
- Multiple voice options
- Support for multilingual text
- Easy integration with ComfyUI workflows

## Installation

1. Clone this repository into your ComfyUI custom nodes directory:
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/benjiyaya/ComfyUI-KokoroTTS
```

2. Download required model files:
   - Create a folder `Kokorotts` under ComfyUI/models
   - Go to https://huggingface.co/thewh1teagle/Kokoro/tree/main
   - Go to https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
   - Download the files  `kokoro-v1.0.onnx` and `voices-v1.0.bin`
   - Place both files in the `ComfyUI/models/Kokorotts` directory

3. Install required Python packages:
```bash
pip install -r requirements.txt

or

if you are using window protable version.

Go to 'ComfyUI_windows_portable' folder
 run the command : "python_embeded\python.exe -m pip install -r ComfyUI\custom_nodes\ComfyUI-KokoroTTS\requirements.txt"

```

## Available Voices

The following voices are available:
- af_heart
- af_alloy
- af_aoede
- af_bella
- af_jessica
- af_kore
- af_nicole
- af_nova
- af_river
- af_sarah
- af_sky
- am_adam
- am_echo
- am_eric
- am_fenrir
- am_liam
- am_michael
- am_onyx
- am_puck
- am_santa
- bf_alice
- bf_emma
- bf_isabella
- bf_lily
- bm_daniel
- bm_fable
- bm_george
- bm_lewis
- jf_alpha
- jf_gongitsune
- jf_nezumi
- jf_tebukuro
- jm_kumo
- zf_xiaobei
- zf_xiaoni
- zf_xiaoxiao
- zf_xiaoyi
- zm_yunjian
- zm_yunxi
- zm_yunxia
- zm_yunyang
- ef_dora
- em_alex
- em_santa
- ff_siwis
- hf_alpha
- hf_beta
- hm_omega
- hm_psi
- if_sara
- im_nicola
- pf_dora
- pm_alex
- pm_santa

## Usage

1. In ComfyUI, locate the "Kokoro TextToSpeech" node under the "kokoro" category
2. Connect the node to your workflow
3. Input your text and select a voice
4. The node will output an audio waveform that can be used with other audio nodes

### Input Parameters

- `text`: The text you want to convert to speech (supports multiline text)
- `speaker`: The voice to use for speech synthesis (default: af_sarah)

### Output

- `audio`: Audio data in the format expected by ComfyUI audio nodes

## Error Handling

The node includes comprehensive error handling for common issues:
- Missing model or voice files
- Invalid text input
- TTS generation failures

Error messages will be logged with detailed information to help troubleshoot any issues.

## License

kokoro-onnx: MIT
kokoro model: Apache 2.0

## Credits

- Kokoro TTS Engine: [Include credits for the original Kokoro TTS project]
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-BS_Kokoro-onnx https://github.com/Burgstall-labs/ComfyUI-BS_Kokoro-onnx
