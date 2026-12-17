# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListCspmAiReportHistoryResponseBody(DaraModel):
    def __init__(
        self,
        list: List[main_models.ListCspmAiReportHistoryResponseBodyList] = None,
        max_results: int = None,
        next_token: str = None,
        page_info: main_models.ListCspmAiReportHistoryResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of historical task records for AI-generated reports.
        self.list = list
        # The maximum number of entries per page for token-based pagination. This is a reserved field. The current implementation does not return this field, and it is always empty.
        self.max_results = max_results
        # The token for fetching the next page. This is a reserved field. The current implementation does not return this field, and it is always empty. Use PageInfo for pagination.
        self.next_token = next_token
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.ListCspmAiReportHistoryResponseBodyList()
                self.list.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListCspmAiReportHistoryResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListCspmAiReportHistoryResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The actual number of entries returned on the current page.
        self.count = count
        # The current page number.
        self.current_page = current_page
        # The number of entries displayed per page. This value is the effective value of the PageSize parameter in the echo request.
        self.page_size = page_size
        # The total number of reports that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListCspmAiReportHistoryResponseBodyList(DaraModel):
    def __init__(
        self,
        check_scope: List[main_models.ListCspmAiReportHistoryResponseBodyListCheckScope] = None,
        download_url: str = None,
        end_time: int = None,
        fail_reason: str = None,
        mode: str = None,
        report_id: str = None,
        report_name: str = None,
        start_time: int = None,
        status: str = None,
        task_type: int = None,
        vendors: List[str] = None,
    ):
        # The check scope.
        self.check_scope = check_scope
        # The download URL.
        self.download_url = download_url
        # The end time of the report data, in milliseconds.
        self.end_time = end_time
        # The reason for the failure.
        self.fail_reason = fail_reason
        # The generation mode.
        self.mode = mode
        # The ID of the report.
        self.report_id = report_id
        # The name of the report.
        self.report_name = report_name
        # The start time of the report data, in milliseconds.
        self.start_time = start_time
        # The status of the report.
        self.status = status
        # The task type. Valid values:
        # - **1**: Manual, initiated by an API operation.
        # - **2**: Automatic, triggered by a scheduled task.
        # If the historical data is empty, 1 is returned.
        self.task_type = task_type
        # The list of cloud providers covered by the report. This is a snapshot of the provider filter when the report was submitted. Valid values are the same as those of the Vendor request parameter, such as ALIYUN, AWS, and AZURE.
        self.vendors = vendors

    def validate(self):
        if self.check_scope:
            for v1 in self.check_scope:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CheckScope'] = []
        if self.check_scope is not None:
            for k1 in self.check_scope:
                result['CheckScope'].append(k1.to_map() if k1 else None)

        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.fail_reason is not None:
            result['FailReason'] = self.fail_reason

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.report_name is not None:
            result['ReportName'] = self.report_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        if self.vendors is not None:
            result['Vendors'] = self.vendors

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.check_scope = []
        if m.get('CheckScope') is not None:
            for k1 in m.get('CheckScope'):
                temp_model = main_models.ListCspmAiReportHistoryResponseBodyListCheckScope()
                self.check_scope.append(temp_model.from_map(k1))

        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('FailReason') is not None:
            self.fail_reason = m.get('FailReason')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ReportName') is not None:
            self.report_name = m.get('ReportName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        if m.get('Vendors') is not None:
            self.vendors = m.get('Vendors')

        return self

class ListCspmAiReportHistoryResponseBodyListCheckScope(DaraModel):
    def __init__(
        self,
        standard_ids: List[int] = None,
        type: str = None,
    ):
        # The secondary category of the check scope: the list of standard IDs. These values are obtained from the standard IDs returned by ListCheckStandard and represent a snapshot of the check scope when the report was submitted.
        self.standard_ids = standard_ids
        # The primary category of the check scope, which is the check item standard type. This value is obtained from the standard Type returned by ListCheckStandard and is driven by configuration. Valid values in the code: AISPM (AI security posture), IDENTITY_PERMISSION (identity and permissions), RISK (risk), and COMPLIANCE (compliance).
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.standard_ids is not None:
            result['StandardIds'] = self.standard_ids

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('StandardIds') is not None:
            self.standard_ids = m.get('StandardIds')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

