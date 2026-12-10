# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class ListModelTemplatesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListModelTemplatesResponseBodyData] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of returned data objects.
        self.data = data
        # The current page number of the query results.
        self.page_number = page_number
        # The number of query results per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of query results.
        self.total_count = total_count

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
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListModelTemplatesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListModelTemplatesResponseBodyData(DaraModel):
    def __init__(
        self,
        agent_platform: str = None,
        agent_provider: str = None,
        config: str = None,
        description: str = None,
        has_model: bool = None,
        model_count: int = None,
        model_template_id: str = None,
        name: str = None,
        ref_scope: str = None,
        source: str = None,
        user_count: int = None,
        user_group_count: int = None,
    ):
        # The Agent platform, such as ENTERPRISE or ENTERPRISE_JVS.
        self.agent_platform = agent_platform
        # The name of the agent provider.
        self.agent_provider = agent_provider
        # The JSON object for the model group configuration.
        self.config = config
        # The description of the template group.
        self.description = description
        # Specifies whether a model is configured in the group.
        self.has_model = has_model
        # The number of models in the model group, including the number of referenced system provider models.
        self.model_count = model_count
        # The ID of the model group.
        self.model_template_id = model_template_id
        # The name of the template group.
        self.name = name
        # The authorization scope of the group. Valid values: ALL_USER: all users. USER_MIXED: a mix of user groups and users, which applies only to Common groups.
        self.ref_scope = ref_scope
        # The source of the group. A value of User indicates a custom group, and a value of System indicates a system group.
        self.source = source
        # The number of authorized users in the group. This parameter is returned only when ListModelTemplates is called and refScope is set to USER_MIXED. Otherwise, null is returned.
        self.user_count = user_count
        # The number of authorized user groups in the group. This parameter is returned only when ListModelTemplates is called and refScope is set to USER_MIXED. Otherwise, null is returned.
        self.user_group_count = user_group_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_platform is not None:
            result['AgentPlatform'] = self.agent_platform

        if self.agent_provider is not None:
            result['AgentProvider'] = self.agent_provider

        if self.config is not None:
            result['Config'] = self.config

        if self.description is not None:
            result['Description'] = self.description

        if self.has_model is not None:
            result['HasModel'] = self.has_model

        if self.model_count is not None:
            result['ModelCount'] = self.model_count

        if self.model_template_id is not None:
            result['ModelTemplateId'] = self.model_template_id

        if self.name is not None:
            result['Name'] = self.name

        if self.ref_scope is not None:
            result['RefScope'] = self.ref_scope

        if self.source is not None:
            result['Source'] = self.source

        if self.user_count is not None:
            result['UserCount'] = self.user_count

        if self.user_group_count is not None:
            result['UserGroupCount'] = self.user_group_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPlatform') is not None:
            self.agent_platform = m.get('AgentPlatform')

        if m.get('AgentProvider') is not None:
            self.agent_provider = m.get('AgentProvider')

        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('HasModel') is not None:
            self.has_model = m.get('HasModel')

        if m.get('ModelCount') is not None:
            self.model_count = m.get('ModelCount')

        if m.get('ModelTemplateId') is not None:
            self.model_template_id = m.get('ModelTemplateId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RefScope') is not None:
            self.ref_scope = m.get('RefScope')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('UserCount') is not None:
            self.user_count = m.get('UserCount')

        if m.get('UserGroupCount') is not None:
            self.user_group_count = m.get('UserGroupCount')

        return self

