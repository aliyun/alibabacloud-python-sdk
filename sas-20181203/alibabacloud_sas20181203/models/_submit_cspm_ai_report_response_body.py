# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class SubmitCspmAiReportResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.SubmitCspmAiReportResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code of the API call. A value of 200 indicates success. If the call fails, an error code is returned, such as InvalidParam (invalid parameter) or InternalError (internal system error).
        self.code = code
        # The information about the report task. This parameter is returned after the task is submitted and includes the report ID, initial status, and generation mode.
        self.data = data
        # The ID of the request. Alibaba Cloud generates a unique identifier for each request to help you troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the call is successful. Valid values:
        # - true: The call is successful.
        # - false: The call fails. If the call fails, the Code and Message parameters return the error code and error message.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.SubmitCspmAiReportResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SubmitCspmAiReportResponseBodyData(DaraModel):
    def __init__(
        self,
        created_time: int = None,
        mode: str = None,
        report_id: str = None,
        status: str = None,
    ):
        # The reserved field. The server in the current version does not return this field, and the value is always empty.
        self.created_time = created_time
        # The report generation pattern, which serves as an echo request for the Mode parameter. Currently, only HISTORY_DATA (generates a report based on historical check data) is supported.
        self.mode = mode
        # The ID of the report, which is the unique identifier of the report task. The value is a 32-character hexadecimal string (a UUID without hyphens). You can use this ID to query the report by calling ListCspmAiReportHistory or export the report by calling ExportCspmAiReport.
        self.report_id = report_id
        # The status of the report task (the value displayed externally). Valid values:
        # - **PROCESSING**: The task is being processed.
        # - **SUCCESS**: The report is generated.
        # - **FAILED**: The task failed, including timeouts.
        # When the submission API returns a response, the task is just created, and this field is always PROCESSING. To query the final status, call ListCspmAiReportHistory.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

