# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateAiModelCardResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateAiModelCardResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code.
        self.code = code
        # The model card information returned upon successful creation.
        self.data = data
        # The response message.
        self.message = message
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CreateAiModelCardResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class CreateAiModelCardResponseBodyData(DaraModel):
    def __init__(
        self,
        available_paths: List[main_models.CreateAiModelCardResponseBodyDataAvailablePaths] = None,
        credit: main_models.CreateAiModelCardResponseBodyDataCredit = None,
        features: Dict[str, Any] = None,
        gateway_id: str = None,
        meta: main_models.CreateAiModelCardResponseBodyDataMeta = None,
        model_card_id: str = None,
        model_name: str = None,
        model_provider: str = None,
        source: str = None,
        update_time: str = None,
    ):
        # The list of invocation paths supported by the model.
        self.available_paths = available_paths
        # The credit billing information of the model.
        self.credit = credit
        # The model feature switches.
        self.features = features
        # The instance ID of the AI gateway to which the model card belongs.
        self.gateway_id = gateway_id
        # The token limits and input and output modality information of the model.
        self.meta = meta
        # The model card ID.
        self.model_card_id = model_card_id
        # The model name.
        self.model_name = model_name
        # The identifier of the model provider.
        self.model_provider = model_provider
        # The source of the model card. The current value is user.
        self.source = source
        # The last update time of the model card, in the yyyy-MM-dd HH:mm:ss format.
        self.update_time = update_time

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

        if self.features is not None:
            result['features'] = self.features

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.meta is not None:
            result['meta'] = self.meta.to_map()

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.model_provider is not None:
            result['modelProvider'] = self.model_provider

        if self.source is not None:
            result['source'] = self.source

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.available_paths = []
        if m.get('availablePaths') is not None:
            for k1 in m.get('availablePaths'):
                temp_model = main_models.CreateAiModelCardResponseBodyDataAvailablePaths()
                self.available_paths.append(temp_model.from_map(k1))

        if m.get('credit') is not None:
            temp_model = main_models.CreateAiModelCardResponseBodyDataCredit()
            self.credit = temp_model.from_map(m.get('credit'))

        if m.get('features') is not None:
            self.features = m.get('features')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('meta') is not None:
            temp_model = main_models.CreateAiModelCardResponseBodyDataMeta()
            self.meta = temp_model.from_map(m.get('meta'))

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('modelProvider') is not None:
            self.model_provider = m.get('modelProvider')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class CreateAiModelCardResponseBodyDataMeta(DaraModel):
    def __init__(
        self,
        max_input_tokens: int = None,
        max_output_tokens: int = None,
        max_tokens: int = None,
        media_metering: main_models.CreateAiModelCardResponseBodyDataMetaMediaMetering = None,
        media_template: str = None,
        supported_input_modalities: List[str] = None,
        supported_output_modalities: List[str] = None,
        usage_weights: Dict[str, int] = None,
    ):
        # The maximum number of input tokens supported by the model.
        self.max_input_tokens = max_input_tokens
        # The maximum number of output tokens supported by the model.
        self.max_output_tokens = max_output_tokens
        # The maximum total number of context tokens supported by the model.
        self.max_tokens = max_tokens
        # The custom metering rules for out-of-catalog models. Both mediaTemplate and usageWeights must be configured.
        self.media_metering = media_metering
        # The standard model name of the same provider reused for out-of-catalog models. Use this parameter together with usageWeights. Omit this parameter for standard models.
        self.media_template = media_template
        # The list of input modalities supported by the model.
        self.supported_input_modalities = supported_input_modalities
        # The list of output modalities supported by the model.
        self.supported_output_modalities = supported_output_modalities
        # The itemized unit prices. The key is the metric name or "metric name:tier", and the value is an integer from 0 to 1,000,000,000,000, in millionths of a Credit.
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
            temp_model = main_models.CreateAiModelCardResponseBodyDataMetaMediaMetering()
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

class CreateAiModelCardResponseBodyDataMetaMediaMetering(DaraModel):
    def __init__(
        self,
        labels: Dict[str, str] = None,
        program: Dict[str, Any] = None,
        tiers: List[str] = None,
        units: Dict[str, str] = None,
    ):
        # The display name of each metering metric. The key must be consistent with the metric name in dimensions.
        self.labels = labels
        # The custom usage extraction rules. Submit a JSON object and retain the original field names and nested structure of the rules. The strategy field specifies the reservation method. The dimensions field defines the actual usage as actual and the on-demand estimated usage as estimate based on metrics. For fixed reservation, use fixed_micros, in millionths of a Credit.
        self.program = program
        # The custom pricing tiers. Omit this parameter if no tiers are defined.
        self.tiers = tiers
        # The pricing unit of each metering metric. The key must be consistent with the metric name in dimensions.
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

class CreateAiModelCardResponseBodyDataCredit(DaraModel):
    def __init__(
        self,
        cache_cost: float = None,
        input_cost: float = None,
        output_cost: float = None,
        type: str = None,
    ):
        # The cache hit token cost, in Credits per million tokens.
        self.cache_cost = cache_cost
        # The input token cost, in Credits per million tokens.
        self.input_cost = input_cost
        # The output token cost, in Credits per million tokens.
        self.output_cost = output_cost
        # The billing type. The current value is fixed.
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

class CreateAiModelCardResponseBodyDataAvailablePaths(DaraModel):
    def __init__(
        self,
        path: str = None,
        type: str = None,
    ):
        # The model invocation path.
        self.path = path
        # The protocol type corresponding to the path.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

