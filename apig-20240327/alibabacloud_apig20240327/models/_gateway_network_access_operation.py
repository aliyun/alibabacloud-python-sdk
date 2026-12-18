# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GatewayNetworkAccessOperation(DaraModel):
    def __init__(
        self,
        effective_network_access_type: str = None,
        endpoint_security_group_id: str = None,
        last_error_code: str = None,
        last_error_message: str = None,
        observed_at: str = None,
        operation_id: str = None,
        resource_may_be_charged: bool = None,
        retryable: bool = None,
        source_network_access_type: str = None,
        stage: str = None,
        status: str = None,
        target_network_access_type: str = None,
    ):
        # The currently effective mode, distinguished from the target mode being implemented.
        self.effective_network_access_type = effective_network_access_type
        # The private network security group ID fixed for this operation. The original value must be used for recovery operations.
        self.endpoint_security_group_id = endpoint_security_group_id
        # The error code of the most recent operation.
        self.last_error_code = last_error_code
        # The error details of the most recent operation.
        self.last_error_message = last_error_message
        # The most recent observation time in RFC3339 format.
        self.observed_at = observed_at
        # The ID of the network change operation. Explicit retries must include the original ID.
        self.operation_id = operation_id
        # Indicates whether uncleared endpoint resources remain, which may continue to incur charges.
        self.resource_may_be_charged = resource_may_be_charged
        # Specifies whether a retry with the original operation ID and parameters is allowed after a failure.
        self.retryable = retryable
        # The effective mode at the start of the operation: Internet, Intranet, or InternetAndIntranet.
        self.source_network_access_type = source_network_access_type
        # The most recently persisted execution stage.
        self.stage = stage
        # The operation status: Processing, Failed, or Succeeded. Only Succeeded indicates that the change is complete.
        self.status = status
        # The target mode for this operation: Internet, Intranet, or InternetAndIntranet.
        self.target_network_access_type = target_network_access_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.effective_network_access_type is not None:
            result['effectiveNetworkAccessType'] = self.effective_network_access_type

        if self.endpoint_security_group_id is not None:
            result['endpointSecurityGroupId'] = self.endpoint_security_group_id

        if self.last_error_code is not None:
            result['lastErrorCode'] = self.last_error_code

        if self.last_error_message is not None:
            result['lastErrorMessage'] = self.last_error_message

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.resource_may_be_charged is not None:
            result['resourceMayBeCharged'] = self.resource_may_be_charged

        if self.retryable is not None:
            result['retryable'] = self.retryable

        if self.source_network_access_type is not None:
            result['sourceNetworkAccessType'] = self.source_network_access_type

        if self.stage is not None:
            result['stage'] = self.stage

        if self.status is not None:
            result['status'] = self.status

        if self.target_network_access_type is not None:
            result['targetNetworkAccessType'] = self.target_network_access_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('effectiveNetworkAccessType') is not None:
            self.effective_network_access_type = m.get('effectiveNetworkAccessType')

        if m.get('endpointSecurityGroupId') is not None:
            self.endpoint_security_group_id = m.get('endpointSecurityGroupId')

        if m.get('lastErrorCode') is not None:
            self.last_error_code = m.get('lastErrorCode')

        if m.get('lastErrorMessage') is not None:
            self.last_error_message = m.get('lastErrorMessage')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('resourceMayBeCharged') is not None:
            self.resource_may_be_charged = m.get('resourceMayBeCharged')

        if m.get('retryable') is not None:
            self.retryable = m.get('retryable')

        if m.get('sourceNetworkAccessType') is not None:
            self.source_network_access_type = m.get('sourceNetworkAccessType')

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('targetNetworkAccessType') is not None:
            self.target_network_access_type = m.get('targetNetworkAccessType')

        return self

