# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTaskInstanceLogRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
        run_number: int = None,
    ):
        # The ID of the task instance. You can obtain the ID from the `PagingInfo.TaskInstances[].Id` parameter returned by the [ListTaskInstances](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTaskInstances) operation.
        # 
        # This parameter is required.
        self.id = id
        # The sequence number of the run to query. The value starts from `1`. You can call the [ListTaskInstances](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTaskInstances) operation by specifying the instance `Id` and obtain the sequence number from the `PagingInfo.TaskInstances[].RunNumber` parameter in the response. By default, the most recent run is queried.
        self.run_number = run_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.run_number is not None:
            result['RunNumber'] = self.run_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('RunNumber') is not None:
            self.run_number = m.get('RunNumber')

        return self

