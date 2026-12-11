# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class InvokeGymActionResponseBody(DaraModel):
    def __init__(
        self,
        action: str = None,
        gym: main_models.Gym = None,
        request_id: str = None,
        trigger_id: str = None,
    ):
        # The name of the accepted gym action.
        self.action = action
        # The snapshot of the gym resource after the action is accepted. The assets are omitted.
        self.gym = gym
        # The request ID.
        self.request_id = request_id
        # The trigger ID of the current action. You can use this ID to query the execution result in the gym.actions list of the GetGym response.
        self.trigger_id = trigger_id

    def validate(self):
        if self.gym:
            self.gym.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.gym is not None:
            result['gym'] = self.gym.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.trigger_id is not None:
            result['triggerId'] = self.trigger_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('gym') is not None:
            temp_model = main_models.Gym()
            self.gym = temp_model.from_map(m.get('gym'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('triggerId') is not None:
            self.trigger_id = m.get('triggerId')

        return self

