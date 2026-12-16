# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RerunWorkflowInstancesResponseBody(DaraModel):
    def __init__(
        self,
        operation_id: str = None,
        request_id: str = None,
    ):
        # The ID of the asynchronous rerun operation. Pass this ID as the `OperationId` parameter to [GetRerunWorkflowInstancesResult](https://api.aliyun.com/document/dataworks-public/2024-05-18/GetRerunWorkflowInstancesResult) to query the rerun result.
        self.operation_id = operation_id
        # The ID of the request. You can use the ID to locate logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

