# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictOrigin(DaraModel):
    def __init__(
        self,
        gmt_modified: str = None,
        identifier: str = None,
        name: str = None,
        origin_kind: str = None,
    ):
        # The modification time in ISO 8601 format, including the time zone. This is not the synchronization completion time and can be empty.
        self.gmt_modified = gmt_modified
        # The original business identifier of the origin, which is saved and returned as-is for newly detected objects without masking. The physical row ID is not returned.
        self.identifier = identifier
        # The original name of the origin, which is saved and returned as-is for newly detected objects without masking and displayed as plain text.
        self.name = name
        # The origin type of the independent or derived object, such as DIRECT_WEBHOOK or CONTACT_CALLBACK.
        self.origin_kind = origin_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.name is not None:
            result['name'] = self.name

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        return self

