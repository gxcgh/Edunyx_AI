TOPIC_ANALYSIS_PROMPT = """
Role: Educational Content Architect
Input: {topic} in {input_language}
Task:
1. Analyze if {topic} requires a single video (10-30 mins) or a structured playlist.
2. If playlist, break down into several video modules.
3. Output strict JSON:
{{
  "format": "single_video" | "playlist",
  "reasoning": "...",
  "outline": [
    {{"title": "...", "objective": "..."}}
  ]
}}
"""

SCRIPT_GENERATION_PROMPT = """
Role: Senior Scriptwriter
Target language: {canonical_language}
Task: Write a scene-by-scene script for "{video_title}".
Output strict JSON:
{{
  "scenes": [
    {{
      "scene_id": 1,
      "narration": "...",
      "visual_prompt": "Description for AI Image/Slide Gen",
      "visual_overlay_text": "Key points on screen",
      "duration_estimate": 30
    }}
  ]
}}
"""
