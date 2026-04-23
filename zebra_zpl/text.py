import re
from .printable import Printable

class Text(Printable):

    def __init__(self, data, **kwargs):
        
        self.font_type = 0
        self.font_size = 12
        self.max_lines = 1
        self.line_spacing = 0
        self.hanging_indent = 0

        super().__init__(data, **kwargs)

        self._check_attributes()

    def to_zpl(self):
        pass

    def _check_attributes(self):
        pass
