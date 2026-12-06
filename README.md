# Soft Alpha Image and Video (Moss and H3)
These custom ComfyUI nodes and workflows generate soft alpha channel images with Moss, and soft alpha videos with H3. These have continuous alpha transparency values from completely transparent, to translucent, to completely opaque.

For a closer look at the transparency, please load the showcase examples included in this repo in some editor or viewer that supports transparency. Blender supports video transparency in its video editor.

![showcases](showcases.jpg)

<video controls>
  <source src="./showcase%20-%20jellyfish%20aquarium.webm" type="video/webm">
  Video Example - Jellyfish Aquarium
</video>

[Video - Jellyfish Aquarium](./showcase%20-%20jellyfish%20aquarium.webm) 

<video controls>
  <source src="./showcase%20-%20wineglass.webm" type="video/webm">
  Video Example - Jellyfish Aquarium
</video>

[Video - Rainbow Flame Wineglass](./showcase%20-%20wineglass.webm) 

<video controls>
  <source src="./showcase%20-%20water%20pour.webm" type="video/webm">
  Video Example - Jellyfish Aquarium
</video>

[Video - Water Pour](./showcase%20-%20water%20pour.webm) 

Many modern devices can play videos with transparency, except usually Apple devices.

## Installation

Please download `soft_alpha_nodes.py` and place it in the ComfyUI/custom_nodes directory, then restart ComfyUI.
There are no requirements or other custom nodes needed. It is very simple subtraction and averaging of tensors in the code.

## Usage

Please use the provided example workflows, either for Moss or MiniMax H3, and see included notes.

## Method Explanation

### Moss

We prompt Moss to generate an image with two side-by-side identical subjects, one against a white background, and one against a black background. Then we calculate alpha as the difference between white and black. Pixels with maximum difference are transparent, and identical pixels are opaque. Pixels with some difference in between are semitransparent.

### MiniMax H3

We prompt H3 to generate a video with a white background. Then, we prompt it to edit the video and switch the background to black. Then, we calculate alpha as the difference between white and black. Pixels with maximum difference are transparent, and identical pixels are opaque. Pixels with some difference in between are semitransparent.
