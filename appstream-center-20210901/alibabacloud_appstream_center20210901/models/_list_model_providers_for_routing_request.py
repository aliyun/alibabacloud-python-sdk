# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListModelProvidersForRoutingRequest(DaraModel):
    def __init__(
        self,
        routing_scene: str = None,
    ):
        # The routing scenario. This parameter is case-sensitive. Valid values: Chat and VideoGeneration.
        # 
        # This parameter is required.
        self.routing_scene = routing_scene

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.routing_scene is not None:
            result['RoutingScene'] = self.routing_scene

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RoutingScene') is not None:
            self.routing_scene = m.get('RoutingScene')

        return self

