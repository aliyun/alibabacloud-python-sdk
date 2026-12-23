# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListAuthorizedAgentsResponseBody(DaraModel):
    def __init__(
        self,
        agent_names: List[str] = None,
        code: str = None,
        items: List[main_models.ListAuthorizedAgentsResponseBodyItems] = None,
        message: str = None,
        request_id: str = None,
    ):
        # The agent names.
        self.agent_names = agent_names
        # The status code.
        self.code = code
        # 与 agentNames 同序的授权数字员工展示信息
        self.items = items
        # The status code description.
        self.message = message
        # The request ID.
        self.request_id = request_id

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
        if self.agent_names is not None:
            result['agentNames'] = self.agent_names

        if self.code is not None:
            result['code'] = self.code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentNames') is not None:
            self.agent_names = m.get('agentNames')

        if m.get('code') is not None:
            self.code = m.get('code')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListAuthorizedAgentsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListAuthorizedAgentsResponseBodyItems(DaraModel):
    def __init__(
        self,
        avatar_url: str = None,
        display_name: str = None,
        operating_object_name: str = None,
    ):
        # 头像地址，未配置或有歧义时返回空字符串
        self.avatar_url = avatar_url
        # 展示名，缺失或有歧义时返回技术名
        self.display_name = display_name
        # 数字员工技术名
        self.operating_object_name = operating_object_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_url is not None:
            result['avatarUrl'] = self.avatar_url

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('avatarUrl') is not None:
            self.avatar_url = m.get('avatarUrl')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        return self

