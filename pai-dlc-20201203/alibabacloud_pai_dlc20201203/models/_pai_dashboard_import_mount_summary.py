# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class PaiDashboardImportMountSummary(DaraModel):
    def __init__(
        self,
        count: int = None,
        status: str = None,
        types: List[str] = None,
    ):
        # The number of read-only mounts.
        self.count = count
        # The publish status of the import configuration.
        self.status = status
        # The types of mounted datasets.
        self.types = types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.status is not None:
            result['Status'] = self.status

        if self.types is not None:
            result['Types'] = self.types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Types') is not None:
            self.types = m.get('Types')

        return self

