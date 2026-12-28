# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeChartListRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        project_code: str = None,
        report_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The language of the request and response messages. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The project code. Valid values:
        # 
        # - **customize_report**: custom report
        # 
        # This parameter is required.
        self.project_code = project_code
        # The report ID.
        # 
        # > Call the [DescribeCustomizeReportList](~~DescribeCustomizeReportList~~) operation to retrieve this parameter.
        self.report_id = report_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.project_code is not None:
            result['ProjectCode'] = self.project_code

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ProjectCode') is not None:
            self.project_code = m.get('ProjectCode')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

