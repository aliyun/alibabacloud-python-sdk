# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetInventoryExportTaskStatusRequest(DaraModel):
    def __init__(
        self,
        export_task_id: int = None,
    ):
        # The ID of the asynchronous export task, which is returned by AsyncExportInventoryKnowledge or AsyncExportInventoryAsset.
        # 
        # This parameter is required.
        self.export_task_id = export_task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.export_task_id is not None:
            result['ExportTaskId'] = self.export_task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExportTaskId') is not None:
            self.export_task_id = m.get('ExportTaskId')

        return self

