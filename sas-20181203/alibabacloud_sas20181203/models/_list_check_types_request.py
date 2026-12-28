# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCheckTypesRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        risk_id: int = None,
        show_checks: bool = None,
        source: str = None,
        uuid: str = None,
    ):
        # The number of the page to return. Default value: **1**.
        self.current_page = current_page
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The maximum number of entries to return on each page in a paged query. Default value: 20. If the PageSize parameter is left empty, 20 entries are returned by default during paging.
        # > Specify a value for this parameter.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the baseline.
        # 
        # > You can call the [DescribeCheckWarningSummary](https://help.aliyun.com/document_detail/116179.html) operation to obtain the baseline ID.
        self.risk_id = risk_id
        # Specifies whether to query the list of check items. Default value: false. Valid values:
        # 
        # - **false**: no
        # - **true**: yes
        self.show_checks = show_checks
        # The source of the data. Valid values:
        # - **default**: server baseline
        # - **agentless**: agentless baseline
        self.source = source
        # The UUID of the server.
        # > You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain the UUID.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk_id is not None:
            result['RiskId'] = self.risk_id

        if self.show_checks is not None:
            result['ShowChecks'] = self.show_checks

        if self.source is not None:
            result['Source'] = self.source

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RiskId') is not None:
            self.risk_id = m.get('RiskId')

        if m.get('ShowChecks') is not None:
            self.show_checks = m.get('ShowChecks')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

