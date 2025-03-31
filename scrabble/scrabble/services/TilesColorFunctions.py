def color_warm(m):
    """ This function returns a color based on the multiplier of the letter.
    
    :param m: The multiplier
    :type m: int
    :return: The color
    :rtype: tuple
    """
    if m < 2:
        m = 2
    g = int((m - 2) / (m - 2 + 1) * 255)
    return 255, g, 0
                        
def color_cold(m):
    """ This function returns a color based on the multiplier of the word.
    
    :param m: The multiplier
    :type m: int
    :return: The color
    :rtype: tuple
    """
    if m < 2:
        m = 2
    g = int((m - 2) / (m - 2 + 1) * 255)
    return 0, g, 255 


def mix_colors(color1, color2):
    """ This function mixes two colors.
    
    :param color1: The first color
    :type color1: tuple
    :param color2: The second color
    :type color2: tuple
    :return: The mixed color
    :rtype: tuple
    """
    r1, g1, b1 = color1
    r2, g2, b2 = color2
    return (r1 + r2) // 2, (g1 + g2) // 2,  (b1 + b2) // 2

def get_tile_color(mult_letter=None, mult_word=None):
    """ This function returns the color of the tile based on the multipliers.
    
    :param mult_letter: The letter multiplier
    :type mult_letter: int
    :param mult_word: The word multiplier
    :type mult_word: int
    :return: The color
    :rtype: tuple
    """
    color = None
    
    # ignore mult 1
    mult_letter = mult_letter if mult_letter != 1 else None
    mult_word = mult_word if mult_word != 1 else None
    
    if mult_letter and mult_word: # both multipliers
        color = mix_colors(color_warm(mult_letter), color_cold(mult_word))
    elif mult_letter: # only letter multiplier
        color = color_warm(mult_letter)
    elif mult_word: # only word multiplier
        color = color_cold(mult_word)
    else:
        color = 255, 255, 255
    return color[0] / 255 * 65535, color[1] / 255 * 65535, color[2] / 255 * 65535