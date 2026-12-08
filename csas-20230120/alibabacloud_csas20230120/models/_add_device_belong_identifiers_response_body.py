# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AddDeviceBelongIdentifiersResponseBody(DaraModel):
    def __init__(
        self,
        identifier_ids: List[str] = None,
        request_id: str = None,
    ):
        # The IDs of the records actually added in the current batch, returned in the input order of the added items. Skipped duplicates are not included in the array. An empty list is returned if no records are added in the current batch.
        self.identifier_ids = identifier_ids
        # The request ID, which can be used to trace the call.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identifier_ids is not None:
            result['IdentifierIds'] = self.identifier_ids

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentifierIds') is not None:
            self.identifier_ids = m.get('IdentifierIds')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

