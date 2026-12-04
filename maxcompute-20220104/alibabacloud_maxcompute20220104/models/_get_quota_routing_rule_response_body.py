# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetQuotaRoutingRuleResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetQuotaRoutingRuleResponseBodyData = None,
        request_id: str = None,
    ):
        # The configuration of the specified routing rule.
        self.data = data
        # The ID of the request. You can use the request ID to query request logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetQuotaRoutingRuleResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetQuotaRoutingRuleResponseBodyData(DaraModel):
    def __init__(
        self,
        mode: str = None,
        name: str = None,
        priority_range: List[int] = None,
        product_id_list: List[str] = None,
        project_list: List[str] = None,
        settings: Dict[str, str] = None,
        type_list: List[str] = None,
        user_list: List[str] = None,
    ):
        # The routing mode of the rule. The example indicates the exclusive mode.
        self.mode = mode
        # The name of the routing rule.
        self.name = name
        # The matched job priority range.
        self.priority_range = priority_range
        # The list of matched product IDs.
        self.product_id_list = product_id_list
        # The list of matched project names.
        self.project_list = project_list
        # The additional settings of the rule, returned as key-value pairs.
        self.settings = settings
        # The list of matched job types.
        self.type_list = type_list
        # The list of matched user identifiers.
        self.user_list = user_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['mode'] = self.mode

        if self.name is not None:
            result['name'] = self.name

        if self.priority_range is not None:
            result['priorityRange'] = self.priority_range

        if self.product_id_list is not None:
            result['productIdList'] = self.product_id_list

        if self.project_list is not None:
            result['projectList'] = self.project_list

        if self.settings is not None:
            result['settings'] = self.settings

        if self.type_list is not None:
            result['typeList'] = self.type_list

        if self.user_list is not None:
            result['userList'] = self.user_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('priorityRange') is not None:
            self.priority_range = m.get('priorityRange')

        if m.get('productIdList') is not None:
            self.product_id_list = m.get('productIdList')

        if m.get('projectList') is not None:
            self.project_list = m.get('projectList')

        if m.get('settings') is not None:
            self.settings = m.get('settings')

        if m.get('typeList') is not None:
            self.type_list = m.get('typeList')

        if m.get('userList') is not None:
            self.user_list = m.get('userList')

        return self

