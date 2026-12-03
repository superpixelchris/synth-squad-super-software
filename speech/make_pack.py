# Builds the offline speech pack: Whisper base.en (quantized) + the transformers.js runtime, in one file.
import json, struct, sys, os
# Inputs (not in git, ~98 MB of third-party files; kept in the backup zip): speech/model/ holding transformers.min.js,
# ort-wasm-simd-threaded.jsep.wasm and models/whisper-base.en/ (Xenova/whisper-base.en on Hugging Face).   Usage: python3 speech/make_pack.py out.sspk
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model')
files = [('transformers.min.js', f'{W}/transformers.min.js'), ('ort-wasm-simd-threaded.jsep.wasm', f'{W}/ort-wasm-simd-threaded.jsep.wasm')]
for f in ['config.json', 'generation_config.json', 'preprocessor_config.json', 'tokenizer.json', 'tokenizer_config.json', 'onnx/encoder_model_quantized.onnx', 'onnx/decoder_model_merged_quantized.onnx']:
    files.append((f, f'{W}/models/whisper-base.en/{f}'))
blobs = [open(p, 'rb').read() for _, p in files]
head = json.dumps({'app': 'synth-squad-speech-pack', 'version': 1, 'model': 'whisper-base.en (q8)', 'runtime': 'transformers.js 3.0.0',
                   'files': [{'name': n, 'size': len(b)} for (n, _), b in zip(files, blobs)]}).encode()
out = sys.argv[1]
with open(out, 'wb') as o:
    o.write(b'SSPK'); o.write(struct.pack('<I', len(head))); o.write(head)
    for b in blobs: o.write(b)
print(out, os.path.getsize(out))
