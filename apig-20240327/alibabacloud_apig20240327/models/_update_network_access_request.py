# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNetworkAccessRequest(DaraModel):
    def __init__(
        self,
        endpoint_security_group_id: str = None,
        expected_operation_id: str = None,
        network_access_type: str = None,
    ):
        # The ID of the unmanaged security group required when adding a private network endpoint. The security group must belong to the original user VPC. Security groups are not changed for other directions. For explicit retries, use the original operation parameters.
        self.endpoint_security_group_id = endpoint_security_group_id
        # The ID of the original operation for explicit retries. The ID must match the current incomplete operation or the most recently completed operation that has not been overridden by a subsequent operation. The target and security group parameters must be consistent. An overridden old ID returns a conflict.
        self.expected_operation_id = expected_operation_id
        # The expected network access type after the change. For example, if public network access is added to a private network gateway, set this parameter to private&pubnet. If private network access is removed from a gateway that supports both public and private network access, set this parameter to pubnet.
        # 
        # This parameter is required.
        self.network_access_type = network_access_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint_security_group_id is not None:
            result['endpointSecurityGroupId'] = self.endpoint_security_group_id

        if self.expected_operation_id is not None:
            result['expectedOperationId'] = self.expected_operation_id

        if self.network_access_type is not None:
            result['networkAccessType'] = self.network_access_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endpointSecurityGroupId') is not None:
            self.endpoint_security_group_id = m.get('endpointSecurityGroupId')

        if m.get('expectedOperationId') is not None:
            self.expected_operation_id = m.get('expectedOperationId')

        if m.get('networkAccessType') is not None:
            self.network_access_type = m.get('networkAccessType')

        return self

