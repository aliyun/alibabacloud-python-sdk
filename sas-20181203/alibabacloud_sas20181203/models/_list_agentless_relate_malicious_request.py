# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentlessRelateMaliciousRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        event_id: int = None,
        lang: str = None,
        page_size: str = None,
        resource_directory_account_id: int = None,
        scenario: str = None,
    ):
        # The page number of the current page for the paging query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The event ID.
        # > Note: This parameter is actually required. If it is not provided, the API returns HTTP 400, Code -101, and Message: aliUid or eventId is null.
        # > You can call the [ListAgentlessMaliciousFiles](~~ListAgentlessMaliciousFiles~~) operation to obtain this parameter from the List[].Id field in the response.
        self.event_id = event_id
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The maximum number of entries to return per page for the paging query.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The batch processing scenario. Valid values:
        # - same_file_md5: Same file MD5 hash.
        # - default: Same alerting type. This is the default value.
        self.scenario = scenario

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.scenario is not None:
            result['Scenario'] = self.scenario

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Scenario') is not None:
            self.scenario = m.get('Scenario')

        return self

