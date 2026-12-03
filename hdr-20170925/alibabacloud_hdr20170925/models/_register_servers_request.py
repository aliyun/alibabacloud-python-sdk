# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterServersRequest(DaraModel):
    def __init__(
        self,
        agent_port: int = None,
        server_instances_info: str = None,
        site_pair_id: str = None,
    ):
        # Agent service port. Default is 9080.
        self.agent_port = agent_port
        # Server registration information
        self.server_instances_info = server_instances_info
        # Site pair ID
        self.site_pair_id = site_pair_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_port is not None:
            result['AgentPort'] = self.agent_port

        if self.server_instances_info is not None:
            result['ServerInstancesInfo'] = self.server_instances_info

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPort') is not None:
            self.agent_port = m.get('AgentPort')

        if m.get('ServerInstancesInfo') is not None:
            self.server_instances_info = m.get('ServerInstancesInfo')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

