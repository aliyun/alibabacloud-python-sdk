# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDataQualityScanRunResponseBody(DaraModel):
    def __init__(
        self,
        id: int = None,
        request_id: str = None,
    ):
        # The ID of the run record for this data quality monitoring task. You can use this ID to query the [run details](https://api.aliyun.com/document/dataworks-public/2024-05-18/GetDataQualityScanRun) and [run logs](https://api.aliyun.com/document/dataworks-public/2024-05-18/GetDataQualityScanRunLog).
        self.id = id
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

