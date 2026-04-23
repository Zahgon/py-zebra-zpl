import sys
from .printable import Printable

class InvalidElementError(Exception):
    pass

class Label:

    def __init__(self, width=100, length=100, dpi=203, print_speed=2, copies=1):
        self.width = width
        self.length = length
        self.dpi = dpi
        self.print_speed = print_speed
        self.copies = copies

        self.elements = []

    def add(self, element):
        pass

    def dump_contents(self, io=sys.stdout):
        # Start format
        pass

    def _check_element(self, element):
        pass
