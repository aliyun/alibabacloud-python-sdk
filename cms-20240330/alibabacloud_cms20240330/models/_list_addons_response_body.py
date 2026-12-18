# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAddonsResponseBody(DaraModel):
    def __init__(
        self,
        addons: List[main_models.ListAddonsResponseBodyAddons] = None,
        request_id: str = None,
    ):
        # The list of available add-ons.
        self.addons = addons
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.addons:
            for v1 in self.addons:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['addons'] = []
        if self.addons is not None:
            for k1 in self.addons:
                result['addons'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.addons = []
        if m.get('addons') is not None:
            for k1 in m.get('addons'):
                temp_model = main_models.ListAddonsResponseBodyAddons()
                self.addons.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListAddonsResponseBodyAddons(DaraModel):
    def __init__(
        self,
        alias: str = None,
        categories: List[str] = None,
        dashboards: List[main_models.ListAddonsResponseBodyAddonsDashboards] = None,
        description: str = None,
        environments: List[main_models.ListAddonsResponseBodyAddonsEnvironments] = None,
        icon: str = None,
        keywords: List[str] = None,
        language: str = None,
        latest_release_create_time: str = None,
        name: str = None,
        once: bool = None,
        scene: str = None,
        version: str = None,
        weight: str = None,
    ):
        # The alias of the add-on.
        self.alias = alias
        # The list of tags for the add-on.
        self.categories = categories
        # The list of dashboards.
        self.dashboards = dashboards
        # The description.
        self.description = description
        # The list of supported integration policy types.
        self.environments = environments
        # The icon URL.
        self.icon = icon
        # The list of keywords.
        self.keywords = keywords
        # The language.
        self.language = language
        # The latest creation time. The time follows the ISO 8601 standard and includes a UTC identifier or time zone offset.
        self.latest_release_create_time = latest_release_create_time
        # The name of the add-on.
        self.name = name
        # Specifies whether the add-on can be installed only once.
        self.once = once
        # The add-on scenario.
        self.scene = scene
        # The add-on version.
        self.version = version
        # The display weight of the add-on.
        self.weight = weight

    def validate(self):
        if self.dashboards:
            for v1 in self.dashboards:
                 if v1:
                    v1.validate()
        if self.environments:
            for v1 in self.environments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.categories is not None:
            result['categories'] = self.categories

        result['dashboards'] = []
        if self.dashboards is not None:
            for k1 in self.dashboards:
                result['dashboards'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['description'] = self.description

        result['environments'] = []
        if self.environments is not None:
            for k1 in self.environments:
                result['environments'].append(k1.to_map() if k1 else None)

        if self.icon is not None:
            result['icon'] = self.icon

        if self.keywords is not None:
            result['keywords'] = self.keywords

        if self.language is not None:
            result['language'] = self.language

        if self.latest_release_create_time is not None:
            result['latestReleaseCreateTime'] = self.latest_release_create_time

        if self.name is not None:
            result['name'] = self.name

        if self.once is not None:
            result['once'] = self.once

        if self.scene is not None:
            result['scene'] = self.scene

        if self.version is not None:
            result['version'] = self.version

        if self.weight is not None:
            result['weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('categories') is not None:
            self.categories = m.get('categories')

        self.dashboards = []
        if m.get('dashboards') is not None:
            for k1 in m.get('dashboards'):
                temp_model = main_models.ListAddonsResponseBodyAddonsDashboards()
                self.dashboards.append(temp_model.from_map(k1))

        if m.get('description') is not None:
            self.description = m.get('description')

        self.environments = []
        if m.get('environments') is not None:
            for k1 in m.get('environments'):
                temp_model = main_models.ListAddonsResponseBodyAddonsEnvironments()
                self.environments.append(temp_model.from_map(k1))

        if m.get('icon') is not None:
            self.icon = m.get('icon')

        if m.get('keywords') is not None:
            self.keywords = m.get('keywords')

        if m.get('language') is not None:
            self.language = m.get('language')

        if m.get('latestReleaseCreateTime') is not None:
            self.latest_release_create_time = m.get('latestReleaseCreateTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('once') is not None:
            self.once = m.get('once')

        if m.get('scene') is not None:
            self.scene = m.get('scene')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('weight') is not None:
            self.weight = m.get('weight')

        return self

class ListAddonsResponseBodyAddonsEnvironments(DaraModel):
    def __init__(
        self,
        common_schema_refs: List[main_models.ListAddonsResponseBodyAddonsEnvironmentsCommonSchemaRefs] = None,
        dependencies: main_models.ListAddonsResponseBodyAddonsEnvironmentsDependencies = None,
        description: str = None,
        enable: bool = None,
        label: str = None,
        name: str = None,
        policies: main_models.ListAddonsResponseBodyAddonsEnvironmentsPolicies = None,
        policy_type: str = None,
    ):
        # The list of associated common schemas.
        self.common_schema_refs = common_schema_refs
        # The list of dependencies for the add-on.
        self.dependencies = dependencies
        # The description of the integration policy type.
        self.description = description
        # Specifies whether the integration policy type is enabled.
        self.enable = enable
        # The label of the integration policy type.
        self.label = label
        # The name of the integration policy type.
        self.name = name
        # The integration policy configurations.
        self.policies = policies
        # The Integration Center policy type.
        self.policy_type = policy_type

    def validate(self):
        if self.common_schema_refs:
            for v1 in self.common_schema_refs:
                 if v1:
                    v1.validate()
        if self.dependencies:
            self.dependencies.validate()
        if self.policies:
            self.policies.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['commonSchemaRefs'] = []
        if self.common_schema_refs is not None:
            for k1 in self.common_schema_refs:
                result['commonSchemaRefs'].append(k1.to_map() if k1 else None)

        if self.dependencies is not None:
            result['dependencies'] = self.dependencies.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.enable is not None:
            result['enable'] = self.enable

        if self.label is not None:
            result['label'] = self.label

        if self.name is not None:
            result['name'] = self.name

        if self.policies is not None:
            result['policies'] = self.policies.to_map()

        if self.policy_type is not None:
            result['policyType'] = self.policy_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.common_schema_refs = []
        if m.get('commonSchemaRefs') is not None:
            for k1 in m.get('commonSchemaRefs'):
                temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsCommonSchemaRefs()
                self.common_schema_refs.append(temp_model.from_map(k1))

        if m.get('dependencies') is not None:
            temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsDependencies()
            self.dependencies = temp_model.from_map(m.get('dependencies'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('policies') is not None:
            temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsPolicies()
            self.policies = temp_model.from_map(m.get('policies'))

        if m.get('policyType') is not None:
            self.policy_type = m.get('policyType')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsPolicies(DaraModel):
    def __init__(
        self,
        alert_default_status: str = None,
        bind_entity: main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesBindEntity = None,
        default_install: bool = None,
        enable_service_account: bool = None,
        metric_check_rule: main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesMetricCheckRule = None,
        need_restart_after_integration: bool = None,
        protocols: List[main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesProtocols] = None,
        target_addon_name: str = None,
    ):
        # The enabling status of the default policy for alert rules.
        self.alert_default_status = alert_default_status
        # The policy for binding entities in this environment. This is used to determine the Alibaba Cloud service corresponding to the add-on, and whether to integrate by entity group or single entity.
        self.bind_entity = bind_entity
        # Specifies whether to install the add-on by default.
        self.default_install = default_install
        # Specifies whether to assign a service account for communication with the console API.
        self.enable_service_account = enable_service_account
        # The metric check rules.
        self.metric_check_rule = metric_check_rule
        # Specifies whether to initiate a pod restart guide immediately after the plug-in is installed during integration.
        self.need_restart_after_integration = need_restart_after_integration
        # The supported protocol types in the configuration.
        self.protocols = protocols
        # The name of the target add-on.
        self.target_addon_name = target_addon_name

    def validate(self):
        if self.bind_entity:
            self.bind_entity.validate()
        if self.metric_check_rule:
            self.metric_check_rule.validate()
        if self.protocols:
            for v1 in self.protocols:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_default_status is not None:
            result['alertDefaultStatus'] = self.alert_default_status

        if self.bind_entity is not None:
            result['bindEntity'] = self.bind_entity.to_map()

        if self.default_install is not None:
            result['defaultInstall'] = self.default_install

        if self.enable_service_account is not None:
            result['enableServiceAccount'] = self.enable_service_account

        if self.metric_check_rule is not None:
            result['metricCheckRule'] = self.metric_check_rule.to_map()

        if self.need_restart_after_integration is not None:
            result['needRestartAfterIntegration'] = self.need_restart_after_integration

        result['protocols'] = []
        if self.protocols is not None:
            for k1 in self.protocols:
                result['protocols'].append(k1.to_map() if k1 else None)

        if self.target_addon_name is not None:
            result['targetAddonName'] = self.target_addon_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertDefaultStatus') is not None:
            self.alert_default_status = m.get('alertDefaultStatus')

        if m.get('bindEntity') is not None:
            temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesBindEntity()
            self.bind_entity = temp_model.from_map(m.get('bindEntity'))

        if m.get('defaultInstall') is not None:
            self.default_install = m.get('defaultInstall')

        if m.get('enableServiceAccount') is not None:
            self.enable_service_account = m.get('enableServiceAccount')

        if m.get('metricCheckRule') is not None:
            temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesMetricCheckRule()
            self.metric_check_rule = temp_model.from_map(m.get('metricCheckRule'))

        if m.get('needRestartAfterIntegration') is not None:
            self.need_restart_after_integration = m.get('needRestartAfterIntegration')

        self.protocols = []
        if m.get('protocols') is not None:
            for k1 in m.get('protocols'):
                temp_model = main_models.ListAddonsResponseBodyAddonsEnvironmentsPoliciesProtocols()
                self.protocols.append(temp_model.from_map(k1))

        if m.get('targetAddonName') is not None:
            self.target_addon_name = m.get('targetAddonName')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsPoliciesProtocols(DaraModel):
    def __init__(
        self,
        description: str = None,
        icon: str = None,
        label: str = None,
        name: str = None,
    ):
        # The protocol description.
        self.description = description
        # The icon URL.
        self.icon = icon
        # The display name of the protocol.
        self.label = label
        # The protocol name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.icon is not None:
            result['icon'] = self.icon

        if self.label is not None:
            result['label'] = self.label

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('icon') is not None:
            self.icon = m.get('icon')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsPoliciesMetricCheckRule(DaraModel):
    def __init__(
        self,
        prom_ql: List[str] = None,
    ):
        # The list of PromQL query statements.
        self.prom_ql = prom_ql

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.prom_ql is not None:
            result['promQL'] = self.prom_ql

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('promQL') is not None:
            self.prom_ql = m.get('promQL')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsPoliciesBindEntity(DaraModel):
    def __init__(
        self,
        entity_group_mode: bool = None,
        entity_type: str = None,
        single_entity_mode: bool = None,
        vpc_id_field_key: str = None,
    ):
        # If this parameter is set to true, the integration is performed by entity group, and the policy associated with the EntityGroup is written. If the entity type is not configured, it does not represent a specific Alibaba Cloud service.
        self.entity_group_mode = entity_group_mode
        # The type of the bound entity. In the Cloud environment, this is used to categorize the add-on into an Alibaba Cloud service.
        self.entity_type = entity_type
        # If this parameter is set to true, the integration is performed by single entity. If vpcIdFieldKey is specified, the entity is integrated into the policy corresponding to the VPC of the entity. Otherwise, the entity is integrated into the default policy of the Alibaba Cloud service.
        self.single_entity_mode = single_entity_mode
        # The name of the field that represents the VPC ID on the entity. After this field is specified, a single entity is integrated into the policy associated with this VPC.
        self.vpc_id_field_key = vpc_id_field_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_group_mode is not None:
            result['entityGroupMode'] = self.entity_group_mode

        if self.entity_type is not None:
            result['entityType'] = self.entity_type

        if self.single_entity_mode is not None:
            result['singleEntityMode'] = self.single_entity_mode

        if self.vpc_id_field_key is not None:
            result['vpcIdFieldKey'] = self.vpc_id_field_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entityGroupMode') is not None:
            self.entity_group_mode = m.get('entityGroupMode')

        if m.get('entityType') is not None:
            self.entity_type = m.get('entityType')

        if m.get('singleEntityMode') is not None:
            self.single_entity_mode = m.get('singleEntityMode')

        if m.get('vpcIdFieldKey') is not None:
            self.vpc_id_field_key = m.get('vpcIdFieldKey')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsDependencies(DaraModel):
    def __init__(
        self,
        cluster_types: List[str] = None,
        features: Dict[str, bool] = None,
        services: List[str] = None,
    ):
        # The supported cluster types.
        self.cluster_types = cluster_types
        # The probes required for integration dependencies.
        self.features = features
        # The list of dependent services.
        self.services = services

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_types is not None:
            result['clusterTypes'] = self.cluster_types

        if self.features is not None:
            result['features'] = self.features

        if self.services is not None:
            result['services'] = self.services

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clusterTypes') is not None:
            self.cluster_types = m.get('clusterTypes')

        if m.get('features') is not None:
            self.features = m.get('features')

        if m.get('services') is not None:
            self.services = m.get('services')

        return self

class ListAddonsResponseBodyAddonsEnvironmentsCommonSchemaRefs(DaraModel):
    def __init__(
        self,
        group: str = None,
        version: str = None,
    ):
        # The group name of the common schema.
        self.group = group
        # The version of the common schema.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group is not None:
            result['group'] = self.group

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('group') is not None:
            self.group = m.get('group')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class ListAddonsResponseBodyAddonsDashboards(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        url: str = None,
    ):
        # The dashboard description.
        self.description = description
        # The dashboard name.
        self.name = name
        # The URL of the dashboard preview image.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

