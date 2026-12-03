# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetLocationInfoRequest(DaraModel):
    def __init__(
        self,
        location_info: str = None,
        serial_number: str = None,
    ):
        # The location remark set for the terminal.
        self.location_info = location_info
        # The serial number of the hardware terminal for which to set the location remark.
        self.serial_number = serial_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.location_info is not None:
            result['LocationInfo'] = self.location_info

        if self.serial_number is not None:
            result['SerialNumber'] = self.serial_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LocationInfo') is not None:
            self.location_info = m.get('LocationInfo')

        if m.get('SerialNumber') is not None:
            self.serial_number = m.get('SerialNumber')

        return self

