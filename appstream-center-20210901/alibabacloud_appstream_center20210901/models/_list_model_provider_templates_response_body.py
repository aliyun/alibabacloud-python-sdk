# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class ListModelProviderTemplatesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListModelProviderTemplatesResponseBodyData] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of returned data objects.
        self.data = data
        # The current page number of the query results.
        self.page_number = page_number
        # The number of entries returned per page.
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
                temp_model = main_models.ListModelProviderTemplatesResponseBodyData()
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

class ListModelProviderTemplatesResponseBodyData(DaraModel):
    def __init__(
        self,
        config: str = None,
        description: str = None,
        enable_wuying_proxy: bool = None,
        model_count: int = None,
        model_templates: List[main_models.ListModelProviderTemplatesResponseBodyDataModelTemplates] = None,
        name: str = None,
        provider_name: str = None,
        provider_template_id: str = None,
        provider_type: str = None,
        support_connection_test: bool = None,
        wuying_provider_key: str = None,
    ):
        # The JSON object of the model provider configuration.
        self.config = config
        # The description of the model provider template.
        self.description = description
        # Indicates whether the Wuying security gateway proxy is enabled.
        self.enable_wuying_proxy = enable_wuying_proxy
        # The number of added models visible to the caller under this configuration. If the configuration is empty, 0 is returned.
        # 
        # This parameter is required.
        self.model_count = model_count
        # The visible model groups that the provider configuration has joined. The groups are sorted by group ID in ascending order. If no groups are joined, an empty array is returned.
        # 
        # This parameter is required.
        self.model_templates = model_templates
        # The name of the model provider template.
        self.name = name
        # The name of the model provider.
        self.provider_name = provider_name
        # The model provider template ID.
        self.provider_template_id = provider_template_id
        # The model provider type.
        self.provider_type = provider_type
        # Indicates whether the platform supports connection tests for the provider configuration. A value of true indicates that connection tests are supported. A value of false indicates that connection tests are not supported. This field does not indicate whether the current credentials are valid.
        # 
        # This parameter is required.
        self.support_connection_test = support_connection_test
        # The ProviderKey of the Wuying security gateway proxy.
        self.wuying_provider_key = wuying_provider_key

    def validate(self):
        if self.model_templates:
            for v1 in self.model_templates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.description is not None:
            result['Description'] = self.description

        if self.enable_wuying_proxy is not None:
            result['EnableWuyingProxy'] = self.enable_wuying_proxy

        if self.model_count is not None:
            result['ModelCount'] = self.model_count

        result['ModelTemplates'] = []
        if self.model_templates is not None:
            for k1 in self.model_templates:
                result['ModelTemplates'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        if self.provider_name is not None:
            result['ProviderName'] = self.provider_name

        if self.provider_template_id is not None:
            result['ProviderTemplateId'] = self.provider_template_id

        if self.provider_type is not None:
            result['ProviderType'] = self.provider_type

        if self.support_connection_test is not None:
            result['SupportConnectionTest'] = self.support_connection_test

        if self.wuying_provider_key is not None:
            result['WuyingProviderKey'] = self.wuying_provider_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EnableWuyingProxy') is not None:
            self.enable_wuying_proxy = m.get('EnableWuyingProxy')

        if m.get('ModelCount') is not None:
            self.model_count = m.get('ModelCount')

        self.model_templates = []
        if m.get('ModelTemplates') is not None:
            for k1 in m.get('ModelTemplates'):
                temp_model = main_models.ListModelProviderTemplatesResponseBodyDataModelTemplates()
                self.model_templates.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProviderName') is not None:
            self.provider_name = m.get('ProviderName')

        if m.get('ProviderTemplateId') is not None:
            self.provider_template_id = m.get('ProviderTemplateId')

        if m.get('ProviderType') is not None:
            self.provider_type = m.get('ProviderType')

        if m.get('SupportConnectionTest') is not None:
            self.support_connection_test = m.get('SupportConnectionTest')

        if m.get('WuyingProviderKey') is not None:
            self.wuying_provider_key = m.get('WuyingProviderKey')

        return self

class ListModelProviderTemplatesResponseBodyDataModelTemplates(DaraModel):
    def __init__(
        self,
        model_template_id: str = None,
        model_template_name: str = None,
    ):
        # The model group ID.
        self.model_template_id = model_template_id
        # The current name of the model group.
        self.model_template_name = model_template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_template_id is not None:
            result['ModelTemplateId'] = self.model_template_id

        if self.model_template_name is not None:
            result['ModelTemplateName'] = self.model_template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModelTemplateId') is not None:
            self.model_template_id = m.get('ModelTemplateId')

        if m.get('ModelTemplateName') is not None:
            self.model_template_name = m.get('ModelTemplateName')

        return self

