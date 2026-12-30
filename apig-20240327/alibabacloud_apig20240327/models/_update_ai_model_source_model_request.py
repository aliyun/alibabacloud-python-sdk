# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateAiModelSourceModelRequest(DaraModel):
    def __init__(
        self,
        available_paths: List[main_models.UpdateAiModelSourceModelRequestAvailablePaths] = None,
        credit: main_models.UpdateAiModelSourceModelRequestCredit = None,
        endpoint_schema_version: int = None,
        expected_endpoint_basis: str = None,
        expected_version: int = None,
        features: Dict[str, Any] = None,
        meta: main_models.UpdateAiModelSourceModelRequestMeta = None,
        model_name: str = None,
    ):
        # The protocols and invocation paths supported by the model.
        self.available_paths = available_paths
        # The credit pricing configuration for the model.
        self.credit = credit
        # The endpoint declaration version. If omitted or set to 1, the original rules are used. If set to 2, the confirmed invocation method is used.
        self.endpoint_schema_version = endpoint_schema_version
        # The confirmation basis returned in the preview after binding the model source. Submit this together with the complete endpoint list when using the new declaration version.
        self.expected_endpoint_basis = expected_endpoint_basis
        # The expected object version. Use the version returned by the most recent query.
        # 
        # This parameter is required.
        self.expected_version = expected_version
        # The set of capabilities declared by the model. The key is the capability name, and the value indicates whether the capability is supported.
        self.features = features
        # The token limits and input and output modality information of the model.
        self.meta = meta
        # The actual model name used by the upstream service.
        self.model_name = model_name

    def validate(self):
        if self.available_paths:
            for v1 in self.available_paths:
                 if v1:
                    v1.validate()
        if self.credit:
            self.credit.validate()
        if self.meta:
            self.meta.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['availablePaths'] = []
        if self.available_paths is not None:
            for k1 in self.available_paths:
                result['availablePaths'].append(k1.to_map() if k1 else None)

        if self.credit is not None:
            result['credit'] = self.credit.to_map()

        if self.endpoint_schema_version is not None:
            result['endpointSchemaVersion'] = self.endpoint_schema_version

        if self.expected_endpoint_basis is not None:
            result['expectedEndpointBasis'] = self.expected_endpoint_basis

        if self.expected_version is not None:
            result['expectedVersion'] = self.expected_version

        if self.features is not None:
            result['features'] = self.features

        if self.meta is not None:
            result['meta'] = self.meta.to_map()

        if self.model_name is not None:
            result['modelName'] = self.model_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.available_paths = []
        if m.get('availablePaths') is not None:
            for k1 in m.get('availablePaths'):
                temp_model = main_models.UpdateAiModelSourceModelRequestAvailablePaths()
                self.available_paths.append(temp_model.from_map(k1))

        if m.get('credit') is not None:
            temp_model = main_models.UpdateAiModelSourceModelRequestCredit()
            self.credit = temp_model.from_map(m.get('credit'))

        if m.get('endpointSchemaVersion') is not None:
            self.endpoint_schema_version = m.get('endpointSchemaVersion')

        if m.get('expectedEndpointBasis') is not None:
            self.expected_endpoint_basis = m.get('expectedEndpointBasis')

        if m.get('expectedVersion') is not None:
            self.expected_version = m.get('expectedVersion')

        if m.get('features') is not None:
            self.features = m.get('features')

        if m.get('meta') is not None:
            temp_model = main_models.UpdateAiModelSourceModelRequestMeta()
            self.meta = temp_model.from_map(m.get('meta'))

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        return self

