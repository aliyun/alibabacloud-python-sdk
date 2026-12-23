# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyNisTrafficAnalyzerDataMappingResponseBody(DaraModel):
    def __init__(
        self,
        mapping_id: str = None,
        request_id: str = None,
    ):
        # The ID of the data source mapping involved in this operation.
        self.mapping_id = mapping_id
        # The ID of the request. You can use the ID to troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mapping_id is not None:
            result['MappingId'] = self.mapping_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MappingId') is not None:
            self.mapping_id = m.get('MappingId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

