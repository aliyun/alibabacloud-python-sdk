# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class ListModelCardsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.ListModelCardsResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code. Returns Ok when the request is successful.
        self.code = code
        # The response data, which contains the list of model cards.
        self.data = data
        # The response message, used to describe the request processing result.
        self.message = message
        # The request ID used to track the call.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListModelCardsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListModelCardsResponseBodyData(DaraModel):
    def __init__(
        self,
        available_paths: List[main_models.ListModelCardsResponseBodyDataAvailablePaths] = None,
        endpoint_schema_version: int = None,
        features: Dict[str, Any] = None,
        media_pricing: main_models.ListModelCardsResponseBodyDataMediaPricing = None,
        meta: main_models.ListModelCardsResponseBodyDataMeta = None,
        model_name: str = None,
        pricing: Dict[str, Any] = None,
        pricing_per_million_tokens: Dict[str, main_models.DataPricingPerMillionTokensValue] = None,
        provider: str = None,
        snapshots: List[Dict[str, Any]] = None,
        source: str = None,
    ):
        # The list of availablePaths for the model card. Each element consists of the path and type members. The API definition does not specify the criteria for availability.
        self.available_paths = available_paths
        # The endpoint declaration version. A value of default or 1 follows the original rules, and 2 uses the confirmed invocation method.
        self.endpoint_schema_version = endpoint_schema_version
        # The feature configuration of the model card. This is a key-value pair mapping structure. The set of keys is not declared in the API definition.
        self.features = features
        # The read-only pricing template. Omitted when no matching metering template is found.
        self.media_pricing = media_pricing
        # The metadata container of the model card. The API definition in this document only declares the description member.
        self.meta = meta
        # The model name, such as qwen-plus.
        self.model_name = model_name
        # The pricing information of the model card. This is a key-value pair mapping structure. The set of keys and billing criteria are not declared in the API definition.
        self.pricing = pricing
        # The default credits unit price per million tokens, grouped by CNY and USD. The unit price for a new model card is previewed in this currency only when modelCardDualCurrencyPricingEnabled returned by GetGateway is true and modelCardDefaultCurrency is present. Unquoted items are omitted, and 0 indicates free.
        self.pricing_per_million_tokens = pricing_per_million_tokens
        # The model provider identifier corresponding to the model card.
        self.provider = provider
        # The list of snapshots for the model card. The array items are mapping structures with undeclared members. The API definition does not specify the snapshot content and generation rules.
        self.snapshots = snapshots
        # The source identifier of the model card. The set of valid values is not declared in the API definition.
        self.source = source

    def validate(self):
        if self.available_paths:
            for v1 in self.available_paths:
                 if v1:
                    v1.validate()
        if self.media_pricing:
            self.media_pricing.validate()
        if self.meta:
            self.meta.validate()
        if self.pricing_per_million_tokens:
            for v1 in self.pricing_per_million_tokens.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['availablePaths'] = []
        if self.available_paths is not None:
            for k1 in self.available_paths:
                result['availablePaths'].append(k1.to_map() if k1 else None)

        if self.endpoint_schema_version is not None:
            result['endpointSchemaVersion'] = self.endpoint_schema_version

        if self.features is not None:
            result['features'] = self.features

        if self.media_pricing is not None:
            result['mediaPricing'] = self.media_pricing.to_map()

        if self.meta is not None:
            result['meta'] = self.meta.to_map()

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.pricing is not None:
            result['pricing'] = self.pricing

        result['pricingPerMillionTokens'] = {}
        if self.pricing_per_million_tokens is not None:
            for k1, v1 in self.pricing_per_million_tokens.items():
                result['pricingPerMillionTokens'][k1] = v1.to_map() if v1 else None

        if self.provider is not None:
            result['provider'] = self.provider

        if self.snapshots is not None:
            result['snapshots'] = self.snapshots

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.available_paths = []
        if m.get('availablePaths') is not None:
            for k1 in m.get('availablePaths'):
                temp_model = main_models.ListModelCardsResponseBodyDataAvailablePaths()
                self.available_paths.append(temp_model.from_map(k1))

        if m.get('endpointSchemaVersion') is not None:
            self.endpoint_schema_version = m.get('endpointSchemaVersion')

        if m.get('features') is not None:
            self.features = m.get('features')

        if m.get('mediaPricing') is not None:
            temp_model = main_models.ListModelCardsResponseBodyDataMediaPricing()
            self.media_pricing = temp_model.from_map(m.get('mediaPricing'))

        if m.get('meta') is not None:
            temp_model = main_models.ListModelCardsResponseBodyDataMeta()
            self.meta = temp_model.from_map(m.get('meta'))

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('pricing') is not None:
            self.pricing = m.get('pricing')

        self.pricing_per_million_tokens = {}
        if m.get('pricingPerMillionTokens') is not None:
            for k1, v1 in m.get('pricingPerMillionTokens').items():
                temp_model = main_models.DataPricingPerMillionTokensValue()
                self.pricing_per_million_tokens[k1] = temp_model.from_map(v1)

        if m.get('provider') is not None:
            self.provider = m.get('provider')

        if m.get('snapshots') is not None:
            self.snapshots = m.get('snapshots')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

