def generate_scene_prompt(scene_id, duration, characters, setting, camera_action, dialogue=None, speaker=None):
    """
    Tạo câu lệnh (Prompt) có cấu trúc chuẩn hóa cho Google Flow (Nano Banana 2.1 & Veo 3.1).
    """
    char_str = ", ".join(characters) if characters else "None"
    
    if dialogue and speaker:
        audio_block = (
            f"No background music. Single clear voice ({speaker}) "
            f"speaking English at an A1-A2 pace: \"{dialogue}\""
        )
    else:
        audio_block = "Soft ambient environment sound. No dialogue, no text on screen."

    prompt = f"""=== SCENE {scene_id:02d} ===
Duration: {duration} seconds
Aspect Ratio: 16:9
Characters: {char_str}

Setting:
{setting}

Action & Camera:
{camera_action}

Audio & Dialogue:
{audio_block}
"""
    return prompt


if __name__ == "__main__":
    # Ví dụ khởi tạo câu lệnh cho Phân cảnh 01 (Cảnh chuyển tiếp) và Phân cảnh 02 (Cảnh thoại)
    scene_01 = generate_scene_prompt(
        scene_id=1,
        duration=8,
        characters=[],
        setting="Snowy small-town street in Clifton Forge at twilight, warm golden streetlights, gentle snowfall.",
        camera_action="Slow cinematic pan shot moving smoothly down the quiet winter street. No people visible."
    )

    scene_02 = generate_scene_prompt(
        scene_id=2,
        duration=8,
        characters=["@Sapphire", "@Emma"],
        setting="Cozy dormitory room in New Jersey during winter, soft neutral-white indoor daylight.",
        camera_action="Static medium shot. @Sapphire looks worriedly at a laptop screen while @Emma smiles reassuringly.",
        dialogue="A ticket home to Virginia costs almost two hundred fifty dollars.",
        speaker="@Sapphire"
    )

    print(scene_01)
    print(scene_02)
