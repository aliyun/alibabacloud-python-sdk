# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAuditLogExportResponseBody(DaraModel):
    def __init__(
        self,
        download_url: str = None,
        error_code: str = None,
        error_message: str = None,
        expire_time: str = None,
        export_id: str = None,
        exported_rows: int = None,
        file_name: str = None,
        file_size: int = None,
        progress: int = None,
        request_id: str = None,
        status: str = None,
    ):
        # The short-lived signed OSS download URL.
        self.download_url = download_url
        # The error code returned when the task fails.
        self.error_code = error_code
        # The error message returned when the task fails.
        self.error_message = error_message
        # The expiration time of the exported file.
        self.expire_time = expire_time
        # The ID of the export task.
        self.export_id = export_id
        # The number of exported records.
        self.exported_rows = exported_rows
        # The name of the exported file.
        self.file_name = file_name
        # The size of the exported file. Unit: bytes.
        self.file_size = file_size
        # The progress of the task. Valid values: 0 to 100.
        self.progress = progress
        # The request ID.
        self.request_id = request_id
        # The status of the task.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.export_id is not None:
            result['ExportId'] = self.export_id

        if self.exported_rows is not None:
            result['ExportedRows'] = self.exported_rows

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('ExportId') is not None:
            self.export_id = m.get('ExportId')

        if m.get('ExportedRows') is not None:
            self.exported_rows = m.get('ExportedRows')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

