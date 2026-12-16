# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListAgentModelsResponseBody(DaraModel):
    def __init__(
        self,
        default_model_id: str = None,
        max_results: int = None,
        models: List[main_models.ListAgentModelsResponseBodyModels] = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The recommended value for regular chat models available to the current caller and region. This is not the saved default model for the workspace, nor the current model for the session. This field is not returned when no regular models are available.
        self.default_model_id = default_model_id
        # The actual maximum page size.
        self.max_results = max_results
        # The authorized and enabled chat and Fast candidates on the current page.
        self.models = models
        # This field is omitted on the last page.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.models:
            for v1 in self.models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_model_id is not None:
            result['DefaultModelId'] = self.default_model_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        result['Models'] = []
        if self.models is not None:
            for k1 in self.models:
                result['Models'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultModelId') is not None:
            self.default_model_id = m.get('DefaultModelId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        self.models = []
        if m.get('Models') is not None:
            for k1 in m.get('Models'):
                temp_model = main_models.ListAgentModelsResponseBodyModels()
                self.models.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentModelsResponseBodyModels(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        is_default_fast_model: bool = None,
        model_id: str = None,
        reasoning: main_models.ListAgentModelsResponseBodyModelsReasoning = None,
    ):
        # The model display name.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Returns the isDefaultFastModel Boolean value of the model in the current governance directory as is, without additionally inferring independent Fast models. This flag does not indicate that the model is exclusively for Fast use, nor does it indicate that it cannot be used for regular sessions.
        # 
        # This parameter is required.
        self.is_default_fast_model = is_default_fast_model
        # The model identifier. You can directly specify a known valid model to create a session without calling this list first. The actual availability is subject to validation by the session API.
        # 
        # This parameter is required.
        self.model_id = model_id
        # Returned based on the current model, invocation protocol, and capability declaration. Unknown does not mean unsupported.
        # 
        # This parameter is required.
        self.reasoning = reasoning

    def validate(self):
        if self.reasoning:
            self.reasoning.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.is_default_fast_model is not None:
            result['IsDefaultFastModel'] = self.is_default_fast_model

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.reasoning is not None:
            result['Reasoning'] = self.reasoning.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('IsDefaultFastModel') is not None:
            self.is_default_fast_model = m.get('IsDefaultFastModel')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Reasoning') is not None:
            temp_model = main_models.ListAgentModelsResponseBodyModelsReasoning()
            self.reasoning = temp_model.from_map(m.get('Reasoning'))

        return self

class ListAgentModelsResponseBodyModelsReasoning(DaraModel):
    def __init__(
        self,
        can_disable: bool = None,
        default_effort: str = None,
        efforts: List[str] = None,
        status: str = None,
        supported: bool = None,
    ):
        # Specifies whether thinking can be disabled. Returned only when this capability is confirmed. A value of true allows using none to disable thinking, and a value of false indicates that thinking cannot be disabled. Absence of this field indicates that it is undeclared and cannot be inferred as false.
        self.can_disable = can_disable
        # Returned only when an authoritative default tier is declared, and the value must be one of the values in Efforts. Absence of this field does not mean that thinking is disabled.
        self.default_effort = default_effort
        # Returns only the tiers actually supported by the current model. For models that are known to support thinking but can only toggle it on or off, this field can be omitted or return an empty array. none and default are control values, not depth tiers.
        self.efforts = efforts
        # A value of known indicates that the capability is confirmed. A value of unknown indicates that an authoritative declaration is currently missing. In this case, only Status is returned, and no inference is made about support or tiers.
        # 
        # This parameter is required.
        self.status = status
        # Specifies whether thinking is supported. Returned when the status is known. A value of false indicates that thinking is confirmed to be unsupported. This field is not returned when the status is unknown.
        self.supported = supported

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.can_disable is not None:
            result['CanDisable'] = self.can_disable

        if self.default_effort is not None:
            result['DefaultEffort'] = self.default_effort

        if self.efforts is not None:
            result['Efforts'] = self.efforts

        if self.status is not None:
            result['Status'] = self.status

        if self.supported is not None:
            result['Supported'] = self.supported

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CanDisable') is not None:
            self.can_disable = m.get('CanDisable')

        if m.get('DefaultEffort') is not None:
            self.default_effort = m.get('DefaultEffort')

        if m.get('Efforts') is not None:
            self.efforts = m.get('Efforts')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Supported') is not None:
            self.supported = m.get('Supported')

        return self