class ListModelCardsResponseBodyDataMeta(DaraModel):
    def __init__(
        self,
        description: str = None,
    ):
        # The description text of the model card.
        self.description = description

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        return self

class ListModelCardsResponseBodyDataMediaPricing(DaraModel):
    def __init__(
        self,
        divisors: Dict[str, int] = None,
        kind: str = None,
        labels: Dict[str, str] = None,
        metrics: Dict[str, str] = None,
        mode: str = None,
        note: str = None,
        sources: Dict[str, str] = None,
        tiers: List[str] = None,
        units: Dict[str, str] = None,
    ):
        # Divides the extracted usage by the corresponding divisor to obtain the billable quantity used to calculate credits. The default value is 1.
        self.divisors = divisors
        # The model type corresponding to the template. Valid values: image, video, audio, and text.
        self.kind = kind
        # The display names of the metrics.
        self.labels = labels
        # The key is the metric name used when configuring usageWeights, and the value is the usage field path or extraction method.
        self.metrics = metrics
        # Valid values: sync for synchronous, async for asynchronous, and both for both modes. The actual available modes depend on the published endpoints.
        self.mode = mode
        # The template description.
        self.note = note
        # The source description of the usage or tiers.
        self.sources = sources
        # When tiers exist, metric name:tier is used as the unit price key, preserving the original case. When no tiers exist, only the metric name is used.
        self.tiers = tiers
        # The pricing units of the metrics.
        self.units = units

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.divisors is not None:
            result['divisors'] = self.divisors

        if self.kind is not None:
            result['kind'] = self.kind

        if self.labels is not None:
            result['labels'] = self.labels

        if self.metrics is not None:
            result['metrics'] = self.metrics

        if self.mode is not None:
            result['mode'] = self.mode

        if self.note is not None:
            result['note'] = self.note

        if self.sources is not None:
            result['sources'] = self.sources

        if self.tiers is not None:
            result['tiers'] = self.tiers

        if self.units is not None:
            result['units'] = self.units

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('divisors') is not None:
            self.divisors = m.get('divisors')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('metrics') is not None:
            self.metrics = m.get('metrics')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('note') is not None:
            self.note = m.get('note')

        if m.get('sources') is not None:
            self.sources = m.get('sources')

        if m.get('tiers') is not None:
            self.tiers = m.get('tiers')

        if m.get('units') is not None:
            self.units = m.get('units')

        return self

class ListModelCardsResponseBodyDataAvailablePaths(DaraModel):
    def __init__(
        self,
        convert_to: str = None,
        path: str = None,
        type: str = None,
    ):
        # Specify /v1/chat/completions only during the conversion of new Messages.
        self.convert_to = convert_to
        # The request path of the API.
        self.path = path
        # The type identifier of this availablePaths record. The set of valid values is not declared in the API definition.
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

