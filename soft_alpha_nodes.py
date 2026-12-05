import torch

def _extract_rgb(img: torch.Tensor) -> torch.Tensor:
    """We use this is to ignore any existing alpha on the inputs."""
    if img.shape[-1] < 3:
        raise ValueError(f"High and low input images must have at least 3 channels (expected RGB images), got {img.shape[-1]}")
    return img[..., :3]

def _compute_soft_alpha(high: torch.Tensor, low: torch.Tensor) -> torch.Tensor:
    """
    Compute alpha = 1.0 - (high((R+G+B)/3) - low((R+G+B)/3)), clamped to [0, 1].
    Means are taken over the RGB channels only.
    """
    high_rgb = _extract_rgb(high)
    low_rgb = _extract_rgb(low)

    # Spatial / batch dimensions must match
    if high_rgb.shape[:-1] != low_rgb.shape[:-1]:
        raise ValueError(
            f"High and low input images must have matching batch/height/width. They're identical images, or same-sized batches of identical images."
            f"Got high {tuple(high.shape)}, low {tuple(low.shape)}"
        )

    high_mean = high_rgb.mean(dim=-1, keepdim=True)
    low_mean = low_rgb.mean(dim=-1, keepdim=True)
    alpha = 1.0 - (high_mean - low_mean)
    return alpha.clamp(0.0, 1.0)

class SoftAlpha2:
    DESCRIPTION = "Take 2 RGB images, with a white background (high), and a black background (low), and compute alpha from the difference. The exact algorithim is Alpha = 1.0 - high((R+G+B)/3) - low((R+G+B)/3). RGB color is computed as the average of the two images. (This average color is fast but a bad idea, it should at least be the mean squared middle-point. Ideally you need a third image viewed against a neutral gray background for accurate color.)"
    CATEGORY = "image"
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    OUTPUT_TOOLTIPS = (
        "An RGBA image, with transparent or translucent background wherever the high and low images had different values."
    )
    FUNCTION = "soft_alpha"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "high": ("IMAGE",{"tooltip":"With a white background, otherwise the same RGB image as low."}),
                "low": ("IMAGE",{"tooltip":"With a black background, otherwise the same RGB image as high."}),
            }
        }

    def soft_alpha(self, high: torch.Tensor, low: torch.Tensor):
        high_rgb = _extract_rgb(high)
        low_rgb = _extract_rgb(low)

        if high_rgb.shape[:-1] != low_rgb.shape[:-1]:
            raise ValueError(
                f"High and low input images must have matching batch/height/width. They're identical images, or same-sized batches of identical images."
                f"Got high {tuple(high.shape)}, low {tuple(low.shape)}"
            )

        # Mean RGB
        rgb = (high_rgb + low_rgb) * 0.5
        alpha = _compute_soft_alpha(high, low)

        out = torch.cat([rgb, alpha], dim=-1)
        return (out,)

class SoftAlpha3:
    DESCRIPTION = "Take 3 RGB images, one as a color reference, one with a white background (high), and a black background (low), and compute alpha from the difference of high and low. The exact algorithim is Alpha = 1.0 - high((R+G+B)/3) - low((R+G+B)/3). RGB color is pulled per-pixel from the color image."
    CATEGORY = "image"
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    OUTPUT_TOOLTIPS = (
        "An RGBA image, with transparent or translucent background wherever the high and low images had different values, with each pixel's RGB color matching the color provided in the color input."
    )
    FUNCTION = "soft_alpha"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "high": ("IMAGE",{"tooltip":"With a white background, otherwise the same RGB image as low."}),
                "low": ("IMAGE",{"tooltip":"With a black background, otherwise the same RGB image as high."}),
                "color": ("IMAGE",{"tooltip":"With accurate color, otherwise the same RGB image as high and low."}),
            }
        }

    def soft_alpha(self, high: torch.Tensor, low: torch.Tensor, color: torch.Tensor):
        color_rgb = _extract_rgb(color)
        alpha = _compute_soft_alpha(high, low)

        if color_rgb.shape[:-1] != alpha.shape[:-1]:
            raise ValueError(
                f"Color, High, and Low images must have matching batch/height/width. They're identical images, or same-sized batches of identical images."
                f"Got color {tuple(color.shape)}, high/low spatial {tuple(alpha.shape[:-1])}"
            )

        out = torch.cat([color_rgb, alpha], dim=-1)
        return (out,)

# Registration (works for a single .py file placed directly in custom_nodes/)
NODE_CLASS_MAPPINGS = {
    "SoftAlpha2": SoftAlpha2,
    "SoftAlpha3": SoftAlpha3,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SoftAlpha2": "Soft Alpha 2",
    "SoftAlpha3": "Soft Alpha 3",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]