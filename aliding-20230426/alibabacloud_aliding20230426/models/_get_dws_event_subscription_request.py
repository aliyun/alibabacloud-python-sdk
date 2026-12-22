# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDwsEventSubscriptionRequest(DaraModel):
    def __init__(
        self,
        subscription_id: str = None,
    ):
        # This parameter is required.
        self.subscription_id = subscription_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.subscription_id is not None:
            result['subscriptionId'] = self.subscription_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('subscriptionId') is not None:
            self.subscription_id = m.get('subscriptionId')

        return self

