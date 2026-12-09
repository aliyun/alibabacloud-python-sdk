# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDBClusterShardNumberRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        dry_run: bool = None,
        is_rollback: bool = None,
        new_shard_number: int = None,
        owner_account: str = None,
        owner_id: int = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        switch_time: str = None,
        switch_time_mode: int = None,
    ):
        # The ID of the AnalyticDB for MySQL Data Warehouse Edition cluster.
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/129857.html) operation to query the IDs of all AnalyticDB for MySQL Data Warehouse Edition clusters in the specified region.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # Specifies whether to only precheck the request. Default value: false. Valid values:
        # - true: Sends a check request to verify whether the instance meets the prerequisites for modifying the number of shards and whether the specified target number of shards is valid. The modification is **not** executed.
        # - false (default): Sends a normal request. After the request passes the check, a background task is triggered to change the number of shards for the cluster.
        self.dry_run = dry_run
        # Specifies whether to roll back the operation.
        self.is_rollback = is_rollback
        # The target number of shards.
        self.new_shard_number = new_shard_number
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The region ID.
        # > You can call the [DescribeRegions](https://help.aliyun.com/document_detail/143074.html) operation to query region IDs.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The time when the system executes the operation for the target pending O&M event. Specify the time in the `yyyy-MM-ddTHH:mm:ssZ` format. The time must be in UTC.
        self.switch_time = switch_time
        # The execution time of the modification. Valid values:
        # 
        # - **0**: Default value. The modification is executed immediately.
        # - **1**: The modification is executed within the O&M window of the instance.
        # - **2**: The modification is executed at a specified time. If you set this parameter to 2, you must also specify the **SwitchTime** parameter.
        self.switch_time_mode = switch_time_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.is_rollback is not None:
            result['IsRollback'] = self.is_rollback

        if self.new_shard_number is not None:
            result['NewShardNumber'] = self.new_shard_number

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

        if self.switch_time is not None:
            result['SwitchTime'] = self.switch_time

        if self.switch_time_mode is not None:
            result['SwitchTimeMode'] = self.switch_time_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('IsRollback') is not None:
            self.is_rollback = m.get('IsRollback')

        if m.get('NewShardNumber') is not None:
            self.new_shard_number = m.get('NewShardNumber')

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

        if m.get('SwitchTime') is not None:
            self.switch_time = m.get('SwitchTime')

        if m.get('SwitchTimeMode') is not None:
            self.switch_time_mode = m.get('SwitchTimeMode')

        return self