class UpdateAiModelSourceModelRequestMeta(DaraModel):
    def __init__(
        self,
        max_input_tokens: int = None,
        max_output_tokens: int = None,
        max_tokens: int = None,
        media_metering: main_models.UpdateAiModelSourceModelRequestMetaMediaMetering = None,
        media_template: str = None,
        supported_input_modalities: List[str] = None,
        supported_output_modalities: List[str] = None,
        usage_weights: Dict[str, int] = None,
    ):
        # The maximum number of input tokens supported by the model.
        self.max_input_tokens = max_input_tokens
        # The maximum number of output tokens supported by the model.
        self.max_output_tokens = max_output_tokens
        # The maximum number of context tokens supported by the model.
        self.max_tokens = max_tokens
        # The custom metering rules for out-of-catalog models. Both mediaTemplate and usageWeights must be configured.
        self.media_metering = media_metering
        # The standard model name from the same provider reused for out-of-catalog models. Use this together with usageWeights. Omit this for standard models.
        self.media_template = media_template
        # The input modalities supported by the model.
        self.supported_input_modalities = supported_input_modalities
        # The output modalities supported by the model.
        self.supported_output_modalities = supported_output_modalities
        # The itemized unit prices. The key is the metric name or "metric name:tier", and the value is an integer from 0 to 1000000000000, in millionths of a credit.
        self.usage_weights = usage_weights

    def validate(self):
        if self.media_metering:
            self.media_metering.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_input_tokens is not None:
            result['maxInputTokens'] = self.max_input_tokens

        if self.max_output_tokens is not None:
            result['maxOutputTokens'] = self.max_output_tokens

        if self.max_tokens is not None:
            result['maxTokens'] = self.max_tokens

        if self.media_metering is not None:
            result['mediaMetering'] = self.media_metering.to_map()

        if self.media_template is not None:
            result['mediaTemplate'] = self.media_template

        if self.supported_input_modalities is not None:
            result['supportedInputModalities'] = self.supported_input_modalities

        if self.supported_output_modalities is not None:
            result['supportedOutputModalities'] = self.supported_output_modalities

        if self.usage_weights is not None:
            result['usageWeights'] = self.usage_weights

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxInputTokens') is not None:
            self.max_input_tokens = m.get('maxInputTokens')

        if m.get('maxOutputTokens') is not None:
            self.max_output_tokens = m.get('maxOutputTokens')

        if m.get('maxTokens') is not None:
            self.max_tokens = m.get('maxTokens')

        if m.get('mediaMetering') is not None:
            temp_model = main_models.UpdateAiModelSourceModelRequestMetaMediaMetering()
            self.media_metering = temp_model.from_map(m.get('mediaMetering'))

        if m.get('mediaTemplate') is not None:
            self.media_template = m.get('mediaTemplate')

        if m.get('supportedInputModalities') is not None:
            self.supported_input_modalities = m.get('supportedInputModalities')

        if m.get('supportedOutputModalities') is not None:
            self.supported_output_modalities = m.get('supportedOutputModalities')

        if m.get('usageWeights') is not None:
            self.usage_weights = m.get('usageWeights')

        return self

class UpdateAiModelSourceModelRequestMetaMediaMetering(DaraModel):
    def __init__(
        self,
        labels: Dict[str, str] = None,
        program: Dict[str, Any] = None,
        tiers: List[str] = None,
        units: Dict[str, str] = None,
    ):
        # The display name for each metering metric. The key must match the metric name in dimensions.
        self.labels = labels
        # Submit a JSON object and retain the original field names and nested structure of the rules. strategy specifies the reservation method. dimensions defines the actual usage actual and the on-demand estimated usage estimate by metric. For fixed reservation, use fixed_micros, in millionths of a credit.
        self.program = program
        # The custom pricing tiers. Omit this if there are no tiers.
        self.tiers = tiers
        # The pricing unit for each metering metric. The key must match the metric name in dimensions.
        self.units = units

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.labels is not None:
            result['labels'] = self.labels

        if self.program is not None:
            result['program'] = self.program

        if self.tiers is not None:
            result['tiers'] = self.tiers

        if self.units is not None:
            result['units'] = self.units

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('program') is not None:
            self.program = m.get('program')

        if m.get('tiers') is not None:
            self.tiers = m.get('tiers')

        if m.get('units') is not None:
            self.units = m.get('units')

        return self

class UpdateAiModelSourceModelRequestCredit(DaraModel):
    def __init__(
        self,
        cache_cost: float = None,
        input_cost: float = None,
        output_cost: float = None,
        type: str = None,
    ):
        # The number of credits per million cached input tokens. This must be a non-negative number. A value of 0 indicates that the cached input is free of charge.
        self.cache_cost = cache_cost
        # The number of credits per million input tokens. This must be a non-negative number. A value of 0 indicates that the input is free of charge.
        self.input_cost = input_cost
        # The number of credits per million output tokens. This must be a non-negative number. A value of 0 indicates that the output is free of charge.
        self.output_cost = output_cost
        # The pricing method. Valid values: fixed (fixed credit pricing).
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_cost is not None:
            result['cacheCost'] = self.cache_cost

        if self.input_cost is not None:
            result['inputCost'] = self.input_cost

        if self.output_cost is not None:
            result['outputCost'] = self.output_cost

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cacheCost') is not None:
            self.cache_cost = m.get('cacheCost')

        if m.get('inputCost') is not None:
            self.input_cost = m.get('inputCost')

        if m.get('outputCost') is not None:
            self.output_cost = m.get('outputCost')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateAiModelSourceModelRequestAvailablePaths(DaraModel):
    def __init__(
        self,
        convert_to: str = None,
        path: str = None,
        type: str = None,
    ):
        # Specify /v1/chat/completions only when converting to the new Messages format.
        self.convert_to = convert_to
        # The invocation path of the model.
        self.path = path
        # The protocol type used by the invocation path.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_to is not None:
            result['convertTo'] = self.convert_to

        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('convertTo') is not None:
            self.convert_to = m.get('convertTo')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

