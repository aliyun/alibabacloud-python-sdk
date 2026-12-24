# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_das20200116 import models as main_models
from darabonba.model import DaraModel

class GetInstanceGroupInspectReportListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.GetInstanceGroupInspectReportListResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: str = None,
    ):
        # The returned status code.
        self.code = code
        # List<ReportStatus>
        self.data = data
        # The message returned for the request.
        # >If the request is successful, **Successful** is returned. If the request fails, an exception message such as an error code is returned.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request was successful. Valid values:
        # * **true**: The request was successful.
        # * **false**: The request failed.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.GetInstanceGroupInspectReportListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetInstanceGroupInspectReportListResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        end_date: str = None,
        region: str = None,
        report_date: str = None,
        report_id: str = None,
        report_language: str = None,
        report_type: str = None,
        sections: List[str] = None,
        start_date: str = None,
        status: str = None,
    ):
        # The time when the task was created. The format is YYYY-MM-DD HH:mm:ss.
        self.create_time = create_time
        # The end date of the report period. The format is yyyy-MM-dd. This parameter may return null for daily reports.
        self.end_date = end_date
        # The aggregated region to which the report belongs. For security daily reports, this value is fixed to cn-shanghai. This parameter is returned only for security daily reports.
        self.region = region
        # The diagnosis date. The format is YYYY-MM-DD.
        self.report_date = report_date
        # The ID of the report.
        self.report_id = report_id
        # The language of the report, such as zh-CN or en-US. This parameter is returned only for security daily reports.
        self.report_language = report_language
        # The type of the report. Valid values: daily (daily report), weekly (weekly report), and monthly (monthly report). If null is returned for historical data, it is processed as a daily report.
        self.report_type = report_type
        # The sections enabled for the security daily report. This parameter is returned only for security daily reports.
        self.sections = sections
        # The start date of the report period. The format is yyyy-MM-dd. This parameter may return null for daily reports.
        self.start_date = start_date
        # The task status. Valid values: WAITING_UNREADY = 0, WAITING_READY = 1, PROCESSING = 2, FINISHED = 3, ERROR = 4, and STOPPED = -1.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.region is not None:
            result['Region'] = self.region

        if self.report_date is not None:
            result['ReportDate'] = self.report_date

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.report_language is not None:
            result['ReportLanguage'] = self.report_language

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        if self.sections is not None:
            result['Sections'] = self.sections

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('ReportDate') is not None:
            self.report_date = m.get('ReportDate')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ReportLanguage') is not None:
            self.report_language = m.get('ReportLanguage')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        if m.get('Sections') is not None:
            self.sections = m.get('Sections')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

