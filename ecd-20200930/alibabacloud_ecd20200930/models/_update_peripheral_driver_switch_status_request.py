# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdatePeripheralDriverSwitchStatusRequest(DaraModel):
    def __init__(
        self,
        driver_owner_type: str = None,
        status: str = None,
    ):
        # The driver ownership type for which to set the peripheral driver switch status.
        # 
        # This parameter is required.
        self.driver_owner_type = driver_owner_type
        # The peripheral driver switch status to set. Valid values:
        # - ENABLED: Enabled.
        # - DISABLED: Disabled.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.driver_owner_type is not None:
            result['DriverOwnerType'] = self.driver_owner_type

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DriverOwnerType') is not None:
            self.driver_owner_type = m.get('DriverOwnerType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

