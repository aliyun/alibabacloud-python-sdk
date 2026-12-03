# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class DescribeTraceDiagnoseReportResponseBody(DaraModel):
    def __init__(
        self,
        client_addr: str = None,
        client_info: main_models.DescribeTraceDiagnoseReportResponseBodyClientInfo = None,
        client_ip: str = None,
        create_time: str = None,
        diagnose_id: str = None,
        diagnose_report_link: str = None,
        diagnose_url: str = None,
        domain: str = None,
        expire_time: int = None,
        remain_diagnose_times: int = None,
        report: main_models.DescribeTraceDiagnoseReportResponseBodyReport = None,
        request_id: str = None,
        state: str = None,
        status: int = None,
        task_id: str = None,
        time_consuming: int = None,
        trace_display_link: str = None,
        trace_id: str = None,
    ):
        # The IP address of the local DNS server.
        self.client_addr = client_addr
        # The client information.
        self.client_info = client_info
        # The IP address of the client.
        self.client_ip = client_ip
        # The creation time. Format: yyyy-MM-dd HH:mm:ss. Time zone: +08:00.
        self.create_time = create_time
        # The diagnostic ID.
        self.diagnose_id = diagnose_id
        # The link to the diagnostic report.
        self.diagnose_report_link = diagnose_report_link
        # The diagnostic link.
        self.diagnose_url = diagnose_url
        # The diagnosed domain name.
        self.domain = domain
        # The expiration time. The value is a UNIX timestamp in seconds.
        self.expire_time = expire_time
        # The number of remaining available diagnoses.
        self.remain_diagnose_times = remain_diagnose_times
        # The details of the diagnostic report.
        self.report = report
        # Id of the request
        self.request_id = request_id
        # The report generation status. Valid values:
        # 
        # - 0: Succeeded.
        # - 1: Failed.
        # - 2: Timed out.
        # - 3: Running.
        # - 4: Pending.
        self.state = state
        # The status of the diagnostic link. Valid values:
        # 
        # - 1: Active.
        # - 0: Expired.
        self.status = status
        # The task ID.
        self.task_id = task_id
        # The time consumed to generate the report, in seconds.
        self.time_consuming = time_consuming
        # The trace display link.
        self.trace_display_link = trace_display_link
        # The ID of the diagnostic trace.
        self.trace_id = trace_id

    def validate(self):
        if self.client_info:
            self.client_info.validate()
        if self.report:
            self.report.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_addr is not None:
            result['ClientAddr'] = self.client_addr

        if self.client_info is not None:
            result['ClientInfo'] = self.client_info.to_map()

        if self.client_ip is not None:
            result['ClientIp'] = self.client_ip

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.diagnose_id is not None:
            result['DiagnoseId'] = self.diagnose_id

        if self.diagnose_report_link is not None:
            result['DiagnoseReportLink'] = self.diagnose_report_link

        if self.diagnose_url is not None:
            result['DiagnoseUrl'] = self.diagnose_url

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.remain_diagnose_times is not None:
            result['RemainDiagnoseTimes'] = self.remain_diagnose_times

        if self.report is not None:
            result['Report'] = self.report.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.time_consuming is not None:
            result['TimeConsuming'] = self.time_consuming

        if self.trace_display_link is not None:
            result['TraceDisplayLink'] = self.trace_display_link

        if self.trace_id is not None:
            result['TraceId'] = self.trace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientAddr') is not None:
            self.client_addr = m.get('ClientAddr')

        if m.get('ClientInfo') is not None:
            temp_model = main_models.DescribeTraceDiagnoseReportResponseBodyClientInfo()
            self.client_info = temp_model.from_map(m.get('ClientInfo'))

        if m.get('ClientIp') is not None:
            self.client_ip = m.get('ClientIp')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DiagnoseId') is not None:
            self.diagnose_id = m.get('DiagnoseId')

        if m.get('DiagnoseReportLink') is not None:
            self.diagnose_report_link = m.get('DiagnoseReportLink')

        if m.get('DiagnoseUrl') is not None:
            self.diagnose_url = m.get('DiagnoseUrl')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('RemainDiagnoseTimes') is not None:
            self.remain_diagnose_times = m.get('RemainDiagnoseTimes')

        if m.get('Report') is not None:
            temp_model = main_models.DescribeTraceDiagnoseReportResponseBodyReport()
            self.report = temp_model.from_map(m.get('Report'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TimeConsuming') is not None:
            self.time_consuming = m.get('TimeConsuming')

        if m.get('TraceDisplayLink') is not None:
            self.trace_display_link = m.get('TraceDisplayLink')

        if m.get('TraceId') is not None:
            self.trace_id = m.get('TraceId')

        return self

class DescribeTraceDiagnoseReportResponseBodyReport(DaraModel):
    def __init__(
        self,
        client_info: str = None,
        diagnose_result: str = None,
        response_header: str = None,
        static_html: str = None,
    ):
        # The client information.
        self.client_info = client_info
        # The diagnostic result.
        self.diagnose_result = diagnose_result
        # The response header of the client request.
        self.response_header = response_header
        # The static snapshot page.
        self.static_html = static_html

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_info is not None:
            result['ClientInfo'] = self.client_info

        if self.diagnose_result is not None:
            result['DiagnoseResult'] = self.diagnose_result

        if self.response_header is not None:
            result['ResponseHeader'] = self.response_header

        if self.static_html is not None:
            result['StaticHtml'] = self.static_html

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientInfo') is not None:
            self.client_info = m.get('ClientInfo')

        if m.get('DiagnoseResult') is not None:
            self.diagnose_result = m.get('DiagnoseResult')

        if m.get('ResponseHeader') is not None:
            self.response_header = m.get('ResponseHeader')

        if m.get('StaticHtml') is not None:
            self.static_html = m.get('StaticHtml')

        return self

class DescribeTraceDiagnoseReportResponseBodyClientInfo(DaraModel):
    def __init__(
        self,
        browser_info: str = None,
        os: str = None,
        ua_string: str = None,
    ):
        # The browser.
        self.browser_info = browser_info
        # The name of the operating system.
        self.os = os
        # The version.
        self.ua_string = ua_string

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.browser_info is not None:
            result['BrowserInfo'] = self.browser_info

        if self.os is not None:
            result['Os'] = self.os

        if self.ua_string is not None:
            result['UaString'] = self.ua_string

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BrowserInfo') is not None:
            self.browser_info = m.get('BrowserInfo')

        if m.get('Os') is not None:
            self.os = m.get('Os')

        if m.get('UaString') is not None:
            self.ua_string = m.get('UaString')

        return self

