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
        # The recommended regular chat model available to the current caller in the current region. This recommendation is independent of the workspace\"s saved default model and the session\"s current model. The field is omitted if no regular chat model is available.
        self.default_model_id = default_model_id
        # The actual maximum page size.
        self.max_results = max_results
        # The chat and Fast candidate models on this page that are enabled and authorized for use.
        self.models = models
        # The token for the next page. This field is omitted on the last page.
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
        # The display name of the model.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The model\"s `isDefaultFastModel` Boolean value, taken directly from the current governance directory. The API does not infer a separate Fast model. This flag alone does not determine whether the model can be used in regular sessions.
        # 
        # This parameter is required.
        self.is_default_fast_model = is_default_fast_model
        # The model identifier. You can specify a known valid model when creating a session without calling this operation first. The session API validates whether the model is available for use.
        # 
        # This parameter is required.
        self.model_id = model_id
        # Reasoning capabilities for the current model, invocation protocol, and declared capabilities. When support is unknown, whether the model supports reasoning is unconfirmed.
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
        # This field is returned only when the capability is confirmed. A value of `true` means you can use `none` to disable reasoning. A value of `false` means reasoning cannot be disabled. If the field is omitted, the capability is undeclared.
        self.can_disable = can_disable
        # The default reasoning effort level. This field is returned only when an authoritative declaration specifies a default level, and its value is one of the entries in `Efforts`. If the field is omitted, you cannot infer whether reasoning is disabled.
        self.default_effort = default_effort
        # The reasoning effort levels supported by the current model. For models that support reasoning only as an on or off setting, the field may be omitted or returned as an empty array. The control values `none` and `default` are excluded from the effort levels.
        self.efforts = efforts
        # The capability confirmation status. A value of `known` means the capability is confirmed. A value of `unknown` means no authoritative declaration is available. In that case, the response returns only `Status` for the reasoning capability, leaving support and effort levels undetermined.
        # 
        # This parameter is required.
        self.status = status
        # Indicates whether the model supports reasoning. This field is returned when `Status` is `known`. A value of `false` means the model is confirmed to lack reasoning support. The field is omitted when `Status` is `unknown`.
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

