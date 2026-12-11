# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class UpdateGymResponseBody(DaraModel):
    def __init__(
        self,
        gym: main_models.Gym = None,
        request_id: str = None,
    ):
        # The updated gym resource. The assets are omitted.
        self.gym = gym
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.gym:
            self.gym.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gym is not None:
            result['gym'] = self.gym.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gym') is not None:
            temp_model = main_models.Gym()
            self.gym = temp_model.from_map(m.get('gym'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

