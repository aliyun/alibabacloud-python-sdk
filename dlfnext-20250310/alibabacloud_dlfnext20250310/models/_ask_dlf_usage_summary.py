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
        # 本次查询时间，Unix 毫秒。
        # 
        # This parameter is required.
        self.data_as_of = data_as_of
        # 已确认用量的分组明细。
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
        # 缓存写入输入 Token，十进制整数字符串。未知时可为空。
        self.cache_creation_tokens = cache_creation_tokens
        # 缓存模式。
        self.cache_mode = cache_mode
        # 缓存命中输入 Token，十进制整数字符串。未知时可为空。
        self.cached_tokens = cached_tokens
        # 按日分组时返回 UTC+8 的自然日，格式为 YYYY-MM-DD。
        self.date = date
        # 百炼部署范围。
        self.deployment_scope = deployment_scope
        # 图像输入 Token，十进制整数字符串。未知时可为空。
        self.image_tokens = image_tokens
        # 单次调用的输入量区间。
        self.input_tier = input_tier
        # 总输入 Token，十进制整数字符串。未知时可为空。
        self.input_tokens = input_tokens
        # 回包模型名，缺省时使用请求模型名。
        self.model = model
        # 输出 Token，十进制整数字符串。未知时可为空。
        self.output_tokens = output_tokens
        # 调用协议。
        self.protocol = protocol
        # 百炼服务地域。
        self.provider_region = provider_region
        # 普通输入 Token，十进制整数字符串，未知时可为空。
        self.regular_input_tokens = regular_input_tokens
        # 此分组的确认调用次数，十进制整数字符串。
        self.request_count = request_count
        # 使用百炼的服务来源。
        self.source_system = source_system
        # 文本输入 Token，十进制整数字符串。未知时可为空。
        self.text_tokens = text_tokens
        # 按场景分组时返回业务场景，未分类返回 UNCLASSIFIED。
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

