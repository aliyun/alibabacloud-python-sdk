# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MigrateDBClusterRequest(DaraModel):
    def __init__(
        self,
        compute_resource: str = None,
        dbcluster_id: str = None,
        dry_run: bool = None,
        owner_account: str = None,
        owner_id: int = None,
        product_form: str = None,
        product_version: str = None,
        reserved_node_count: int = None,
        reserved_node_size: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        secondary_vswitch_id: str = None,
        secondary_zone_id: str = None,
        shard_number: str = None,
        storage_resource: str = None,
        storage_resource_size: str = None,
    ):
        # The reserved compute resources. Valid values: 0 ACU to 4096 ACU. Step size: 16. 1 ACU is approximately equal to 1 core and 4 GB of memory.
        # > You must include the unit when you specify this parameter. Specify this parameter only when ProductForm is set to LegacyForm.
        self.compute_resource = compute_resource
        # The ID of the Data Warehouse Edition cluster.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # Specifies whether to only precheck the request. Default value: false. Valid values:
        # - **true**: Sends a check request to verify whether the migration requirements are met, and does **not** perform the actual migration.
        # - **false** (default): Sends a normal request.
        self.dry_run = dry_run
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The product form. Valid values:
        # - **IntegrationForm**: Integration form
        # - **LegacyForm**: Data Lakehouse Edition
        self.product_form = product_form
        # The product edition. Valid values:
        # - **BasicVersion**: Basic Edition
        # - **EnterpriseVersion**: Enterprise Edition
        # > Specify this parameter only when ProductForm is set to IntegrationForm.
        self.product_version = product_version
        # The number of reserved nodes. 
        # - For Enterprise Edition, the default value is 3 and the step size is 3.
        # - For Basic Edition, the default value is 1.
        # > Specify this parameter only when ProductForm is set to IntegrationForm.
        self.reserved_node_count = reserved_node_count
        # The node specifications for reserved storage resources. Valid values: 8 ACU, 12 ACU, and 16 ACU.
        # > You must include the unit when you specify this parameter. Specify this parameter only when ProductForm is set to IntegrationForm.
        self.reserved_node_size = reserved_node_size
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The ID of the secondary vSwitch.
        # > This parameter cannot be the same as the VSwitchId parameter.
        self.secondary_vswitch_id = secondary_vswitch_id
        # The ID of the secondary zone.
        # > This parameter cannot be the same as the ZoneId parameter.
        self.secondary_zone_id = secondary_zone_id
        # The number of shards. Specifies the number of shards for the instance after the migration.
        # > Specify this parameter only when ProductForm is set to LegacyForm.
        self.shard_number = shard_number
        # The reserved storage resources. Valid values: 0 ACU to 2064 ACU. The step size is equal to the number of ACUs specified by the StorageResourceSize parameter multiplied by 3 (default: 24 ACUs). 1 ACU is approximately equal to 1 core and 4 GB of memory.
        # > You must include the unit when you specify this parameter. Specify this parameter only when ProductForm is set to LegacyForm.
        self.storage_resource = storage_resource
        # The node specifications for reserved storage resources. Valid values: 8 ACU, 12 ACU, and 16 ACU.
        # > You must include the unit when you specify this parameter. Specify this parameter only when ProductForm is set to LegacyForm.
        self.storage_resource_size = storage_resource_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compute_resource is not None:
            result['ComputeResource'] = self.compute_resource

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.product_form is not None:
            result['ProductForm'] = self.product_form

        if self.product_version is not None:
            result['ProductVersion'] = self.product_version

        if self.reserved_node_count is not None:
            result['ReservedNodeCount'] = self.reserved_node_count

        if self.reserved_node_size is not None:
            result['ReservedNodeSize'] = self.reserved_node_size

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.secondary_vswitch_id is not None:
            result['SecondaryVSwitchId'] = self.secondary_vswitch_id

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.shard_number is not None:
            result['ShardNumber'] = self.shard_number

        if self.storage_resource is not None:
            result['StorageResource'] = self.storage_resource

        if self.storage_resource_size is not None:
            result['StorageResourceSize'] = self.storage_resource_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ComputeResource') is not None:
            self.compute_resource = m.get('ComputeResource')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ProductForm') is not None:
            self.product_form = m.get('ProductForm')

        if m.get('ProductVersion') is not None:
            self.product_version = m.get('ProductVersion')

        if m.get('ReservedNodeCount') is not None:
            self.reserved_node_count = m.get('ReservedNodeCount')

        if m.get('ReservedNodeSize') is not None:
            self.reserved_node_size = m.get('ReservedNodeSize')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SecondaryVSwitchId') is not None:
            self.secondary_vswitch_id = m.get('SecondaryVSwitchId')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('ShardNumber') is not None:
            self.shard_number = m.get('ShardNumber')

        if m.get('StorageResource') is not None:
            self.storage_resource = m.get('StorageResource')

        if m.get('StorageResourceSize') is not None:
            self.storage_resource_size = m.get('StorageResourceSize')

        return self

