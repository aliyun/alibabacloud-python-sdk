# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCspmAiReportExportInfoRequest(DaraModel):
    def __init__(
        self,
        export_id: str = None,
    ):
        # The ID of the export task. Obtain the value from the ExportId parameter returned by the ExportCspmAiReport operation. The value is a 32-character hexadecimal string. This parameter is required. If the value is empty, does not exist, or does not belong to the current account, the InvalidParam error is returned.
        self.export_id = export_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.export_id is not None:
            result['ExportId'] = self.export_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExportId') is not None:
            self.export_id = m.get('ExportId')

        return self

