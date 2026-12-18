# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteDiskPoolResponseBody(DaraModel):
    def __init__(
        self,
        disk_count: int = None,
        request_id: str = None,
    ):
        # The number of cloud disks in the DiskPool. If the value is greater than 0, the DiskPool cannot be released.
        self.disk_count = disk_count
        # The request ID. This ID is returned regardless of whether the API call is successful.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_count is not None:
            result['DiskCount'] = self.disk_count

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskCount') is not None:
            self.disk_count = m.get('DiskCount')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

