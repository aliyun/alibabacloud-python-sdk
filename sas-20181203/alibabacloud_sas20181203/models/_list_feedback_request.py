# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListFeedbackRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        lang: str = None,
        max_results: int = None,
        next_token: str = None,
        read_status: int = None,
        use_next_token: bool = None,
    ):
        # The number of the current page displayed in a paged query. When using paging, if no Settings are specified, page 1 is displayed by default.
        self.current_page = current_page
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The number of entries to return per page in a paginated query. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The token that specifies the position from which to start reading. If you leave this parameter empty, the query starts from the beginning.
        # 
        # > You do not need to specify this parameter in the first call. The response includes the NextToken value for the second call. Each subsequent response includes the NextToken value for the next call.
        self.next_token = next_token
        # Specifies whether the ticket is read. Valid values:
        # - **1**: Unread.
        # - **2**: Read.
        self.read_status = read_status
        # Specifies whether to use the NextToken method to retrieve the feedback ticket list. Default value: **false**. Valid values:
        # - **true**: Use the NextToken method.
        # - **false**: Do not use the NextToken method.
        # 
        # > If **UseNextToken** is set to **true** and **CurrentPage** is not empty, the NextToken method is used.
        self.use_next_token = use_next_token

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

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.read_status is not None:
            result['ReadStatus'] = self.read_status

        if self.use_next_token is not None:
            result['UseNextToken'] = self.use_next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ReadStatus') is not None:
            self.read_status = m.get('ReadStatus')

        if m.get('UseNextToken') is not None:
            self.use_next_token = m.get('UseNextToken')

        return self

