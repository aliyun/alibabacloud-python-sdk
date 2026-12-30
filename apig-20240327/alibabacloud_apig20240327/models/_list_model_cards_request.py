# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListModelCardsRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        provider: str = None,
    ):
        # The target gateway ID. Specifies the gateway for which to query model cards.
        self.gateway_id = gateway_id
        # The model provider identifier, used to filter model cards by model provider.
        self.provider = provider

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.provider is not None:
            result['provider'] = self.provider

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        return self

