# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDBClusterRequest(DaraModel):
    def __init__(
        self,
        compute_resource: str = None,
        dbcluster_category: str = None,
        dbcluster_id: str = None,
        dbnode_class: str = None,
        dbnode_group_count: str = None,
        dbnode_storage: str = None,
        disk_performance_level: str = None,
        elastic_ioresource: int = None,
        elastic_ioresource_size: str = None,
        executor_count: str = None,
        mode: str = None,
        modify_type: str = None,
        owner_account: str = None,
        owner_id: int = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        storage_resource: str = None,
    ):
        # The compute resource. You can call the [DescribeAvailableResource](https://help.aliyun.com/document_detail/190632.html) operation to query available compute resources in a specified region.
        # > This parameter is required when Mode is set to Flexible (elastic mode).
        self.compute_resource = compute_resource
        # The edition. Valid values:
        # - **Cluster**: Cluster Edition in reserved mode.
        # 
        # <props="china">
        # > You can purchase Cluster Edition in reserved mode only in regions in the Chinese mainland and the Singapore region. In the Singapore region, you can purchase Cluster Edition in reserved mode only in pay-as-you-go mode.
        # 
        # - **MixedStorage**: Cluster Edition in elastic mode (new version).
        # > If DBClusterCategory is set to Cluster, Mode must be set to Reserver. If DBClusterCategory is set to MixedStorage, Mode must be set to Flexible. Otherwise, the cluster fails to be created.
        self.dbcluster_category = dbcluster_category
        # The ID of the Data Warehouse Edition cluster.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The node specifications. Valid values:
        # - **C8**
        # - **C32**
        # > This parameter is required when Mode is set to Reserver (reserved mode).
        self.dbnode_class = dbnode_class
        # The number of node groups. Valid values: 1 to 200.
        # > This parameter is required when Mode is set to Reserver (reserved mode).
        self.dbnode_group_count = dbnode_group_count
        # The storage space of a node. Valid values:
        # <props="china">
        # - If the node class is C8, valid values are 100 to 1000 GB.
        # <props="intl">
        # - If the node class is C8, valid values are 100 to 2000 GB.
        # - If the node class is C32, valid values are 100 to 8000 GB.
        # 
        # > - This parameter is required when Mode is set to Reserver (reserved mode).
        # > - The step size is 100 GB for values less than 1000 GB, and 1000 GB for values of 1000 GB or greater.
        self.dbnode_storage = dbnode_storage
        # The performance level (PL) of the cloud disk. Valid values:
        # - PL0
        # - PL1
        # - PL2
        # - PL3
        self.disk_performance_level = disk_performance_level
        # The number of elastic I/O resources. The maximum number of elastic I/O resources that you can purchase varies based on the specification.
        # - If the elastic I/O resource specification is 8 cores and 64 GB, you can purchase up to 32 groups.
        # - If the elastic I/O resource specification is 12 cores and 96 GB, you can purchase up to 16 groups.
        self.elastic_ioresource = elastic_ioresource
        # The node specifications for a single node of elastic I/O resources. Valid values:
        # - **8Core64GB**: If the node specifications for a single node are set to **8Core64GB**, the specifications of a group of elastic I/O resources are 24 cores and 192 GB.
        # - **12Core96GB**: If the node specifications for a single node are set to **12Core96GB**, the specifications of a group of elastic I/O resources are 36 cores and 288 GB.
        # 
        # > This configuration is supported only when the cluster meets the following conditions:
        # > - The cluster must be in elastic mode.
        # > - The cluster is in the China (Guangzhou), China (Shenzhen), China (Hangzhou), China (Shanghai), China (Qingdao), China (Beijing), or China (Zhangjiakou) region, and has a compute resource of 16 cores and 64 GB (Cluster Edition) or higher specifications.
        # > - The cluster is in other regions and has a compute resource of 32 cores and 128 GB or higher specifications.
        self.elastic_ioresource_size = elastic_ioresource_size
        # Not applicable.
        self.executor_count = executor_count
        # The mode. Valid values:
        # 
        # - **Reserver**: reserved mode.
        # - **Flexible**: elastic mode.
        self.mode = mode
        # The modification type. Valid values:
        # 
        # - **Upgrade**: Upgrades the cluster.
        # - **Downgrade**: Downgrades the cluster.
        self.modify_type = modify_type
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/143074.html) operation to query available regions.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # Not applicable.
        self.storage_resource = storage_resource

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compute_resource is not None:
            result['ComputeResource'] = self.compute_resource

        if self.dbcluster_category is not None:
            result['DBClusterCategory'] = self.dbcluster_category

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbnode_class is not None:
            result['DBNodeClass'] = self.dbnode_class

        if self.dbnode_group_count is not None:
            result['DBNodeGroupCount'] = self.dbnode_group_count

        if self.dbnode_storage is not None:
            result['DBNodeStorage'] = self.dbnode_storage

        if self.disk_performance_level is not None:
            result['DiskPerformanceLevel'] = self.disk_performance_level

        if self.elastic_ioresource is not None:
            result['ElasticIOResource'] = self.elastic_ioresource

        if self.elastic_ioresource_size is not None:
            result['ElasticIOResourceSize'] = self.elastic_ioresource_size

        if self.executor_count is not None:
            result['ExecutorCount'] = self.executor_count

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.modify_type is not None:
            result['ModifyType'] = self.modify_type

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

        if self.storage_resource is not None:
            result['StorageResource'] = self.storage_resource

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ComputeResource') is not None:
            self.compute_resource = m.get('ComputeResource')

        if m.get('DBClusterCategory') is not None:
            self.dbcluster_category = m.get('DBClusterCategory')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBNodeClass') is not None:
            self.dbnode_class = m.get('DBNodeClass')

        if m.get('DBNodeGroupCount') is not None:
            self.dbnode_group_count = m.get('DBNodeGroupCount')

        if m.get('DBNodeStorage') is not None:
            self.dbnode_storage = m.get('DBNodeStorage')

        if m.get('DiskPerformanceLevel') is not None:
            self.disk_performance_level = m.get('DiskPerformanceLevel')

        if m.get('ElasticIOResource') is not None:
            self.elastic_ioresource = m.get('ElasticIOResource')

        if m.get('ElasticIOResourceSize') is not None:
            self.elastic_ioresource_size = m.get('ElasticIOResourceSize')

        if m.get('ExecutorCount') is not None:
            self.executor_count = m.get('ExecutorCount')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ModifyType') is not None:
            self.modify_type = m.get('ModifyType')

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

        if m.get('StorageResource') is not None:
            self.storage_resource = m.get('StorageResource')

        return self

