# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertRuleTemplateRequest(DaraModel):
    def __init__(
        self,
        alert_type: str = None,
        datasource: str = None,
        filter_body: str = None,
        is_system: int = None,
        label: str = None,
        labels: str = None,
        lang: str = None,
        max_results: int = None,
        namespace: str = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        product_category: str = None,
        resource_group_id: str = None,
        scenes: str = None,
        schema_version: str = None,
        sub_type: str = None,
        tags: List[main_models.Tag] = None,
        template_name: str = None,
        uuid: str = None,
    ):
        # The filter condition for the alert type. Performs an exact match on the alertType of the template. Examples: SLS, APM, Prometheus, CMS, and RUM.
        self.alert_type = alert_type
        # The filter condition for the data source type. Performs an exact match and ignores case. A non-empty filter.datasourceType.eq in filterBody takes precedence over this parameter.
        self.datasource = datasource
        # The combined filter conditions in the form of a JSON string. Supports filter.datasourceType.eq, as well as entityDomain.eq, entityType.in, entityType.notIn, namespace.eq, and productCategory.eq under filter.observeResourceConfig. Conditions at the same level are combined by using the AND logic. Non-empty conditions for the data source, namespace, and service category take precedence over the corresponding query parameters.
        self.filter_body = filter_body
        # The source of the template. A value of 0 indicates custom templates of the current user, including synchronized ARMS templates. A value of 1 indicates system templates. Default value: 0.
        self.is_system = is_system
        # The compatible label filter parameter. The value is a JSON object string consisting of label key-value pairs. Multiple key-value pairs must be matched at the same time. If the labels parameter is also specified and not empty, the labels parameter takes precedence.
        self.label = label
        # The label filter condition.
        self.labels = labels
        # The display language for system templates. This parameter takes effect only when isSystem is set to 1. A value of zh indicates Chinese, and en indicates English. Default value: zh. Values such as en-US and en_US are also processed as English. Other values fall back to Chinese.
        self.lang = lang
        # This parameter is not used for pagination in the current template query. Use pageSize to specify the number of items per page.
        self.max_results = max_results
        # The CloudMonitor product namespace of the template. Performs an exact match based on the value. If this parameter is not specified, no filtering is performed based on the namespace.
        self.namespace = namespace
        # This parameter is not used for pagination in the current template query. Use pageNumber to specify the page number.
        self.next_token = next_token
        # The page number for the paging query. Default value: 1. If you specify 0, the value is processed as 1.
        self.page_number = page_number
        # The number of templates to return per page. Default value: 20. If you specify a value less than 1, the value is processed as 20. If you specify a value greater than 100, the value is processed as 100.
        self.page_size = page_size
        # The cloud service category of the template. Performs an exact match based on the value. If this parameter is not specified, no filtering is performed based on the service category.
        self.product_category = product_category
        # The exact filter condition based on the resource group to which the custom v2 template belongs. This condition is executed together with tag and business conditions before pagination. System and Runbook templates do not match resource group conditions.
        self.resource_group_id = resource_group_id
        # The keyword for filtering applicable scenarios of the template. Performs a partial match on the scenario content.
        self.scenes = scenes
        # The historical compatibility parameter. This parameter is not used for filtering and does not change the response format. The returned ruleConfigs uniformly use the v2 format.
        self.schema_version = schema_version
        # The filter condition for the template subtype. Performs an exact match on the subType of the template.
        self.sub_type = sub_type
        # The JSON array of user tags, such as [{"key":"env","value":"prod"}]. You can specify up to 20 tags. The key and value can be up to 64 characters in length. The key cannot be empty, duplicate, start with an underscore (_), or be acs:rm:rgId. All tag and resource group conditions are matched by using the exact AND logic and are executed together with existing business filters before pagination. System and Runbook templates do not match tag conditions.
        self.tags = tags
        # The keyword for filtering template names. Performs a partial match on the template name.
        self.template_name = template_name
        # The UUID of the template. If this parameter is not empty, an exact query is performed based on the UUID, and other filter and pagination conditions are ignored. Only templates that you have permissions to read are returned, and a maximum of one result is returned.
        self.uuid = uuid

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_type is not None:
            result['alertType'] = self.alert_type

        if self.datasource is not None:
            result['datasource'] = self.datasource

        if self.filter_body is not None:
            result['filterBody'] = self.filter_body

        if self.is_system is not None:
            result['isSystem'] = self.is_system

        if self.label is not None:
            result['label'] = self.label

        if self.labels is not None:
            result['labels'] = self.labels

        if self.lang is not None:
            result['lang'] = self.lang

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.product_category is not None:
            result['productCategory'] = self.product_category

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.scenes is not None:
            result['scenes'] = self.scenes

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        if self.sub_type is not None:
            result['subType'] = self.sub_type

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.template_name is not None:
            result['templateName'] = self.template_name

        if self.uuid is not None:
            result['uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertType') is not None:
            self.alert_type = m.get('alertType')

        if m.get('datasource') is not None:
            self.datasource = m.get('datasource')

        if m.get('filterBody') is not None:
            self.filter_body = m.get('filterBody')

        if m.get('isSystem') is not None:
            self.is_system = m.get('isSystem')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('productCategory') is not None:
            self.product_category = m.get('productCategory')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('scenes') is not None:
            self.scenes = m.get('scenes')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        if m.get('subType') is not None:
            self.sub_type = m.get('subType')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        return self

