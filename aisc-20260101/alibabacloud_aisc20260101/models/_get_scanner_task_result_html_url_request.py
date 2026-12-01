# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetScannerTaskResultHtmlUrlRequest(DaraModel):
    def __init__(
        self,
        scanner_task_id: str = None,
    ):
        # The unique identifier of the scan task. This is the TaskId returned by CreateTargetScanTask or the ScannerTaskId returned by ListScanTasksByTarget. If the task does not exist or belongs to another tenant, a 400 error is returned to avoid exposing whether the resource exists.
        # 
        # This parameter is required.
        self.scanner_task_id = scanner_task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scanner_task_id is not None:
            result['ScannerTaskId'] = self.scanner_task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ScannerTaskId') is not None:
            self.scanner_task_id = m.get('ScannerTaskId')

        return self

