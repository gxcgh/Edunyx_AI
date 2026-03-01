from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
import os

class VideoComposer:
    def compose_scene(self, visual_path: str, audio_path: str, output_path: str):
        audio = AudioFileClip(audio_path)
        clip = ImageClip(visual_path).set_duration(audio.duration)
        clip = clip.set_audio(audio)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        clip.write_videofile(output_path, fps=24, codec="libx264")
        return output_path

    def concatenate_scenes(self, scene_paths: list, output_path: str):
        clips = [VideoFileClip(p) for p in scene_paths]
        final_clip = concatenate_videoclips(clips)
        final_clip.write_videofile(output_path, fps=24, codec="libx264")
        return output_path

video_composer = VideoComposer()
