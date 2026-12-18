def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    ans = []
    for row in image:
        temp = []
        for pixel in row:
            temp.append(pixel[0]*0.299+ pixel[1]*0.587+ pixel[2]*0.114)
        ans.append(temp)
    return ans