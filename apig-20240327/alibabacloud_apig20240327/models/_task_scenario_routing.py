# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class TaskScenarioRouting(DaraModel):
    def __init__(
        self,
        fallback_model: main_models.TaskScenarioRoutingFallbackModel = None,
        scenarios: List[main_models.TaskScenarioRoutingScenarios] = None,
    ):
        # The fallback model. This field is required when routing by task scenario. The system automatically binds it to the internal other option.
        self.fallback_model = fallback_model
        # The custom categories for task scenario-based routing. Specify 1 to 10 categories.
        self.scenarios = scenarios

    def validate(self):
        if self.fallback_model:
            self.fallback_model.validate()
        if self.scenarios:
            for v1 in self.scenarios:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fallback_model is not None:
            result['fallbackModel'] = self.fallback_model.to_map()

        result['scenarios'] = []
        if self.scenarios is not None:
            for k1 in self.scenarios:
                result['scenarios'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fallbackModel') is not None:
            temp_model = main_models.TaskScenarioRoutingFallbackModel()
            self.fallback_model = temp_model.from_map(m.get('fallbackModel'))

        self.scenarios = []
        if m.get('scenarios') is not None:
            for k1 in m.get('scenarios'):
                temp_model = main_models.TaskScenarioRoutingScenarios()
                self.scenarios.append(temp_model.from_map(k1))

        return self

class TaskScenarioRoutingScenarios(DaraModel):
    def __init__(
        self,
        code: str = None,
        description: str = None,
        target: main_models.TaskScenarioRoutingScenariosTarget = None,
    ):
        # The category code. This field is required. The code must be 1 to 20 characters in length and cannot be the reserved value other.
        self.code = code
        # The category description. This field is required. The description must be 1 to 100 characters in length.
        self.description = description
        # The target execution model bound to the custom category. This field is required.
        self.target = target

    def validate(self):
        if self.target:
            self.target.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.description is not None:
            result['description'] = self.description

        if self.target is not None:
            result['target'] = self.target.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('target') is not None:
            temp_model = main_models.TaskScenarioRoutingScenariosTarget()
            self.target = temp_model.from_map(m.get('target'))

        return self

class TaskScenarioRoutingScenariosTarget(DaraModel):
    def __init__(
        self,
        model_name: str = None,
        provider: str = None,
        service_id: str = None,
    ):
        # The model name. This field is required when a target is specified. For Bring Your Own Key (BYOK), enter the model name in the service. For system targets, enter the systemModelName from the catalog.
        self.model_name = model_name
        # The provider. For system targets, set this parameter to aigw-system-default and specify the system alias in modelName. The alias is resolved to the actual execution model during publishing. Specify either this parameter or serviceId.
        self.provider = provider
        # The ID of the AI service to which the BYOK model belongs. Specify either this parameter or provider.
        self.service_id = service_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.provider is not None:
            result['provider'] = self.provider

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        return self

class TaskScenarioRoutingFallbackModel(DaraModel):
    def __init__(
        self,
        model_name: str = None,
        provider: str = None,
        service_id: str = None,
    ):
        # The model name. This field is required when a target is specified. For Bring Your Own Key (BYOK), enter the model name in the service. For system targets, enter the systemModelName from the catalog.
        self.model_name = model_name
        # The provider. For system targets, set this parameter to aigw-system-default and specify the system alias in modelName. The alias is resolved to the actual execution model during publishing. Specify either this parameter or serviceId.
        self.provider = provider
        # The ID of the AI service to which the BYOK model belongs. Specify either this parameter or provider.
        self.service_id = service_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.provider is not None:
            result['provider'] = self.provider

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        return self

