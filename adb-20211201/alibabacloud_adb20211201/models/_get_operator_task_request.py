# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetOperatorTaskRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        include_data: bool = None,
        item_ids: str = None,
        task_id: str = None,
    ):
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        self.include_data = include_data
        self.item_ids = item_ids
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.include_data is not None:
            result['IncludeData'] = self.include_data

        if self.item_ids is not None:
            result['ItemIds'] = self.item_ids

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('IncludeData') is not None:
            self.include_data = m.get('IncludeData')

        if m.get('ItemIds') is not None:
            self.item_ids = m.get('ItemIds')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

