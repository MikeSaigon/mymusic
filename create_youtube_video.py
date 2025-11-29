import os
import subprocess
from PIL import Image, ImageDraw, ImageFont
import glob

def create_video():
    # Configuration
    audio_dir = "wave-files"
    image_dir = "images"
    output_filename = "Full_Christmas_Album.mov"
    font_path = "/System/Library/Fonts/Supplemental/Georgia.ttf"
    
    # Use all available images in the images folder, rotating them for each song.
    image_files = [f for f in sorted(glob.glob(os.path.join(image_dir, "*"))) if not f.lower().endswith('.ds_store')]
    if not image_files:
        print("No images found in the images folder.")
        return
    # Ensure images are landscape; rotate if needed.
    def ensure_landscape(path):
        try:
            from PIL import ImageOps
            with Image.open(path) as im:
                # Apply EXIF orientation if present
                im = ImageOps.exif_transpose(im)
                if im.height > im.width:
                    # Rotate 90 degrees to make landscape
                    im = im.rotate(90, expand=True)
                im.save(path)
        except Exception as e:
            print(f"Error processing image {path}: {e}")
    for img_path in image_files:
        ensure_landscape(img_path)
    
    # Process each song using rotating images
    # img_path will be selected from image_files based on song index.


    # Get files
    mp3_files = sorted(glob.glob(os.path.join(audio_dir, "*.mp3")))
    
    if not mp3_files:
        print("No MP3 files found.")
        return

    print(f"Found {len(mp3_files)} songs.")

    temp_segments = []
    
    # Process each song
    for i, mp3_file in enumerate(mp3_files):
        song_filename = os.path.basename(mp3_file).replace(".mp3", "")
        song_title = song_filename.replace("_", " ")
        if "White Christmas 1" in song_filename:
             song_title = "White Christmas"
        
        # Select image from the rotating image list
        img_path = image_files[i % len(image_files)]

        # Ensure the image exists (should already be validated)
        if not os.path.exists(img_path):
            print(f"Warning: Image {img_path} not found, using default.")
            img_path = os.path.join(image_dir, "cover_art_main.png")

        # img_path is now set for processing
        
        print(f"Processing: {song_title} with {img_path}")
        
        # Create image with text
        try:
            img = Image.open(img_path).convert("RGBA")
            # Resize to 1920x1080 (cover) to speed up processing
            target_size = (1920, 1080)
            img.thumbnail(target_size, Image.Resampling.LANCZOS)
            
            # Create a new background with black padding if needed
            new_img = Image.new("RGBA", target_size, (0, 0, 0, 255))
            left = (target_size[0] - img.width) // 2
            top = (target_size[1] - img.height) // 2
            new_img.paste(img, (left, top))
            img = new_img
            
        except Exception as e:
            print(f"Error opening image {img_path}: {e}")
            continue

        width, height = img.size
        draw = ImageDraw.Draw(img)
        
        # Fonts
        try:
            title_font = ImageFont.truetype(font_path, 80)
            subtitle_font = ImageFont.truetype(font_path, 40)
        except IOError:
            print("Font not found, using default.")
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()

        # Text Content
        title_text = song_title
        subtitle_text = "Performed by classical guitarist Mike Emblem"
        
        # Calculate text position (centered)
        # Title
        bbox = draw.textbbox((0, 0), title_text, font=title_font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x_title = (width - text_width) / 2
        y_title = (height / 2) - text_height - 20
        
        # Subtitle
        bbox_sub = draw.textbbox((0, 0), subtitle_text, font=subtitle_font)
        sub_width = bbox_sub[2] - bbox_sub[0]
        x_sub = (width - sub_width) / 2
        y_sub = (height / 2) + 20
        
        # Draw Shadow/Outline for readability
        shadow_offset = 3
        draw.text((x_title + shadow_offset, y_title + shadow_offset), title_text, font=title_font, fill="black")
        draw.text((x_sub + shadow_offset, y_sub + shadow_offset), subtitle_text, font=subtitle_font, fill="black")
        
        # Draw Text
        draw.text((x_title, y_title), title_text, font=title_font, fill="white")
        draw.text((x_sub, y_sub), subtitle_text, font=subtitle_font, fill="white")
        
        # Save temp frame
        temp_img_path = f"temp_frame_{i}.png"
        img.save(temp_img_path)
        
        # Create video segment
        temp_segment_path = f"temp_segment_{i}.mp4"
        # ffmpeg -loop 1 -i img -i audio -c:v libx264 -tune stillimage -c:a copy -shortest out.mp4
        # Added -vf scale to ensure even dimensions for yuv420p
        cmd = [
            "ffmpeg",
            "-loop", "1",
            "-i", temp_img_path,
            "-i", mp3_file,
            "-c:v", "libx264",
            "-tune", "stillimage",
            "-c:a", "aac",
            "-b:a", "192k",
            "-pix_fmt", "yuv420p",
            "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", 
            "-shortest",
            "-y",
            temp_segment_path
        ]
        
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            temp_segments.append(temp_segment_path)
            print(f"Created segment: {temp_segment_path}")
        except subprocess.CalledProcessError as e:
            print(f"Error creating segment for {song_title}: {e}")
            
        # Clean up temp image
        if os.path.exists(temp_img_path):
            os.remove(temp_img_path)

    # Concatenate segments
    if temp_segments:
        with open("file_list.txt", "w") as f:
            for segment in temp_segments:
                f.write(f"file '{segment}'\n")
        
        print("Concatenating all segments...")
        concat_cmd = [
            "ffmpeg",
            "-f", "concat",
            "-safe", "0",
            "-i", "file_list.txt",
            "-c", "copy",
            "-y",
            output_filename
        ]
        
        try:
            subprocess.run(concat_cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Successfully created: {output_filename}")
        except subprocess.CalledProcessError as e:
            print(f"Error concatenating: {e}")
            
        # Clean up temp segments and list
        for segment in temp_segments:
            if os.path.exists(segment):
                os.remove(segment)
        if os.path.exists("file_list.txt"):
            os.remove("file_list.txt")

if __name__ == "__main__":
    create_video()
