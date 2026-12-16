# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSnapshotRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
    ):
        # The unique ID of the snapshot. You can obtain this ID from the Snapshots[].Id field returned by the ListSnapshots operation when you specify the Namespace, ObjectId, and Type parameters.
        # 
        # This parameter is required.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        return self

