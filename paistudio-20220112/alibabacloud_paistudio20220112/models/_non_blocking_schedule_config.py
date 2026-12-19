# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class NonBlockingScheduleConfig(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        enabled_by: str = None,
    ):
        self.enabled = enabled
        self.enabled_by = enabled_by

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.enabled_by is not None:
            result['EnabledBy'] = self.enabled_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('EnabledBy') is not None:
            self.enabled_by = m.get('EnabledBy')

        return self

