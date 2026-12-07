# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsTraceQueryByMsgKeyResponseBody(DaraModel):
    def __init__(
        self,
        query_id: str = None,
        request_id: str = None,
    ):
        # The ID of the query task. You must call the [OnsTraceGetResult](https://help.aliyun.com/document_detail/59832.html) operation with this task ID to obtain the detailed results.
        self.query_id = query_id
        # The ID of the request. This is a common parameter. Each request has a unique ID that you can use to troubleshoot and locate issues.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

