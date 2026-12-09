# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLJobAgentServiceConfig(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        env: List[main_models.RLJobAgentServiceEnvVar] = None,
    ):
        # Specifies whether to enable the associated AgentService for the job. Default value: false.
        self.enable = enable
        # The list of name-value environment variables. You cannot override platform-reserved variables. The GetRLJob operation returns an asterisk (*) for the values of E2B_API_KEY and platform-specified credentials, and keeps other values unchanged. Automatic masking is not guaranteed for all custom sensitive values.
        self.env = env

    def validate(self):
        if self.env:
            for v1 in self.env:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['Enable'] = self.enable

        result['Env'] = []
        if self.env is not None:
            for k1 in self.env:
                result['Env'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        self.env = []
        if m.get('Env') is not None:
            for k1 in m.get('Env'):
                temp_model = main_models.RLJobAgentServiceEnvVar()
                self.env.append(temp_model.from_map(k1))

        return self

