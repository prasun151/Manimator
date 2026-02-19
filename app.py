import streamlit as st
import os
import re
import subprocess
import tempfile
import google.generativeai as genai

# --- Configuration & Setup ---
st.set_page_config(page_title="Manimator", page_icon="🎬", layout="wide")

st.title("🎬 Manimator: Concept to Animation")

# Check for Manim installation
try:
    subprocess.run(["manim", "--version"], capture_output=True, check=True)
except FileNotFoundError:
    st.error("⚠️ Manim is not installed or not in PATH! Please install it to render animations.")
except subprocess.CalledProcessError:
    st.error("⚠️ Manim installation seems broken. Please check your installation.")

# Sidebar for API Keys
with st.sidebar:
    st.header("🔑 API Configuration")
    
    gemini_key = st.text_input("Gemini API Key", type="password", help="Get it from Google AI Studio")
    
    if gemini_key:
        os.environ["GOOGLE_API_KEY"] = gemini_key

    st.info("Note: You need local system dependencies installed for Manim (FFmpeg, LaTeX, etc.) to render videos.")

# --- Helper Functions ---

def generate_manim_code(query, api_key):
    """Generates Manim Python code using Gemini."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash') # Using a capable model

        prompt = f"""
        You are an expert mathematical animator and Python developer specializing in Manim (Community Edition) v0.17.0+.
        Your goal is to write a Python script that uses the Manim library to create an educational animation for the user's request.

        **User Request:** {query}

        **Visual Style & Polish:**

        1.  **Professional Palette:** Use colors like `TEAL`, `BLUE`, `GOLD`, `MAROON` instead of default bright red/green.

        2.  **Layout:** Use `VGroup` to organize elements. Use methods like `.arrange()`, `.next_to()`, and `.align_to()` to keep the screen clean and balanced.

        3.  **Typography:** Use `Text` for headers/labels and `MathTex` for ALL equations/variables.

        

                **Visual Safety (CRITICAL - NO OVERLAPS):**

        

                1.  **GOLDEN RULE FOR VISUAL CLEANLINESS:** Always ensure the screen is clear of old, irrelevant Mobjects (especially Text/Tex) before animating new ones in the same general area. Never let Mobjects overlap unless intentionally designed for a specific visual effect (which is rare).

        

                2.  **Clean the Slate:** You MUST `FadeOut` or `Uncreate` Mobjects that are no longer needed. Use `self.play(FadeOut(some_mobject, another_mobject))` or `self.play(*[FadeOut(mob) for mob in some_group])`.

        

                3.  **Section Transitions:** Use `self.clear()` between major distinct conceptual sections to guarantee a fresh screen.

        

                4.  **Updates/Transformations:** When updating text or changing an object's content, prefer `Transform(old_mob, new_mob)` over `FadeOut` then `FadeIn` for smoother transitions and less clutter.

        

                5.  **Positioning:** Always meticulously check coordinates. If placing text at `UP`, ensure the previous text at `UP` has been explicitly removed or transformed. Do not rely on implicit removal.

        

        **Strict Coding Guidelines (Technical Constraints):**        1.  **Imports:** ALWAYS use `from manim import *`.
        2.  **Class Structure:** Define exactly one class inheriting from `Scene` (e.g., `class GenScene(Scene):`).
        3.  **Plotting:**
            *   Use `axes.plot(lambda x: ...)` to plot functions. DO NOT use `get_graph`.
            *   Example: `graph = axes.plot(lambda x: np.sin(x), color=BLUE)`
        4.  **Geometry:**
            *   Use `VMobject().set_points_as_corners([...])` for connected line segments if `Polyline` is problematic.
            *   Use standard shapes: `Circle()`, `Square()`, `Rectangle()`, `Line()`, `Arrow()`.
        5.  **Text/Math:**
            *   Use `Text("Hello")` for plain text.
            *   Use `MathTex(r"a^2 + b^2 = c^2")` for equations. (Note: `Tex` is also fine, but `MathTex` is standard for math).
        6.  **Updater Functions (Advanced):**
            *   If using updaters (e.g., `always_redraw`), ensure the lambda is clean and doesn't reference variables that might be garbage collected unexpectedly.
            *   Prefer `ValueTracker` for animating values.
        7.  **Code Quality:**
            *   The code MUST be complete and runnable.
            *   Do NOT require external assets (images, sounds).
            *   Keep the animation flow logical: Setup -> Action -> Conclusion.
            *   Center the main content.
        
        **Output Format:**
        Return ONLY the raw Python code. Do not include markdown formatting (no ```python or ```). Do not include explanations.
        """
        
        response = model.generate_content(prompt)
        code = response.text
        
        # Clean up markdown formatting
        match = re.search(r"```(?:python)?\n?(.*?)```", code, re.DOTALL)
        if match:
            code = match.group(1)
            
        return code.strip()
    except Exception as e:
        st.error(f"Gemini Generation Error: {e}")
        return None

def fix_manim_code(code, error_log, api_key):
    """Asks Gemini to fix the Manim code based on the error log."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')

        prompt = f"""
        You are an expert Manim developer. The following Manim code failed to render.
        
        **Broken Code:**
        ```python
        {code}
        ```
        
        **Error Log:**
        ```text
        {error_log}
        ```
        
        **Task:**
        Fix the code to resolve the error. Ensure you:
        1. Keep the same animation logic but fix the syntax/method causing the error.
        2. Use `axes.plot` instead of `get_graph` if that's the issue.
        3. Avoid `Polyline` if that's the issue.
        4. Ensure imports are correct (`from manim import *`).
        
        **Output:**
        Return ONLY the fixed Python code. No markdown, no explanations.
        """
        
        response = model.generate_content(prompt)
        fixed_code = response.text
        
        match = re.search(r"```(?:python)?\n?(.*?)```", fixed_code, re.DOTALL)
        if match:
            fixed_code = match.group(1)
            
        return fixed_code.strip()
    except Exception as e:
        return None

