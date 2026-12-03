
def calculate_focal_length(known_distance, known_width, pixel_width):
    return (pixel_width * known_distance) / known_width


def estimate_distance(known_width, focal_length, pixel_width):
    if pixel_width <= 0:
        return None

    return (known_width * focal_length) / pixel_width
