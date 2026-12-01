# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class GetScannerTaskHitDataUrlResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetScannerTaskHitDataUrlResponseBodyData = None,
        request_id: str = None,
    ):
        # The query result, which contains the task identifier and the temporary download URL for the hit data.
        self.data = data
        # The request ID. You can use this ID for troubleshooting and log tracing.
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
            temp_model = main_models.GetScannerTaskHitDataUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetScannerTaskHitDataUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        scanner_task_hit_data_download_url: str = None,
        scanner_task_id: str = None,
    ):
        # The temporary download URL for the attack hit data (hits.csv). The URL is valid for 2 hours. After the URL expires, call this operation again to obtain a new URL. If the task is an existing task or the agent execution mode does not produce hit data, this parameter is an empty string. The actual value is a signed temporary URL of Object Storage Service (OSS) that contains signature parameters.
        self.scanner_task_hit_data_download_url = scanner_task_hit_data_download_url
        # The scan task identifier echoed from the request.
        self.scanner_task_id = scanner_task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scanner_task_hit_data_download_url is not None:
            result['ScannerTaskHitDataDownloadUrl'] = self.scanner_task_hit_data_download_url

        if self.scanner_task_id is not None:
            result['ScannerTaskId'] = self.scanner_task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ScannerTaskHitDataDownloadUrl') is not None:
            self.scanner_task_hit_data_download_url = m.get('ScannerTaskHitDataDownloadUrl')

        if m.get('ScannerTaskId') is not None:
            self.scanner_task_id = m.get('ScannerTaskId')

        return self

