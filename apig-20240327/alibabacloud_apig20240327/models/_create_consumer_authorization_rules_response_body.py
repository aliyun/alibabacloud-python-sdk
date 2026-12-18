# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateConsumerAuthorizationRulesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateConsumerAuthorizationRulesResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code. If the request is successful, Ok is returned.
        self.code = code
        # The response data, which contains the list of IDs of the newly created consumer authorization rules.
        self.data = data
        # The response message, which describes the request processing result.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CreateConsumerAuthorizationRulesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class CreateConsumerAuthorizationRulesResponseBodyData(DaraModel):
    def __init__(
        self,
        consumer_authorization_rule_ids: List[str] = None,
    ):
        # The list of consumer authorization rule IDs.
        self.consumer_authorization_rule_ids = consumer_authorization_rule_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_authorization_rule_ids is not None:
            result['consumerAuthorizationRuleIds'] = self.consumer_authorization_rule_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerAuthorizationRuleIds') is not None:
            self.consumer_authorization_rule_ids = m.get('consumerAuthorizationRuleIds')

        return self

