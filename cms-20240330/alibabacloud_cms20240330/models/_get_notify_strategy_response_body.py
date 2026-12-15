# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetNotifyStrategyResponseBody(DaraModel):
    def __init__(
        self,
        notify_strategy: main_models.NotifyStrategyForView = None,
        request_id: str = None,
    ):
        # The request body.
        self.notify_strategy = notify_strategy
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.notify_strategy:
            self.notify_strategy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.notify_strategy is not None:
            result['notifyStrategy'] = self.notify_strategy.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('notifyStrategy') is not None:
            temp_model = main_models.NotifyStrategyForView()
            self.notify_strategy = temp_model.from_map(m.get('notifyStrategy'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

