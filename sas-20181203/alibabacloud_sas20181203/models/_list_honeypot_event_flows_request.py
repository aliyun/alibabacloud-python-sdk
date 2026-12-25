# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListHoneypotEventFlowsRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        dealed: str = None,
        lang: str = None,
        page_size: int = None,
        request_id: str = None,
        resource_directory_account_id: int = None,
        security_event_id: int = None,
    ):
        # The page number of the current page in a paging query. Default value: **1**.
        self.current_page = current_page
        # Specifies whether the event is processed. Valid values:
        # - **y**: Processed. 
        # - **n**: Unprocessed. 
        # - **a**: All.
        self.dealed = dealed
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The maximum number of entries to return on each page in a paging query. Default value: 100. If the PageSize parameter is left empty, 100 entries are returned by default.
        # > Do not leave the PageSize parameter empty.
        self.page_size = page_size
        # An invalid request parameter.
        self.request_id = request_id
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the alert event.
        # > You can call the [ListHoneypotEvents](~~ListHoneypotEvents~~) operation to obtain this parameter.
        # > Note: This parameter is actually required. If it is not provided, the API returns IllegalParam (HTTP 400).
        self.security_event_id = security_event_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.dealed is not None:
            result['Dealed'] = self.dealed

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.security_event_id is not None:
            result['SecurityEventId'] = self.security_event_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Dealed') is not None:
            self.dealed = m.get('Dealed')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SecurityEventId') is not None:
            self.security_event_id = m.get('SecurityEventId')

        return self

