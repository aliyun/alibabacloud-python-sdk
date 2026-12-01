# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class GetScannerTaskResultHtmlUrlResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetScannerTaskResultHtmlUrlResponseBodyData = None,
        request_id: str = None,
    ):
        # The query result, which contains the temporary download URL for the HTML result report.
        self.data = data
        # The request ID, which is used for troubleshooting and log tracing.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetScannerTaskResultHtmlUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetScannerTaskResultHtmlUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        scanner_task_result_html_download_url: str = None,
    ):
        # The temporary download URL for the HTML result report. The URL is valid for 2 hours. After the URL expires, call this operation again to obtain a new URL. If the report has not been generated, this value is an empty string. The actual value is a signed temporary URL from object storage that includes signature parameters.
        self.scanner_task_result_html_download_url = scanner_task_result_html_download_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scanner_task_result_html_download_url is not None:
            result['ScannerTaskResultHtmlDownloadUrl'] = self.scanner_task_result_html_download_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ScannerTaskResultHtmlDownloadUrl') is not None:
            self.scanner_task_result_html_download_url = m.get('ScannerTaskResultHtmlDownloadUrl')

        return self

