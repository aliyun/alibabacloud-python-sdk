# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReportSyntheticFileUploadedResponseBody(DaraModel):
    def __init__(
        self,
        file_report_result: bool = None,
        request_id: str = None,
    ):
        # The report result of the site monitoring CA certificate file. A value of `true` indicates that the uploaded file passed the check and was transferred and registered. A value of `false` indicates that the file check, transfer, or registration failed.
        self.file_report_result = file_report_result
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_report_result is not None:
            result['FileReportResult'] = self.file_report_result

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileReportResult') is not None:
            self.file_report_result = m.get('FileReportResult')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

