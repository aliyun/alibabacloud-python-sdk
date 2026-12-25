# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetSubscriptionAndNotifyStrategyResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        subscription_and_notify_strategy: main_models.SubscriptionAndNotifyStrategyForView = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The details of the subscription and notification policy, including the basic information of the policy and the associated subscription and notification configurations.
        self.subscription_and_notify_strategy = subscription_and_notify_strategy

    def validate(self):
        if self.subscription_and_notify_strategy:
            self.subscription_and_notify_strategy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.subscription_and_notify_strategy is not None:
            result['subscriptionAndNotifyStrategy'] = self.subscription_and_notify_strategy.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('subscriptionAndNotifyStrategy') is not None:
            temp_model = main_models.SubscriptionAndNotifyStrategyForView()
            self.subscription_and_notify_strategy = temp_model.from_map(m.get('subscriptionAndNotifyStrategy'))

        return self

