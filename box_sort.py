# Author: Samuel Baird
# Assignment 5a
# GitHub username: OSU_S13BAIRD
# Date: 10/27/2025
# Description: Box class with volume calculation and box_sort function using insertion sort

class Box:
    """A class representing a box with length, width, and height."""
    
    def __init__(self, length, width, height):
        """Initialize a Box with length, width, and height."""
        self._length = length
        self._width = width
        self._height = height
    
    def volume(self):
        """Return the volume of the Box."""
        return self._length * self._width * self._height
    
    def get_length(self):
        """Return the length of the Box."""
        return self._length
    
    def get_width(self):
        """Return the width of the Box."""
        return self._width
    
    def get_height(self):
        """Return the height of the Box."""
        return self._height


def box_sort(box_list):
    """
    Sort a list of Box objects from greatest volume to least volume
    using insertion sort. Sorts the list in place.
    
    Args:
        box_list: A list of Box objects to be sorted
    """
    for i in range(1, len(box_list)):
        current_box = box_list[i]
        current_volume = current_box.volume()
        j = i - 1
        
        # Move boxes with smaller volumes to the right
        while j >= 0 and box_list[j].volume() < current_volume:
            box_list[j + 1] = box_list[j]
            j -= 1
        
        box_list[j + 1] = current_box
