# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class PreviewAiModelSourceModelEndpointsRequest(DaraModel):
    def __init__(
        self,
        address: str = None,
        gateway_id: str = None,
        model_card_ids: List[str] = None,
        model_names: List[str] = None,
        model_source_id: str = None,
        provider: str = None,
        service_id: str = None,
    ):
        # The service address in the draft, excluding credentials.
        self.address = address
        # The ID of the gateway used by the wizard.
        self.gateway_id = gateway_id
        # The model card IDs for proactive synchronization. Specify either this parameter or model names.
        self.model_card_ids = model_card_ids
        # The model names used when creating or appending models. Specify either this parameter or model card IDs.
        self.model_names = model_names
        # The ID of the bound model source.
        self.model_source_id = model_source_id
        # The provider in the draft.
        self.provider = provider
        # The ID of the existing service.
        self.service_id = service_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.model_card_ids is not None:
            result['modelCardIds'] = self.model_card_ids

        if self.model_names is not None:
            result['modelNames'] = self.model_names

        if self.model_source_id is not None:
            result['modelSourceId'] = self.model_source_id

        if self.provider is not None:
            result['provider'] = self.provider

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('modelCardIds') is not None:
            self.model_card_ids = m.get('modelCardIds')

        if m.get('modelNames') is not None:
            self.model_names = m.get('modelNames')

        if m.get('modelSourceId') is not None:
            self.model_source_id = m.get('modelSourceId')

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        return self

