# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAvailableRegionsForSyntheticsResponseBody(DaraModel):
    def __init__(
        self,
        regions: List[str] = None,
        request_id: str = None,
    ):
        # The list of regions supported by synthetic monitoring. If `relatedService` is specified, the regions supported by both synthetic monitoring and all specified services are returned. The list may be empty.
        self.regions = regions
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.regions is not None:
            result['regions'] = self.regions

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('regions') is not None:
            self.regions = m.get('regions')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

