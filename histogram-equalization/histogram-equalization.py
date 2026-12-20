import math
def histogram_equalize(image: list) -> list:
    """
    Returns the histogram-equalized grayscale image.
    """
    mydict = {}
    for i in range(len(image)):
        for j in range(len(image[0])):
            if image[i][j] not in mydict: mydict[image[i][j]]=1
            else: mydict[image[i][j]]+=1
    cdf = {}
    total_pixels = 0
    for i in mydict:
        total_pixels+=mydict[i]
        cdf[i] = total_pixels
    print(cdf)
    cdf_min = min(cdf.values())
    hist_equ = {}
    for v in cdf:
        if total_pixels == cdf_min: temp = 0
        else: temp = (cdf[v]-cdf_min)/(total_pixels - cdf_min)
        hist_equ[v] = round(temp*255)
    print(hist_equ)
    for i in range(len(image)):
        for j in range(len(image[0])):
            image[i][j] = hist_equ[image[i][j]]
    return image