# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCspmAiReportExportInfoResponseBody(DaraModel):
    def __init__(
        self,
        download_url: str = None,
        export_date: str = None,
        export_id: str = None,
        export_status: str = None,
        file_name: str = None,
        message: str = None,
        report_id: str = None,
        request_id: str = None,
        url_expired_time: int = None,
    ):
        # The signed OSS download URL of the report PDF file. This is the value saved in the export record and points to the cspm-ai-report/{aliUid}/{reportId}.pdf object. This parameter is available when ExportStatus is set to SUCCESS. If the export fails, an empty string is returned. This operation does not regenerate the URL. If the URL expires, you must call ExportCspmAiReport again.
        self.download_url = download_url
        # A reserved field. The server does not return this field in the current version. The value is always empty.
        self.export_date = export_date
        # The ID of the export task. The value is a 32-character hexadecimal string and echoes the ExportId in the request.
        self.export_id = export_id
        # The export status. Valid values:
        # - **PENDING**: Pending. This is a reserved value and is not returned in the current version.
        # - **PROCESSING**: Processing. This is a reserved value and is not returned in the current version.
        # - **SUCCESS**: The export succeeded and the report is available for download.
        # - **FAILED**: The export failed.
        # The current export process is synchronous. Only SUCCESS or FAILED is returned.
        self.export_status = export_status
        # The name of the exported file. This is a reserved field. The server does not return this field in the current version. The value is always empty. The actual name of the OSS object is {reportId}.pdf, which is not returned in this field.
        self.file_name = file_name
        # The prompt message. This is a reserved field. The server does not return this field in the current version. The value is always empty. If a call fails, the error message is located in the top-level Message parameter of the response, not in this field.
        self.message = message
        # The ID of the associated report. The value is a 32-character hexadecimal string and is the same as the ReportId parameter returned by the SubmitCspmAiReport operation or included in the ListCspmAiReportHistory response.
        self.report_id = report_id
        # **The request ID.**
        self.request_id = request_id
        # The expiration time of the download URL. The value is a UNIX timestamp in milliseconds. This corresponds to the url_expire_time field in the export record, which is calculated by adding the validity period in seconds multiplied by 1,000 to the time when the signature is generated. For example, the validity period can be configured as 3,600 seconds. If the URL expires, you must call ExportCspmAiReport again to refresh the download URL.
        self.url_expired_time = url_expired_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.export_date is not None:
            result['ExportDate'] = self.export_date

        if self.export_id is not None:
            result['ExportId'] = self.export_id

        if self.export_status is not None:
            result['ExportStatus'] = self.export_status

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.message is not None:
            result['Message'] = self.message

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.url_expired_time is not None:
            result['UrlExpiredTime'] = self.url_expired_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('ExportDate') is not None:
            self.export_date = m.get('ExportDate')

        if m.get('ExportId') is not None:
            self.export_id = m.get('ExportId')

        if m.get('ExportStatus') is not None:
            self.export_status = m.get('ExportStatus')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('UrlExpiredTime') is not None:
            self.url_expired_time = m.get('UrlExpiredTime')

        return self

