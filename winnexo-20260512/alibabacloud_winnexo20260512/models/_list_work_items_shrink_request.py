# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkItemsShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        business_statuses_shrink: str = None,
        collaboration_group_id: str = None,
        item_types_shrink: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        page: int = None,
        page_size: int = None,
        priorities_shrink: str = None,
        scope: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If provided, the operation is executed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The business statuses to filter by.
        self.business_statuses_shrink = business_statuses_shrink
        # The collaboration workspace ID.
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # The work item types to filter by.
        self.item_types_shrink = item_types_shrink
        # The keyword for fuzzy search in the title or description.
        self.keyword = keyword
        # The maximum number of entries to return per page. Valid values: 1 to 100. This parameter takes precedence over pageSize if both are provided.
        self.max_results = max_results
        # The pagination token returned from the previous response. This parameter takes precedence over page if both are provided.
        self.next_token = next_token
        # The proxy user identifier that corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or a user attribute code. Pass either this parameter or opsUserId. If both are provided, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier that corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or a user attribute code. Pass either this parameter or opsUserCode. If both are provided, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The page number. This parameter is ignored if nextToken is provided.
        self.page = page
        # The number of entries per page. Valid values: 1 to 100.
        self.page_size = page_size
        # The priorities to filter by.
        self.priorities_shrink = priorities_shrink
        # The personal scope to filter by.
        self.scope = scope
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.business_statuses_shrink is not None:
            result['businessStatuses'] = self.business_statuses_shrink

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.item_types_shrink is not None:
            result['itemTypes'] = self.item_types_shrink

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.page is not None:
            result['page'] = self.page

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.priorities_shrink is not None:
            result['priorities'] = self.priorities_shrink

        if self.scope is not None:
            result['scope'] = self.scope

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('businessStatuses') is not None:
            self.business_statuses_shrink = m.get('businessStatuses')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('itemTypes') is not None:
            self.item_types_shrink = m.get('itemTypes')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('priorities') is not None:
            self.priorities_shrink = m.get('priorities')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

