# Moss Soft Alpha
A custom ComfyUI node and workflow for generating soft alpha channel images with Moss. Images have continuous alpha transparency values from completely transparent, to translucent, to completely opaque.

![showcases](showcases.jpg)

Load the five showcase images included in this repo in some editor or viewer that supports transparency for closer looks. Their demo prompts are included in the example workflow, all of them were generated with seed 37, so you should be able to reproduce them exactly as shown here.

## Installation
Please download `soft_alpha_nodes.py` and place it in the ComfyUI/custom_nodes directory, then restart ComfyUI.
There are no requirements or other custom nodes needed. It is very simple subtraction and averaging of tensors in the code.

## Usage
Please use the provided example workflow, and see included notes.

## Method Explainer
We prompt Moss to generate an image with two side-by-side identical subjects, one against a white background, and one against a black background. Then we calculate alpha as the difference between white and black. Pixels with maximum difference are transparent, and identical pixels are opaque.

## License

It's MIT license I guess, the one that says do whatever you want and don't blame me. It is so simple that IP law really shouldn't apply.