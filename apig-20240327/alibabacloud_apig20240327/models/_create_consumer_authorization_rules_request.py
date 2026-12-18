# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateConsumerAuthorizationRulesRequest(DaraModel):
    def __init__(
        self,
        authorization_rules: List[main_models.CreateConsumerAuthorizationRulesRequestAuthorizationRules] = None,
    ):
        # The consumer authorization rules.
        self.authorization_rules = authorization_rules

    def validate(self):
        if self.authorization_rules:
            for v1 in self.authorization_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['authorizationRules'] = []
        if self.authorization_rules is not None:
            for k1 in self.authorization_rules:
                result['authorizationRules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.authorization_rules = []
        if m.get('authorizationRules') is not None:
            for k1 in m.get('authorizationRules'):
                temp_model = main_models.CreateConsumerAuthorizationRulesRequestAuthorizationRules()
                self.authorization_rules.append(temp_model.from_map(k1))

        return self

class CreateConsumerAuthorizationRulesRequestAuthorizationRules(DaraModel):
    def __init__(
        self,
        consumer_group_id: str = None,
        consumer_id: str = None,
        expire_mode: str = None,
        expire_timestamp: int = None,
        principal_type: str = None,
        resource_identifier: main_models.CreateConsumerAuthorizationRulesRequestAuthorizationRulesResourceIdentifier = None,
        resource_type: str = None,
    ):
        # The ID of the consumer group. The ID must have the csg- prefix. This parameter is required when principalType is set to ConsumerGroup.
        self.consumer_group_id = consumer_group_id
        # The ID of the authorized consumer. The ID must have the cs- prefix. Specify either this parameter or consumerGroupId.
        self.consumer_id = consumer_id
        # The expiration mode. Currently, only LongTerm is supported.
        self.expire_mode = expire_mode
        # The expiration timestamp. Unit: milliseconds.
        self.expire_timestamp = expire_timestamp
        # The type of the authorization principal. Valid values: Consumer and ConsumerGroup. If this parameter is left empty, the default value Consumer is used for compatibility.
        self.principal_type = principal_type
        # The resource identifier, which is provided to non-standard code sources as a unique identifier for space reuse.
        self.resource_identifier = resource_identifier
        # The type of the target resource to be authorized. This parameter determines the ID type of resourceId in resourceIdentifier.
        self.resource_type = resource_type

    def validate(self):
        if self.resource_identifier:
            self.resource_identifier.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_id is not None:
            result['consumerGroupId'] = self.consumer_group_id

        if self.consumer_id is not None:
            result['consumerId'] = self.consumer_id

        if self.expire_mode is not None:
            result['expireMode'] = self.expire_mode

        if self.expire_timestamp is not None:
            result['expireTimestamp'] = self.expire_timestamp

        if self.principal_type is not None:
            result['principalType'] = self.principal_type

        if self.resource_identifier is not None:
            result['resourceIdentifier'] = self.resource_identifier.to_map()

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupId') is not None:
            self.consumer_group_id = m.get('consumerGroupId')

        if m.get('consumerId') is not None:
            self.consumer_id = m.get('consumerId')

        if m.get('expireMode') is not None:
            self.expire_mode = m.get('expireMode')

        if m.get('expireTimestamp') is not None:
            self.expire_timestamp = m.get('expireTimestamp')

        if m.get('principalType') is not None:
            self.principal_type = m.get('principalType')

        if m.get('resourceIdentifier') is not None:
            temp_model = main_models.CreateConsumerAuthorizationRulesRequestAuthorizationRulesResourceIdentifier()
            self.resource_identifier = temp_model.from_map(m.get('resourceIdentifier'))

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

class CreateConsumerAuthorizationRulesRequestAuthorizationRulesResourceIdentifier(DaraModel):
    def __init__(
        self,
        environment_id: str = None,
        gateway_id: str = None,
        parent_resource_id: str = None,
        resource_id: str = None,
        resources: List[str] = None,
    ):
        # The ID of the environment to which the target resource belongs.
        self.environment_id = environment_id
        # The ID of the gateway. If this field is provided, the server verifies the ownership and resolves the unique active default environment of the gateway. If this field and environmentId are provided at the same time, both must belong to the same gateway.
        self.gateway_id = gateway_id
        # The ID of the parent resource of the target resource. For example, if resourceType is set to HttpApiRoute, this parameter specifies the ID of the HTTP API to which the route belongs.
        self.parent_resource_id = parent_resource_id
        # The ID of the target resource to be authorized. The required ID type is determined by resourceType, and the prefix must match.
        self.resource_id = resource_id
        # The list of resource information attached to the resource identifier.
        self.resources = resources

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.parent_resource_id is not None:
            result['parentResourceId'] = self.parent_resource_id

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resources is not None:
            result['resources'] = self.resources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('parentResourceId') is not None:
            self.parent_resource_id = m.get('parentResourceId')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resources') is not None:
            self.resources = m.get('resources')

        return self

