# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListModelTemplatesShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_platform: str = None,
        agent_platform_list: List[str] = None,
        agent_provider: str = None,
        agent_provider_list: List[str] = None,
        biz_type: int = None,
        has_model: bool = None,
        include_system_default_group: bool = None,
        language: str = None,
        model_template_id_list_shrink: str = None,
        name: str = None,
        page_number: int = None,
        page_size: int = None,
        ref_scope: str = None,
        source: str = None,
    ):
        # The agent platform.
        self.agent_platform = agent_platform
        # The list of agent platforms. This parameter supports Common. If both AgentPlatform and this list are specified, AgentPlatform takes precedence and this list is ignored. If no platform filter is specified, ENTERPRISE is used by default, and you must explicitly include COMMON to query Common model groups. If you also filter by provider, set the value to Common.
        self.agent_platform_list = agent_platform_list
        # The name of the agent provider.
        self.agent_provider = agent_provider
        # The list of agent providers. This parameter supports Common. If both AgentProvider and this list are specified, AgentProvider takes precedence and this list is ignored. You must explicitly include COMMON in the platform filter when querying Common model groups.
        self.agent_provider_list = agent_provider_list
        # The business type.
        # 
        # This parameter is required.
        self.biz_type = biz_type
        # Specifies whether a model is configured in the group.
        self.has_model = has_model
        # Specifies whether to include the system default group when querying User in the Enterprise and Commercial Edition COMMON or Common authorization list. Default value: false. Matched default groups are ranked after all tenant-created groups.
        self.include_system_default_group = include_system_default_group
        # The display language for the names and descriptions of system default groups. This parameter is also used for name-based searches. Valid values: zh-CN, en-US, ja-JP, and zh-TW. If this parameter is not specified or an unsupported value is provided, Simplified Chinese is used.
        self.language = language
        # The list of template group IDs to filter.
        self.model_template_id_list_shrink = model_template_id_list_shrink
        # The name of the model group. Fuzzy match is supported.
        self.name = name
        # The page number. Pages start from 1. Specifying 0 or 1 returns the same result.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The authorization scope filter. Valid values: ALL_USER, USER_MIXED, and RESOURCE_MIXED in strict uppercase. Case variants and unknown values return an InvalidParameter error. If this parameter is not specified, no filtering is applied. Unlike the create and update operations, RESOURCE_MIXED is allowed in filter scenarios to filter non-Common model groups.
        self.ref_scope = ref_scope
        # The template source filter. Valid values: User for tenant-created templates (default if not specified) and System for system-preset templates.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_platform is not None:
            result['AgentPlatform'] = self.agent_platform

        if self.agent_platform_list is not None:
            result['AgentPlatformList'] = self.agent_platform_list

        if self.agent_provider is not None:
            result['AgentProvider'] = self.agent_provider

        if self.agent_provider_list is not None:
            result['AgentProviderList'] = self.agent_provider_list

        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.has_model is not None:
            result['HasModel'] = self.has_model

        if self.include_system_default_group is not None:
            result['IncludeSystemDefaultGroup'] = self.include_system_default_group

        if self.language is not None:
            result['Language'] = self.language

        if self.model_template_id_list_shrink is not None:
            result['ModelTemplateIdList'] = self.model_template_id_list_shrink

        if self.name is not None:
            result['Name'] = self.name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.ref_scope is not None:
            result['RefScope'] = self.ref_scope

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPlatform') is not None:
            self.agent_platform = m.get('AgentPlatform')

        if m.get('AgentPlatformList') is not None:
            self.agent_platform_list = m.get('AgentPlatformList')

        if m.get('AgentProvider') is not None:
            self.agent_provider = m.get('AgentProvider')

        if m.get('AgentProviderList') is not None:
            self.agent_provider_list = m.get('AgentProviderList')

        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('HasModel') is not None:
            self.has_model = m.get('HasModel')

        if m.get('IncludeSystemDefaultGroup') is not None:
            self.include_system_default_group = m.get('IncludeSystemDefaultGroup')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('ModelTemplateIdList') is not None:
            self.model_template_id_list_shrink = m.get('ModelTemplateIdList')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RefScope') is not None:
            self.ref_scope = m.get('RefScope')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

