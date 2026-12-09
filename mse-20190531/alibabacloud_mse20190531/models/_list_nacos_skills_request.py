# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListNacosSkillsRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        max_results: int = None,
        namespace_id: str = None,
        next_token: str = None,
        order_by: str = None,
        owner: str = None,
        page_no: int = None,
        page_size: int = None,
        scope: str = None,
        search: str = None,
        skill_name: str = None,
    ):
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # An optional pagination parameter that specifies the maximum number of records expected to be returned for a single request. The existing page-based pagination still uses PageNo and PageSize.
        self.max_results = max_results
        # The ID of the namespace in the target Nacos instance. To specify the default namespace, explicitly pass public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # An optional pagination parameter. Use the NextToken returned in the response to query subsequent data. You do not need to specify this parameter if you do not use cursor-based pagination.
        self.next_token = next_token
        # The field used for sorting. Valid values: download_count. Default value: gmt_modified.
        self.order_by = order_by
        # Filters skills by owner.
        self.owner = owner
        # The page number. Default value: 1.
        self.page_no = page_no
        # The number of entries per page. Default value: 10. Maximum value: 50.
        self.page_size = page_size
        # Filters skills by visibility. Valid values: PUBLIC and PRIVATE.
        self.scope = scope
        # The search mode. Valid values: accurate (exact match) and blur (fuzzy match).
        self.search = search
        # The keyword used for filtering.
        self.skill_name = skill_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.namespace_id is not None:
            result['NamespaceId'] = self.namespace_id

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.search is not None:
            result['Search'] = self.search

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('Search') is not None:
            self.search = m.get('Search')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        return self

