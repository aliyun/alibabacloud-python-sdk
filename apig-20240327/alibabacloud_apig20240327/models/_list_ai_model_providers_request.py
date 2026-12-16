# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAiModelProvidersRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        include_task_scenario_models: bool = None,
        page_number: int = None,
        page_size: int = None,
        provider: str = None,
    ):
        # The ID of the AI gateway instance. The target instance must exist, belong to the current account, and be of the AI gateway type.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # Specifies whether to return the system model aliases available to the current customer and their supported protocol paths.
        self.include_task_scenario_models = include_task_scenario_models
        # The page number. Default value: 1. The value must be greater than or equal to 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Valid values: 1 to 500.
        self.page_size = page_size
        # The fuzzy match condition for the model provider identifier. If left empty, all model providers under the current gateway are queried.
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

        if self.include_task_scenario_models is not None:
            result['includeTaskScenarioModels'] = self.include_task_scenario_models

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.provider is not None:
            result['provider'] = self.provider

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('includeTaskScenarioModels') is not None:
            self.include_task_scenario_models = m.get('includeTaskScenarioModels')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        return self

