# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpSyncAssetsResponseBody(DaraModel):
    def __init__(
        self,
        accepted: bool = None,
        request_id: str = None,
    ):
        # Indicates whether the asset synchronization request is accepted. A value of true indicates that the synchronization request has been sent and the assets will be updated subsequently.
        self.accepted = accepted
        # The unique identifier of the request, which can be used to query call records.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accepted is not None:
            result['Accepted'] = self.accepted

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accepted') is not None:
            self.accepted = m.get('Accepted')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

