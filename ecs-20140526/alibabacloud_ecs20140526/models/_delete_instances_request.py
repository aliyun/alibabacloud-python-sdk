# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteInstancesRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        force: bool = None,
        force_stop: bool = None,
        instance_id: List[str] = None,
        owner_account: str = None,
        owner_id: int = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        terminate_subscription: bool = None,
    ):
        # Ensures the idempotence of the request. You can generate a value for this parameter on the client to ensure that the value is unique across different requests. The **ClientToken** value can contain only ASCII characters and cannot exceed 64 characters in length. For more information, see [How to ensure idempotence](https://help.aliyun.com/document_detail/25693.html).
        self.client_token = client_token
        # Specifies whether to perform a dry run for this request.
        # 
        # - true: Sends a check request and does not query resource status. The check items include whether the AccessKey pair is valid, the authorization of the Resource Access Management (RAM) user, and whether the required parameters are specified. If the check fails, the corresponding error is returned. If the check succeeds, the error code DRYRUN.SUCCESS is returned.
        # - false: Sends a normal request. If the check succeeds, a 2XX HTTP status code is returned and the resource status is directly queried.
        # 
        # Default value: false.
        self.dry_run = dry_run
        # Specifies whether to forcibly release an Elastic Compute Service (ECS) instance that is in the **Running** (`Running`) state.
        # 
        # - true: Forcibly releases ECS instance that is in the **Running** (`Running`) state.
        # - false: Releases ECS instance normally. In this case, ECS instance must be in the **Stopped** (`Stopped`) state.
        # 
        # Default value: false.
        # >Warning: A forced release is equivalent to a power outage. Temporary data in the memory and storage of ECS instance is erased and cannot be recovered.
        self.force = force
        # Specifies whether to forcibly shut down an instance that is in the **Running** (`Running`) state before releasing it. This parameter takes effect only when `Force` is set to `true`. Valid values:
        # 
        # - true: Forcibly shuts down and releases the instance. This is equivalent to a typical power outage, and the instance directly enters the resource release process.
        # >Warning: A forced release is equivalent to a power outage. Temporary data in the memory and storage of the instance is erased and cannot be recovered.
        # - false: The system preferentially performs a standard shutdown process before releasing the instance. This mode causes the instance release process to last for a few minutes. You can configure business draining operations during the operating system shutdown to reduce noise in the business system.
        # 
        # Default value: true.
        self.force_stop = force_stop
        # The instance ID array. Array length: 1 to 100.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The region ID of the instance. You can call [DescribeRegions](https://help.aliyun.com/document_detail/25609.html) to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # Specifies whether to release expired subscription instances.
        # 
        # - true: Releases the instances.
        # - false: Does not release the instances.
        # 
        # Default value: false.
        self.terminate_subscription = terminate_subscription

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.force is not None:
            result['Force'] = self.force

        if self.force_stop is not None:
            result['ForceStop'] = self.force_stop

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.terminate_subscription is not None:
            result['TerminateSubscription'] = self.terminate_subscription

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('ForceStop') is not None:
            self.force_stop = m.get('ForceStop')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TerminateSubscription') is not None:
            self.terminate_subscription = m.get('TerminateSubscription')

        return self

