# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeFaultReportResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        create_time: str = None,
        description: str = None,
        diagnosis_result: str = None,
        diagnosis_type: str = None,
        error_message: str = None,
        finish_time: str = None,
        report_id: str = None,
        request_id: str = None,
        status: str = None,
    ):
        # The access denial details.
        self.access_denied_detail = access_denied_detail
        # The time when the fault report was created. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.create_time = create_time
        # The description of the fault report.
        self.description = description
        # The fault type in the diagnosis result. The value is displayed in Chinese on the China site and in English on the international site.
        self.diagnosis_result = diagnosis_result
        # The diagnosis type.
        self.diagnosis_type = diagnosis_type
        # The error message.
        self.error_message = error_message
        # The time when the fault report was completed. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.finish_time = finish_time
        # The ID of the fault report.
        self.report_id = report_id
        # The ID of the request.
        self.request_id = request_id
        # The status of the fault report.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.diagnosis_result is not None:
            result['DiagnosisResult'] = self.diagnosis_result

        if self.diagnosis_type is not None:
            result['DiagnosisType'] = self.diagnosis_type

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DiagnosisResult') is not None:
            self.diagnosis_result = m.get('DiagnosisResult')

        if m.get('DiagnosisType') is not None:
            self.diagnosis_type = m.get('DiagnosisType')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

