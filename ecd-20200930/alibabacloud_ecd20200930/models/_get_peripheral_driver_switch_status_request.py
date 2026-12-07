# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPeripheralDriverSwitchStatusRequest(DaraModel):
    def __init__(
        self,
        driver_owner_type: str = None,
    ):
        # The ownership type of the peripheral driver to query.
        # 
        # This parameter is required.
        self.driver_owner_type = driver_owner_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.driver_owner_type is not None:
            result['DriverOwnerType'] = self.driver_owner_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DriverOwnerType') is not None:
            self.driver_owner_type = m.get('DriverOwnerType')

        return self

