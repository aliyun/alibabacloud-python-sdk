# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class AskDlfUsageSummary(DaraModel):
    def __init__(
        self,
        data_as_of: int = None,
        groups: List[main_models.AskDlfUsageSummaryGroups] = None,
    ):
        # The time of this query, in UNIX milliseconds.
        # 
        # This parameter is required.
        self.data_as_of = data_as_of
        # The grouping details of the confirmed usage.
        # 
        # This parameter is required.
        self.groups = groups

    def validate(self):
        if self.groups:
            for v1 in self.groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_as_of is not None:
            result['dataAsOf'] = self.data_as_of

        result['groups'] = []
        if self.groups is not None:
            for k1 in self.groups:
                result['groups'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataAsOf') is not None:
            self.data_as_of = m.get('dataAsOf')

        self.groups = []
        if m.get('groups') is not None:
            for k1 in m.get('groups'):
                temp_model = main_models.AskDlfUsageSummaryGroups()
                self.groups.append(temp_model.from_map(k1))

        return self



class AskDlfUsageSummaryGroups(DaraModel):
    def __init__(
        self,
        cache_creation_tokens: str = None,
        cache_mode: str = None,
        cached_tokens: str = None,
        date: str = None,
        deployment_scope: str = None,
        image_tokens: str = None,
        input_tier: str = None,
        input_tokens: str = None,
        model: str = None,
        output_tokens: str = None,
        protocol: str = None,
        provider_region: str = None,
        regular_input_tokens: str = None,
        request_count: str = None,
        source_system: str = None,
        text_tokens: str = None,
        usage_scene: str = None,
    ):
        # The number of cache creation input tokens, as a decimal integer string. This field can be empty if unknown.
        self.cache_creation_tokens = cache_creation_tokens
        # The cache mode.
        self.cache_mode = cache_mode
        # The number of cache hit input tokens, as a decimal integer string. This field can be empty if unknown.
        self.cached_tokens = cached_tokens
        # The calendar day in UTC+8 when grouped by day, in the YYYY-MM-DD format.
        self.date = date
        # The deployment scope of Model Studio.
        self.deployment_scope = deployment_scope
        # The number of image input tokens, as a decimal integer string. This field can be empty if unknown.
        self.image_tokens = image_tokens
        # The input volume range for a single call.
        self.input_tier = input_tier
        # The total number of input tokens, as a decimal integer string. This field can be empty if unknown.
        self.input_tokens = input_tokens
        # The model name in the response. If omitted, the requested model name is used.
        self.model = model
        # The number of output tokens, as a decimal integer string. This field can be empty if unknown.
        self.output_tokens = output_tokens
        # The protocol used for the call.
        self.protocol = protocol
        # The region of the Model Studio service.
        self.provider_region = provider_region
        # The number of regular input tokens, as a decimal integer string. This field can be empty if unknown.
        self.regular_input_tokens = regular_input_tokens
        # The number of confirmed calls for this group, as a decimal integer string.
        self.request_count = request_count
        # The service source that uses Model Studio.
        self.source_system = source_system
        # The number of text input tokens, as a decimal integer string. This field can be empty if unknown.
        self.text_tokens = text_tokens
        # The usage scenario returned when grouped by scenario, or UNCLASSIFIED if unclassified.
        self.usage_scene = usage_scene

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_creation_tokens is not None:
            result['cacheCreationTokens'] = self.cache_creation_tokens

        if self.cache_mode is not None:
            result['cacheMode'] = self.cache_mode

        if self.cached_tokens is not None:
            result['cachedTokens'] = self.cached_tokens

        if self.date is not None:
            result['date'] = self.date

        if self.deployment_scope is not None:
            result['deploymentScope'] = self.deployment_scope

        if self.image_tokens is not None:
            result['imageTokens'] = self.image_tokens

        if self.input_tier is not None:
            result['inputTier'] = self.input_tier

        if self.input_tokens is not None:
            result['inputTokens'] = self.input_tokens

        if self.model is not None:
            result['model'] = self.model

        if self.output_tokens is not None:
            result['outputTokens'] = self.output_tokens

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.provider_region is not None:
            result['providerRegion'] = self.provider_region

        if self.regular_input_tokens is not None:
            result['regularInputTokens'] = self.regular_input_tokens

        if self.request_count is not None:
            result['requestCount'] = self.request_count

        if self.source_system is not None:
            result['sourceSystem'] = self.source_system

        if self.text_tokens is not None:
            result['textTokens'] = self.text_tokens

        if self.usage_scene is not None:
            result['usageScene'] = self.usage_scene

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cacheCreationTokens') is not None:
            self.cache_creation_tokens = m.get('cacheCreationTokens')

        if m.get('cacheMode') is not None:
            self.cache_mode = m.get('cacheMode')

        if m.get('cachedTokens') is not None:
            self.cached_tokens = m.get('cachedTokens')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('deploymentScope') is not None:
            self.deployment_scope = m.get('deploymentScope')

        if m.get('imageTokens') is not None:
            self.image_tokens = m.get('imageTokens')

        if m.get('inputTier') is not None:
            self.input_tier = m.get('inputTier')

        if m.get('inputTokens') is not None:
            self.input_tokens = m.get('inputTokens')

        if m.get('model') is not None:
            self.model = m.get('model')

        if m.get('outputTokens') is not None:
            self.output_tokens = m.get('outputTokens')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('providerRegion') is not None:
            self.provider_region = m.get('providerRegion')

        if m.get('regularInputTokens') is not None:
            self.regular_input_tokens = m.get('regularInputTokens')

        if m.get('requestCount') is not None:
            self.request_count = m.get('requestCount')

        if m.get('sourceSystem') is not None:
            self.source_system = m.get('sourceSystem')

        if m.get('textTokens') is not None:
            self.text_tokens = m.get('textTokens')

        if m.get('usageScene') is not None:
            self.usage_scene = m.get('usageScene')

        return self

