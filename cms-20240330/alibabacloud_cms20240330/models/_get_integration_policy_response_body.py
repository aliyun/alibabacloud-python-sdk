# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetIntegrationPolicyResponseBody(DaraModel):
    def __init__(
        self,
        policy: main_models.GetIntegrationPolicyResponseBodyPolicy = None,
        request_id: str = None,
    ):
        # The access policy.
        self.policy = policy
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.policy:
            self.policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy is not None:
            result['policy'] = self.policy.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('policy') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicy()
            self.policy = temp_model.from_map(m.get('policy'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetIntegrationPolicyResponseBodyPolicy(DaraModel):
    def __init__(
        self,
        addon_names: List[str] = None,
        api_version: str = None,
        bind_resource: main_models.GetIntegrationPolicyResponseBodyPolicyBindResource = None,
        cs_umodel_status: bool = None,
        entity_group: main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroup = None,
        managed_info: main_models.GetIntegrationPolicyResponseBodyPolicyManagedInfo = None,
        policy_id: str = None,
        policy_name: str = None,
        policy_type: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        tags: List[main_models.GetIntegrationPolicyResponseBodyPolicyTags] = None,
        user_id: str = None,
        workspace: str = None,
    ):
        # The names of all components installed in this policy.
        self.addon_names = addon_names
        # The policy version.
        self.api_version = api_version
        # The information about the bound resources.
        self.bind_resource = bind_resource
        # The umodel installation status in the container environment.
        self.cs_umodel_status = cs_umodel_status
        # The entity group.
        self.entity_group = entity_group
        # The policy management information.
        self.managed_info = managed_info
        # The policy ID.
        self.policy_id = policy_id
        # The policy name.
        self.policy_name = policy_name
        # The access policy type.
        self.policy_type = policy_type
        # The region ID.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The tag key.
        self.tags = tags
        # The user ID.
        self.user_id = user_id
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.bind_resource:
            self.bind_resource.validate()
        if self.entity_group:
            self.entity_group.validate()
        if self.managed_info:
            self.managed_info.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addon_names is not None:
            result['addonNames'] = self.addon_names

        if self.api_version is not None:
            result['apiVersion'] = self.api_version

        if self.bind_resource is not None:
            result['bindResource'] = self.bind_resource.to_map()

        if self.cs_umodel_status is not None:
            result['csUmodelStatus'] = self.cs_umodel_status

        if self.entity_group is not None:
            result['entityGroup'] = self.entity_group.to_map()

        if self.managed_info is not None:
            result['managedInfo'] = self.managed_info.to_map()

        if self.policy_id is not None:
            result['policyId'] = self.policy_id

        if self.policy_name is not None:
            result['policyName'] = self.policy_name

        if self.policy_type is not None:
            result['policyType'] = self.policy_type

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addonNames') is not None:
            self.addon_names = m.get('addonNames')

        if m.get('apiVersion') is not None:
            self.api_version = m.get('apiVersion')

        if m.get('bindResource') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyBindResource()
            self.bind_resource = temp_model.from_map(m.get('bindResource'))

        if m.get('csUmodelStatus') is not None:
            self.cs_umodel_status = m.get('csUmodelStatus')

        if m.get('entityGroup') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroup()
            self.entity_group = temp_model.from_map(m.get('entityGroup'))

        if m.get('managedInfo') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyManagedInfo()
            self.managed_info = temp_model.from_map(m.get('managedInfo'))

        if m.get('policyId') is not None:
            self.policy_id = m.get('policyId')

        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')

        if m.get('policyType') is not None:
            self.policy_type = m.get('policyType')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetIntegrationPolicyResponseBodyPolicyTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class GetIntegrationPolicyResponseBodyPolicyManagedInfo(DaraModel):
    def __init__(
        self,
        security_group_id: str = None,
        vswitch_id: str = None,
    ):
        # The security group ID.
        self.security_group_id = security_group_id
        # The vSwitch ID.
        self.vswitch_id = vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.vswitch_id is not None:
            result['vswitchId'] = self.vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('vswitchId') is not None:
            self.vswitch_id = m.get('vswitchId')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroup(DaraModel):
    def __init__(
        self,
        description: str = None,
        entity_group_id: str = None,
        entity_group_name: str = None,
        entity_rules: main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRules = None,
        query: str = None,
        region_id: str = None,
        user_id: str = None,
        workspace: str = None,
    ):
        # The description.
        self.description = description
        # The entity group ID.
        self.entity_group_id = entity_group_id
        # The entity group name.
        self.entity_group_name = entity_group_name
        # The entity rules.
        self.entity_rules = entity_rules
        # Used for queries.
        self.query = query
        # The region ID.
        self.region_id = region_id
        # The user ID.
        self.user_id = user_id
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.entity_rules:
            self.entity_rules.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.entity_group_id is not None:
            result['entityGroupId'] = self.entity_group_id

        if self.entity_group_name is not None:
            result['entityGroupName'] = self.entity_group_name

        if self.entity_rules is not None:
            result['entityRules'] = self.entity_rules.to_map()

        if self.query is not None:
            result['query'] = self.query

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('entityGroupId') is not None:
            self.entity_group_id = m.get('entityGroupId')

        if m.get('entityGroupName') is not None:
            self.entity_group_name = m.get('entityGroupName')

        if m.get('entityRules') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRules()
            self.entity_rules = temp_model.from_map(m.get('entityRules'))

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRules(DaraModel):
    def __init__(
        self,
        annotations: List[main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesAnnotations] = None,
        entity_types: List[str] = None,
        field_rules: List[main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesFieldRules] = None,
        instance_ids: List[str] = None,
        ip_match_rule: main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesIpMatchRule = None,
        labels: List[main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesLabels] = None,
        region_ids: List[str] = None,
        resource_group_id: str = None,
        tags: List[main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesTags] = None,
    ):
        # The annotations.
        self.annotations = annotations
        # The list of entity types.
        self.entity_types = entity_types
        # The list of field rules.
        self.field_rules = field_rules
        # The instance IDs.
        self.instance_ids = instance_ids
        # The IP match rule.
        self.ip_match_rule = ip_match_rule
        # The labels.
        self.labels = labels
        # The list of region IDs.
        self.region_ids = region_ids
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The tag values.
        self.tags = tags

    def validate(self):
        if self.annotations:
            for v1 in self.annotations:
                 if v1:
                    v1.validate()
        if self.field_rules:
            for v1 in self.field_rules:
                 if v1:
                    v1.validate()
        if self.ip_match_rule:
            self.ip_match_rule.validate()
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['annotations'] = []
        if self.annotations is not None:
            for k1 in self.annotations:
                result['annotations'].append(k1.to_map() if k1 else None)

        if self.entity_types is not None:
            result['entityTypes'] = self.entity_types

        result['fieldRules'] = []
        if self.field_rules is not None:
            for k1 in self.field_rules:
                result['fieldRules'].append(k1.to_map() if k1 else None)

        if self.instance_ids is not None:
            result['instanceIds'] = self.instance_ids

        if self.ip_match_rule is not None:
            result['ipMatchRule'] = self.ip_match_rule.to_map()

        result['labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['labels'].append(k1.to_map() if k1 else None)

        if self.region_ids is not None:
            result['regionIds'] = self.region_ids

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.annotations = []
        if m.get('annotations') is not None:
            for k1 in m.get('annotations'):
                temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesAnnotations()
                self.annotations.append(temp_model.from_map(k1))

        if m.get('entityTypes') is not None:
            self.entity_types = m.get('entityTypes')

        self.field_rules = []
        if m.get('fieldRules') is not None:
            for k1 in m.get('fieldRules'):
                temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesFieldRules()
                self.field_rules.append(temp_model.from_map(k1))

        if m.get('instanceIds') is not None:
            self.instance_ids = m.get('instanceIds')

        if m.get('ipMatchRule') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesIpMatchRule()
            self.ip_match_rule = temp_model.from_map(m.get('ipMatchRule'))

        self.labels = []
        if m.get('labels') is not None:
            for k1 in m.get('labels'):
                temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesLabels()
                self.labels.append(temp_model.from_map(k1))

        if m.get('regionIds') is not None:
            self.region_ids = m.get('regionIds')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesTags(DaraModel):
    def __init__(
        self,
        op: str = None,
        tag_key: str = None,
        tag_values: List[str] = None,
    ):
        # The operation to perform.
        self.op = op
        # The tag key of the instance.
        self.tag_key = tag_key
        # The list of tag values.
        self.tag_values = tag_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op is not None:
            result['op'] = self.op

        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_values is not None:
            result['tagValues'] = self.tag_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('op') is not None:
            self.op = m.get('op')

        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValues') is not None:
            self.tag_values = m.get('tagValues')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesLabels(DaraModel):
    def __init__(
        self,
        op: str = None,
        tag_key: str = None,
        tag_values: List[str] = None,
    ):
        # The operation to perform.
        self.op = op
        # The tag key of the instance.
        self.tag_key = tag_key
        # The list of tag values.
        self.tag_values = tag_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op is not None:
            result['op'] = self.op

        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_values is not None:
            result['tagValues'] = self.tag_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('op') is not None:
            self.op = m.get('op')

        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValues') is not None:
            self.tag_values = m.get('tagValues')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesIpMatchRule(DaraModel):
    def __init__(
        self,
        ip_cidr: str = None,
        ip_field_key: str = None,
    ):
        # The IP CIDR block.
        self.ip_cidr = ip_cidr
        # The key of the IP field.
        self.ip_field_key = ip_field_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip_cidr is not None:
            result['ipCidr'] = self.ip_cidr

        if self.ip_field_key is not None:
            result['ipFieldKey'] = self.ip_field_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ipCidr') is not None:
            self.ip_cidr = m.get('ipCidr')

        if m.get('ipFieldKey') is not None:
            self.ip_field_key = m.get('ipFieldKey')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesFieldRules(DaraModel):
    def __init__(
        self,
        field_key: str = None,
        field_values: List[str] = None,
        op: str = None,
    ):
        # The unique identifier of the field.
        self.field_key = field_key
        # The field values.
        self.field_values = field_values
        # The operation to perform.
        self.op = op

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field_key is not None:
            result['fieldKey'] = self.field_key

        if self.field_values is not None:
            result['fieldValues'] = self.field_values

        if self.op is not None:
            result['op'] = self.op

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fieldKey') is not None:
            self.field_key = m.get('fieldKey')

        if m.get('fieldValues') is not None:
            self.field_values = m.get('fieldValues')

        if m.get('op') is not None:
            self.op = m.get('op')

        return self

class GetIntegrationPolicyResponseBodyPolicyEntityGroupEntityRulesAnnotations(DaraModel):
    def __init__(
        self,
        op: str = None,
        tag_key: str = None,
        tag_values: List[str] = None,
    ):
        # The operation to perform.
        self.op = op
        # The tag key.
        self.tag_key = tag_key
        # The tag values.
        self.tag_values = tag_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op is not None:
            result['op'] = self.op

        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_values is not None:
            result['tagValues'] = self.tag_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('op') is not None:
            self.op = m.get('op')

        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValues') is not None:
            self.tag_values = m.get('tagValues')

        return self

class GetIntegrationPolicyResponseBodyPolicyBindResource(DaraModel):
    def __init__(
        self,
        api_server_access: main_models.GetIntegrationPolicyResponseBodyPolicyBindResourceApiServerAccess = None,
        cluster_id: str = None,
        cluster_type: str = None,
        entity_user_id: str = None,
        vpc_cidr: str = None,
        vpc_id: str = None,
    ):
        # The internal API server connectivity of the cluster attached to the access policy. This field is returned only when you query a single Container Service (CS) policy and obtain the internal load balancer information.
        self.api_server_access = api_server_access
        # The cluster ID.
        self.cluster_id = cluster_id
        # The cluster type.
        self.cluster_type = cluster_type
        # The actual owner UID of the bound resource in cross-account scenarios.
        self.entity_user_id = entity_user_id
        # The VPC CIDR block.
        self.vpc_cidr = vpc_cidr
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.api_server_access:
            self.api_server_access.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_server_access is not None:
            result['apiServerAccess'] = self.api_server_access.to_map()

        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id

        if self.cluster_type is not None:
            result['clusterType'] = self.cluster_type

        if self.entity_user_id is not None:
            result['entityUserId'] = self.entity_user_id

        if self.vpc_cidr is not None:
            result['vpcCidr'] = self.vpc_cidr

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiServerAccess') is not None:
            temp_model = main_models.GetIntegrationPolicyResponseBodyPolicyBindResourceApiServerAccess()
            self.api_server_access = temp_model.from_map(m.get('apiServerAccess'))

        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')

        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')

        if m.get('entityUserId') is not None:
            self.entity_user_id = m.get('entityUserId')

        if m.get('vpcCidr') is not None:
            self.vpc_cidr = m.get('vpcCidr')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class GetIntegrationPolicyResponseBodyPolicyBindResourceApiServerAccess(DaraModel):
    def __init__(
        self,
        acl_type: str = None,
        control_plane_accessible: bool = None,
        data_plane_accessible: bool = None,
        entries: List[str] = None,
        load_balancer_id: str = None,
    ):
        # The access control type of the Classic Load Balancer (CLB) listener. Valid values:
        # - off: Disabled.
        # - white: Whitelist.
        # - black: Blacklist.
        # This field is omitted for Network Load Balancer (NLB) instances.
        self.acl_type = acl_type
        # Indicates whether the control plane can access the internal API server. If this field is not returned, the accessibility cannot be determined in the current query.
        self.control_plane_accessible = control_plane_accessible
        # Indicates whether the data plane can access the internal API server. If this field is not returned, the accessibility cannot be determined in the current query.
        self.data_plane_accessible = data_plane_accessible
        # The access control entries for the internal API server port listener. Bare IP addresses are normalized to /32 or /128. This field is omitted for Network Load Balancer (NLB) instances.
        self.entries = entries
        # The ID of the internal load balancer instance for the control plane. Both Classic Load Balancer (CLB) instances with the lb- prefix and Network Load Balancer (NLB) instances with the nlb- prefix are supported.
        self.load_balancer_id = load_balancer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_type is not None:
            result['aclType'] = self.acl_type

        if self.control_plane_accessible is not None:
            result['controlPlaneAccessible'] = self.control_plane_accessible

        if self.data_plane_accessible is not None:
            result['dataPlaneAccessible'] = self.data_plane_accessible

        if self.entries is not None:
            result['entries'] = self.entries

        if self.load_balancer_id is not None:
            result['loadBalancerId'] = self.load_balancer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aclType') is not None:
            self.acl_type = m.get('aclType')

        if m.get('controlPlaneAccessible') is not None:
            self.control_plane_accessible = m.get('controlPlaneAccessible')

        if m.get('dataPlaneAccessible') is not None:
            self.data_plane_accessible = m.get('dataPlaneAccessible')

        if m.get('entries') is not None:
            self.entries = m.get('entries')

        if m.get('loadBalancerId') is not None:
            self.load_balancer_id = m.get('loadBalancerId')

        return self

