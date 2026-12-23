# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListManagedAgentsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        items: List[main_models.ListManagedAgentsResponseBodyItems] = None,
        message: str = None,
        page: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The business execution status code. A value of 200 indicates success.
        self.code = code
        # The summaries of the manageable digital employees on the current page. If no results are found, an empty array is returned.
        self.items = items
        # The business result description. If the request fails, this parameter contains the error message.
        self.message = message
        # The current page number. Pages start from 1. Default value: 1.
        self.page = page
        # The number of entries per page. Default value: 20. Maximum value: 100.
        self.page_size = page_size
        # The tracking ID of the request.
        self.request_id = request_id
        # The total number of records within the authorization scope and filter conditions.
        self.total = total

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.page is not None:
            result['page'] = self.page

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListManagedAgentsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListManagedAgentsResponseBodyItems(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        auth_mode: str = None,
        display_name: str = None,
        graph_name: str = None,
        is_active: bool = None,
        operating_object_name: str = None,
    ):
        # The ID of the digital employee, represented as a decimal string.
        self.agent_id = agent_id
        # The authorization mode. Valid values: SPECIFIED_USERS: Specified users. ALL_USERS: All users.
        self.auth_mode = auth_mode
        # The display name of the digital employee. Maximum length: 100 characters.
        self.display_name = display_name
        # The technical name of the graph. This parameter is empty when no graph is bound.
        self.graph_name = graph_name
        # Indicates whether the digital employee is enabled.
        self.is_active = is_active
        # The technical name of the digital employee, which is unique within the tenant.
        self.operating_object_name = operating_object_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.auth_mode is not None:
            result['authMode'] = self.auth_mode

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.is_active is not None:
            result['isActive'] = self.is_active

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('authMode') is not None:
            self.auth_mode = m.get('authMode')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('isActive') is not None:
            self.is_active = m.get('isActive')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        return self

