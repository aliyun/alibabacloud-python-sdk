# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExportCspmAiReportRequest(DaraModel):
    def __init__(
        self,
        force: bool = None,
        idempotent_key: str = None,
        report_id: str = None,
    ):
        # Specifies whether to forcibly re-export the report. Default value: `false`.
        self.force = force
        # The idempotency key.
        self.idempotent_key = idempotent_key
        # The task ID of the CSPM AI report.
        # 
        # This parameter is required.
        self.report_id = report_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force is not None:
            result['Force'] = self.force

        if self.idempotent_key is not None:
            result['IdempotentKey'] = self.idempotent_key

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('IdempotentKey') is not None:
            self.idempotent_key = m.get('IdempotentKey')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        return self

