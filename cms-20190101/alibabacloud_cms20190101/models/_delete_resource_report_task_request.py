# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteResourceReportTaskRequest(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        report_task_uuid: str = None,
    ):
        self.region_id = region_id
        # The UUID of the resource report task to delete.
        # 
        # This parameter is required.
        self.report_task_uuid = report_task_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.report_task_uuid is not None:
            result['ReportTaskUuid'] = self.report_task_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReportTaskUuid') is not None:
            self.report_task_uuid = m.get('ReportTaskUuid')

        return self

