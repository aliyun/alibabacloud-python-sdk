# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDBResourceGroupShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        cluster_mode: str = None,
        cluster_size_resource: str = None,
        dbcluster_id: str = None,
        engine: str = None,
        engine_params_shrink: str = None,
        group_name: str = None,
        group_type: str = None,
        max_cluster_count: int = None,
        max_compute_resource: str = None,
        min_cluster_count: int = None,
        min_compute_resource: str = None,
        node_num: int = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The value is case-sensitive and can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The resource group mode. Valid values:
        # 
        # - **Disable** (default): regular mode
        # - **AutoScale**: auto scaling mode
        # - **ServerlessAutoScale**: serverless auto scaling mode
        # > For more information about the ServerlessAutoScale mode, see [Overview of serverless auto-scaling resource groups](https://help.aliyun.com/document_detail/3024701.html).
        self.cluster_mode = cluster_mode
        # The resource specifications of a single cluster, in ACUs.
        self.cluster_size_resource = cluster_size_resource
        # The cluster ID.
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/129857.html) operation to query the IDs of all Data Warehouse Edition clusters in the specified region.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The resource group engine. Valid values:
        # 
        # - **AnalyticDB** (default): AnalyticDB for MySQL engine
        # - **SparkWarehouse**: SparkWarehouse engine
        self.engine = engine
        # The configuration parameters for Spark applications, which apply to all Spark jobs executed in this resource group. To configure parameters for a specific Spark job, you can set them in the code when submitting the job.
        self.engine_params_shrink = engine_params_shrink
        # The name of the resource group.
        # - The name can be up to 255 characters in length.
        # - The name must start with a digit or an uppercase letter.
        # - The name can contain digits, uppercase letters, hyphens (-), and underscores (_).
        # 
        # This parameter is required.
        self.group_name = group_name
        # The query type. Valid values:
        # - **interactive** (default): interactive query mode
        # - **batch**: batch query mode
        # - **Job**: offline query mode
        self.group_type = group_type
        # The maximum number of clusters that can run in the resource group. The maximum value is 10.
        self.max_cluster_count = max_cluster_count
        # The maximum reserved compute resources, in ACUs.
        # - When the resource group type is Interactive, the maximum reserved compute resources is the currently unallocated resources of the cluster, and the step size is 16 ACUs.
        # - When the resource group type is Job, the maximum reserved compute resources is the currently unallocated resources of the cluster, and the step size is 8 ACUs.
        self.max_compute_resource = max_compute_resource
        # The minimum number of clusters that must run in the resource group. The minimum value is 1.
        self.min_cluster_count = min_cluster_count
        # The minimum reserved compute resources, in ACUs.
        # - When the resource group type is Interactive, the minimum reserved compute resources is 16 ACUs.
        # - When the resource group type is Job, the minimum reserved compute resources is 0 ACUs.
        self.min_compute_resource = min_compute_resource
        # The number of nodes. Default value: 0.
        # - Each node provides 16 cores and 64 GB of resources.
        # - The number of nodes cannot be excessively large. The total resources (number of nodes × 16 cores and 64 GB) must be less than or equal to the remaining available resources of the cluster.
        self.node_num = node_num
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cluster_mode is not None:
            result['ClusterMode'] = self.cluster_mode

        if self.cluster_size_resource is not None:
            result['ClusterSizeResource'] = self.cluster_size_resource

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_params_shrink is not None:
            result['EngineParams'] = self.engine_params_shrink

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.max_cluster_count is not None:
            result['MaxClusterCount'] = self.max_cluster_count

        if self.max_compute_resource is not None:
            result['MaxComputeResource'] = self.max_compute_resource

        if self.min_cluster_count is not None:
            result['MinClusterCount'] = self.min_cluster_count

        if self.min_compute_resource is not None:
            result['MinComputeResource'] = self.min_compute_resource

        if self.node_num is not None:
            result['NodeNum'] = self.node_num

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ClusterMode') is not None:
            self.cluster_mode = m.get('ClusterMode')

        if m.get('ClusterSizeResource') is not None:
            self.cluster_size_resource = m.get('ClusterSizeResource')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineParams') is not None:
            self.engine_params_shrink = m.get('EngineParams')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('MaxClusterCount') is not None:
            self.max_cluster_count = m.get('MaxClusterCount')

        if m.get('MaxComputeResource') is not None:
            self.max_compute_resource = m.get('MaxComputeResource')

        if m.get('MinClusterCount') is not None:
            self.min_cluster_count = m.get('MinClusterCount')

        if m.get('MinComputeResource') is not None:
            self.min_compute_resource = m.get('MinComputeResource')

        if m.get('NodeNum') is not None:
            self.node_num = m.get('NodeNum')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