def render_manim_code(code):
    """Saves code to file and runs Manim. Returns (video_bytes, error_message)."""
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "generated_scene.py")
        media_dir = os.path.join(temp_dir, "media")
        
        with open(file_path, "w") as f:
            f.write(code)

        # Extract scene class name
        scene_match = re.search(r"class\s+(\w+)\s*\(.*Scene.*\):", code)
        scene_name = scene_match.group(1) if scene_match else "GenScene"

        cmd = ["manim", "-ql", "--media_dir", media_dir, file_path, scene_name]

        process = subprocess.run(cmd, capture_output=True, text=True)

        if process.returncode != 0:
            return None, process.stderr

        # Find the generated video file
        video_path = None
        try:
            for root, dirs, files in os.walk(media_dir):
                for file in files:
                    if file.endswith(".mp4"):
                        video_path = os.path.join(root, file)
                        break # Found it!
                if video_path:
                    break
        except Exception as e:
            return None, f"Error searching for video file: {e}"

        if video_path and os.path.exists(video_path):
            with open(video_path, "rb") as f:
                video_bytes = f.read()
            return video_bytes, None
        else:
            return None, f"Render finished but video file not found. Expected scene: {scene_name}"

# --- Main UI Logic ---

query = st.text_input("What concept do you want to visualize?", placeholder="e.g., The Pythagorean Theorem visual proof")

if st.button("Generate Animation"):
    if not query:
        st.warning("Please enter a query.")
    elif not os.environ.get("GOOGLE_API_KEY"):
        st.error("Please provide your Gemini API Key in the sidebar.")
    else:
        api_key = os.environ["GOOGLE_API_KEY"]
        
        # 1. Generate Initial Code
        with st.status("🤖 Generating Manim Code...") as status:
            code = generate_manim_code(query, api_key)
            if code:
                status.update(label="Initial Code Generated", state="running")
            else:
                status.update(label="Generation Failed", state="error")
                st.stop()

        # 2. Render Loop with Auto-Fix
        max_retries = 2
        attempt = 0
        success = False
        video_bytes = None
        current_code = code

        progress_bar = st.progress(0, text="Rendering...")

        while attempt <= max_retries and not success:
            progress_text = f"Rendering Attempt {attempt + 1}/{max_retries + 1}..."
            progress_bar.progress((attempt + 1) / (max_retries + 2), text=progress_text)
            
            video_bytes, error = render_manim_code(current_code)
            
            if video_bytes:
                success = True
                progress_bar.progress(1.0, text="Rendering Complete!")
            else:
                if attempt < max_retries:
                    st.warning(f"Attempt {attempt + 1} failed. Fixing code...")
                    with st.expander(f"Error Log (Attempt {attempt + 1})"):
                        st.code(error)
                    
                    fixed_code = fix_manim_code(current_code, error, api_key)
                    if fixed_code:
                        current_code = fixed_code
                        st.info("Applying fix...")
                    else:
                        st.error("Failed to generate a fix.")
                        break
                else:
                    st.error("All render attempts failed.")
                    with st.expander("Final Error Log"):
                        st.code(error)
            
            attempt += 1

        if success and video_bytes:
            st.success("Animation Rendered Successfully!")
            
            st.video(video_bytes)
            
            st.download_button(
                label="Download Video",
                data=video_bytes,
                file_name="manim_animation.mp4",
                mime="video/mp4"
            )