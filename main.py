import os

ENTRY = """TEMPLATE:"[REF] {CHARACTER},Pixar-style 3D,soft warm lighting,9:16,{ACTION},slow push-in;no text/extra limbs/style shift"
TOOLS:FLUX stills seed4242>Kling image-to-video seed4242 5s/24fps/motion3/10>ElevenLabs voice>Suno piano>CapCut.
WORKFLOW:1 character sheet(front/side/expressions)>hero ref 2 still/scene from ref+seed 3 animate still only 4 voice/SFX/music 5 QC vs sheet,redo drift.
CHARACTER LOCK:sheet+fixed seed4242+reference image every scene+verbatim"small orange tabby,big green eyes,blue knitted scarf".
SOUND LOCK:one voice ID/character,never regenerated;Milo=same warm meow sample;soft-rain bed -18dB across cuts;gentle piano 70bpm,one motif,swell S2,resolve S3,duck under meow.
QUALITY LOCK:1080x1920,24fps,one style,motion3/10,smooth camera.
MILO(template+):S1 walks alone,gentle rain,unlit lantern. S2 lantern warm gold,rain turns sparkles. S3 friends under one big umbrella,shared light.
CARRY:locked blocks unchanged;last frame N=first-frame ref N+1;only {ACTION} changes.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
