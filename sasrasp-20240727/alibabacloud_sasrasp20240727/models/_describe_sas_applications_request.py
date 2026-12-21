# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSasApplicationsRequest(DaraModel):
    def __init__(
        self,
        application_name: str = None,
        exclude_has_ip_task: bool = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        protection_mode: str = None,
        protection_switch: bool = None,
        rasp_type: str = None,
        sort_field: str = None,
        sort_order: str = None,
    ):
        # The name of the application group.
        self.application_name = application_name
        # Specifies whether to exclude application groups that have IP tasks. When determining whether an IP task exists, the access mode and rule enabling status are not distinguished. Valid values:
        # - true: Exclude.
        # - false: Do not exclude.
        self.exclude_has_ip_task = exclude_has_ip_task
        # A compatibility parameter. Specifying this parameter does not affect pagination or the number of returned entries. Pagination is controlled by PageNumber and PageSize.
        self.max_results = max_results
        # A compatibility parameter. This parameter does not take effect.
        self.next_token = next_token
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of application groups to return on each page. Valid values: 1 to 100. Default value: 10.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The protection pattern. Valid values:
        # - monitor: Monitoring.
        # - block: Blocking.
        self.protection_mode = protection_mode
        # The protection status. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.protection_switch = protection_switch
        # The application language.
        self.rasp_type = rasp_type
        # The sort field. Valid values:
        # - authorizedProcess: The number of authorized processes.
        # - accessedProcess: The number of accessed processes.
        # - attackCount: The attack statistics.
        # 
        # The number of processes is counted based on active instances. The attack statistics indicate the number of alerts in the last 30 days. If this parameter is not specified, the application groups are sorted in descending order of creation time, with the most recently created application groups displayed first. If a sort field is specified, a maximum of 10,000 matched application groups are sorted and paginated.
        self.sort_field = sort_field
        # The sort order. Valid values:
        # - asc: Ascending order.
        # - desc: Descending order.
        # 
        # Default value: desc.
        self.sort_order = sort_order

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_name is not None:
            result['ApplicationName'] = self.application_name

        if self.exclude_has_ip_task is not None:
            result['ExcludeHasIpTask'] = self.exclude_has_ip_task

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.protection_mode is not None:
            result['ProtectionMode'] = self.protection_mode

        if self.protection_switch is not None:
            result['ProtectionSwitch'] = self.protection_switch

        if self.rasp_type is not None:
            result['RaspType'] = self.rasp_type

        if self.sort_field is not None:
            result['SortField'] = self.sort_field

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationName') is not None:
            self.application_name = m.get('ApplicationName')

        if m.get('ExcludeHasIpTask') is not None:
            self.exclude_has_ip_task = m.get('ExcludeHasIpTask')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProtectionMode') is not None:
            self.protection_mode = m.get('ProtectionMode')

        if m.get('ProtectionSwitch') is not None:
            self.protection_switch = m.get('ProtectionSwitch')

        if m.get('RaspType') is not None:
            self.rasp_type = m.get('RaspType')

        if m.get('SortField') is not None:
            self.sort_field = m.get('SortField')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        return self

