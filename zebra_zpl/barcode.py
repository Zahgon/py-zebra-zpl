import re
from .printable import Printable, InvalidAttributeError
from .barcode_types import barcode_types



class Barcode(Printable):

    def __init__(self, data, **kwargs):
        
        self.type = kwargs['type'] if 'type' in kwargs.keys() else 'C'
        self.width = 2
        self.height = 0
        self.ratio = 3.0
        # self.human_readable = 'Y'

        self._set_default_field_attributes()
        super().__init__(data, **kwargs)
        self._check_attributes()

    def _set_default_field_attributes(self):
        pass

    def _barcode_field(self):
        pass

    def to_zpl(self):
        pass

    def _check_attributes(self):
        pass
