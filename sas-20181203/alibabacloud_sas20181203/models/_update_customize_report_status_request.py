# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCustomizeReportStatusRequest(DaraModel):
    def __init__(
        self,
        pinned_time: int = None,
        report_id: int = None,
        report_status: int = None,
        resource_directory_account_id: int = None,
    ):
        # The pin time. Unit: milliseconds.
        self.pinned_time = pinned_time
        # The report ID.
        # >You can call the [DescribeCustomizeReportList](~~DescribeCustomizeReportList~~) operation to retrieve this parameter.
        # 
        # This parameter is required.
        self.report_id = report_id
        # The report status. Valid values:
        #  - **0**: Disabled.
        #  - **1**: Enabled.
        # 
        # This parameter is required.
        self.report_status = report_status
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pinned_time is not None:
            result['PinnedTime'] = self.pinned_time

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.report_status is not None:
            result['ReportStatus'] = self.report_status

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PinnedTime') is not None:
            self.pinned_time = m.get('PinnedTime')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ReportStatus') is not None:
            self.report_status = m.get('ReportStatus')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

