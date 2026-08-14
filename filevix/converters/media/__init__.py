# Filevix
# Private File Conversion Workshop
#
# Copyright © 2026 Jay Kshirsagar
# Developed by Jay Kshirsagar
# https://github.com/jackheretoday

import os
import logging
from typing import Callable, Tuple
from filevix.queue.job import Job
from filevix.core.memory_mgr import memory_mgr
from filevix.core.temp_mgr import temp_mgr

from pydub import AudioSegment

logger = logging.getLogger(__name__)

def handle_media_conversion(job: Job, progress_cb: Callable) -> Tuple[bool, str]:
    action = job.target_action
    input_path = job.input_paths[0] if job.input_paths else ""
    
    try:
        progress_cb(job.id, 10.0)
        
        if action in ["Convert to MP4", "Convert to MOV", "Convert to AVI"]:
            import subprocess
            ext = os.path.splitext(job.output_path)[1].lower()
            if ext == ".avi":
                cmd = ["ffmpeg", "-y", "-i", input_path, "-c:v", "mpeg4", "-c:a", "libmp3lame", job.output_path]
            else:
                # MP4 and MOV
                cmd = ["ffmpeg", "-y", "-i", input_path, "-c:v", "libx264", "-c:a", "aac", job.output_path]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
        elif action == "Make a GIF":
            import subprocess
            # Optimize GIF creation with scale and framerate
            cmd = ["ffmpeg", "-y", "-i", input_path, "-vf", "fps=10,scale=720:-1:flags=lanczos", job.output_path]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
        elif action == "Extract audio":
            import subprocess
            cmd = ["ffmpeg", "-y", "-i", input_path, "-vn", "-c:a", "libmp3lame", "-q:a", "2", job.output_path]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
        progress_cb(job.id, 100.0)
        memory_mgr.cleanup()
        return True, job.output_path
        
    except Exception as e:
        logger.error(f"Media conversion failed: {e}")
        return False, str(e)
