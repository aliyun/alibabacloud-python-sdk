# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UninstallAegisRequest(DaraModel):
    def __init__(
        self,
        reason: str = None,
        uuids: str = None,
    ):
        # The reason for performing the current operation.
        self.reason = reason
        # The list of UUIDs of the client machines to uninstall. Separate multiple UUIDs with commas.
        # 
        # This parameter is required.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reason is not None:
            result['Reason'] = self.reason

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

