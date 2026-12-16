# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAclRequest(DaraModel):
    def __init__(
        self,
        acl_operation_type: str = None,
        acl_operation_types: str = None,
        acl_permission_type: str = None,
        acl_resource_name: str = None,
        acl_resource_pattern_type: str = None,
        acl_resource_type: str = None,
        host: str = None,
        instance_id: str = None,
        region_id: str = None,
        username: str = None,
    ):
        # The operation type. Valid values:
        # 
        # - **Write**: write
        # 
        # - **Read**: read
        # 
        # - **Describe**: read a transactional ID
        # - **IdempotentWrite**: perform an idempotent write to a cluster
        # - **IDEMPOTENT_WRITE**: perform an idempotent write to a cluster. Available only for serverless instances.
        # - **DESCRIBE_CONFIGS**: query configurations. Available only for serverless instances.
        # 
        # This parameter is required.
        self.acl_operation_type = acl_operation_type
        # The operation types for batch authorization. Separate multiple operations with commas (,). Valid values:
        # 
        # - **Write**: write
        # 
        # - **Read**: read
        # 
        # - **Describe**: read a transactional ID
        # - **IdempotentWrite**: perform an idempotent write to a cluster
        # - **IDEMPOTENT_WRITE**: perform an idempotent write to a cluster. Available only for serverless instances.
        # - **DESCRIBE_CONFIGS**: query configurations. Available only for serverless instances.
        # 
        # 
        # > This parameter is supported only for serverless instances.
        self.acl_operation_types = acl_operation_types
        # The authorization method. Valid values:
        # - **DENY**: deny.
        #  
        # - **ALLOW**: allow.
        # 
        # > This parameter is supported only for serverless instances.
        self.acl_permission_type = acl_permission_type
        # The resource name.
        # 
        # - The name of the resource. It can be a topic name, a group ID, a cluster name, or a transactional ID.
        # 
        # - You can use an asterisk (*) to specify all resources of this type.
        # 
        # 
        # > 
        # > - You can query the authorized resources by using an asterisk (*) only after you grant permissions to all resources.
        # 
        # This parameter is required.
        self.acl_resource_name = acl_resource_name
        # The matching mode. Valid values:
        # 
        # - **LITERAL**: exact match
        # 
        # - **PREFIXED**: prefix match
        # 
        # This parameter is required.
        self.acl_resource_pattern_type = acl_resource_pattern_type
        # The resource type. Valid values:
        # 
        # - **Topic**: topic
        # 
        # - **Group**: consumer group
        # - **Cluster**: instance
        # - **TransactionalId**: transactional ID
        # 
        # This parameter is required.
        self.acl_resource_type = acl_resource_type
        # The source IP address.
        # >- Only specific IP addresses or an asterisk (*) (which allows all IP addresses) are supported. CIDR blocks are not supported.
        # >- This parameter is supported only for serverless instances.
        self.host = host
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The username.
        # 
        # - Before calling this API, you must create a SASL user by calling CreateSaslUser. You can query existing users by calling DescribeSaslUsers.
        # - You can use an asterisk (*) to specify all usernames.
        # 
        # > You can query the authorized users by using an asterisk (*) only after you grant permissions to all users.
        # 
        # This parameter is required.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_operation_type is not None:
            result['AclOperationType'] = self.acl_operation_type

        if self.acl_operation_types is not None:
            result['AclOperationTypes'] = self.acl_operation_types

        if self.acl_permission_type is not None:
            result['AclPermissionType'] = self.acl_permission_type

        if self.acl_resource_name is not None:
            result['AclResourceName'] = self.acl_resource_name

        if self.acl_resource_pattern_type is not None:
            result['AclResourcePatternType'] = self.acl_resource_pattern_type

        if self.acl_resource_type is not None:
            result['AclResourceType'] = self.acl_resource_type

        if self.host is not None:
            result['Host'] = self.host

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclOperationType') is not None:
            self.acl_operation_type = m.get('AclOperationType')

        if m.get('AclOperationTypes') is not None:
            self.acl_operation_types = m.get('AclOperationTypes')

        if m.get('AclPermissionType') is not None:
            self.acl_permission_type = m.get('AclPermissionType')

        if m.get('AclResourceName') is not None:
            self.acl_resource_name = m.get('AclResourceName')

        if m.get('AclResourcePatternType') is not None:
            self.acl_resource_pattern_type = m.get('AclResourcePatternType')

        if m.get('AclResourceType') is not None:
            self.acl_resource_type = m.get('AclResourceType')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

