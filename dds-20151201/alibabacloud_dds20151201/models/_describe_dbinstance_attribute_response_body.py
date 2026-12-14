# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dds20151201 import models as main_models
from darabonba.model import DaraModel

class DescribeDBInstanceAttributeResponseBody(DaraModel):
    def __init__(
        self,
        dbinstances: main_models.DescribeDBInstanceAttributeResponseBodyDBInstances = None,
        request_id: str = None,
    ):
        self.dbinstances = dbinstances
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.dbinstances:
            self.dbinstances.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstances is not None:
            result['DBInstances'] = self.dbinstances.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstances') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstances()
            self.dbinstances = temp_model.from_map(m.get('DBInstances'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstances(DaraModel):
    def __init__(
        self,
        dbinstance: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstance] = None,
    ):
        self.dbinstance = dbinstance

    def validate(self):
        if self.dbinstance:
            for v1 in self.dbinstance:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DBInstance'] = []
        if self.dbinstance is not None:
            for k1 in self.dbinstance:
                result['DBInstance'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dbinstance = []
        if m.get('DBInstance') is not None:
            for k1 in m.get('DBInstance'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstance()
                self.dbinstance.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstance(DaraModel):
    def __init__(
        self,
        aigateway_enabled: bool = None,
        bursting_enabled: bool = None,
        capacity_unit: str = None,
        charge_type: str = None,
        cold_data_enabled: bool = None,
        configserver_list: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverList = None,
        creation_time: str = None,
        current_kernel_version: str = None,
        dbinstance_class: str = None,
        dbinstance_description: str = None,
        dbinstance_id: str = None,
        dbinstance_order_status: str = None,
        dbinstance_release_protection: bool = None,
        dbinstance_status: str = None,
        dbinstance_storage: int = None,
        dbinstance_type: str = None,
        destroy_time: str = None,
        disaster_recovery_info: str = None,
        ebs_bandwidth: int = None,
        ebs_iops: int = None,
        ecs_bandwidth: int = None,
        ecs_iops: int = None,
        encrypted: bool = None,
        encryption_key: str = None,
        engine: str = None,
        engine_version: str = None,
        expire_time: str = None,
        hidden_zone_id: str = None,
        kind_code: str = None,
        last_downgrade_time: str = None,
        lock_mode: str = None,
        maintain_end_time: str = None,
        maintain_start_time: str = None,
        max_connections: int = None,
        max_iops: int = None,
        max_mbps: int = None,
        mongos_list: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosList = None,
        network_type: str = None,
        protocol_type: str = None,
        provisioned_iops: int = None,
        readonly_replicas: str = None,
        region_id: str = None,
        replacate_id: str = None,
        replica_set_name: str = None,
        replica_sets: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSets = None,
        replication_factor: str = None,
        resource_group_id: str = None,
        search_node_class: str = None,
        search_node_count: int = None,
        search_node_storage: int = None,
        secondary_zone_id: str = None,
        shard_list: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardList = None,
        shard_search_nodes: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodes = None,
        storage_engine: str = None,
        storage_type: str = None,
        sync_percent: str = None,
        tags: main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTags = None,
        use_cluster_backup: bool = None,
        vpccloud_instance_ids: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        vpc_auth_mode: str = None,
        zone_id: str = None,
    ):
        self.aigateway_enabled = aigateway_enabled
        self.bursting_enabled = bursting_enabled
        self.capacity_unit = capacity_unit
        self.charge_type = charge_type
        self.cold_data_enabled = cold_data_enabled
        self.configserver_list = configserver_list
        self.creation_time = creation_time
        self.current_kernel_version = current_kernel_version
        self.dbinstance_class = dbinstance_class
        self.dbinstance_description = dbinstance_description
        self.dbinstance_id = dbinstance_id
        self.dbinstance_order_status = dbinstance_order_status
        self.dbinstance_release_protection = dbinstance_release_protection
        self.dbinstance_status = dbinstance_status
        self.dbinstance_storage = dbinstance_storage
        self.dbinstance_type = dbinstance_type
        self.destroy_time = destroy_time
        self.disaster_recovery_info = disaster_recovery_info
        self.ebs_bandwidth = ebs_bandwidth
        self.ebs_iops = ebs_iops
        self.ecs_bandwidth = ecs_bandwidth
        self.ecs_iops = ecs_iops
        self.encrypted = encrypted
        self.encryption_key = encryption_key
        self.engine = engine
        self.engine_version = engine_version
        self.expire_time = expire_time
        self.hidden_zone_id = hidden_zone_id
        self.kind_code = kind_code
        self.last_downgrade_time = last_downgrade_time
        self.lock_mode = lock_mode
        self.maintain_end_time = maintain_end_time
        self.maintain_start_time = maintain_start_time
        self.max_connections = max_connections
        self.max_iops = max_iops
        self.max_mbps = max_mbps
        self.mongos_list = mongos_list
        self.network_type = network_type
        self.protocol_type = protocol_type
        self.provisioned_iops = provisioned_iops
        self.readonly_replicas = readonly_replicas
        self.region_id = region_id
        self.replacate_id = replacate_id
        self.replica_set_name = replica_set_name
        self.replica_sets = replica_sets
        self.replication_factor = replication_factor
        self.resource_group_id = resource_group_id
        self.search_node_class = search_node_class
        self.search_node_count = search_node_count
        self.search_node_storage = search_node_storage
        self.secondary_zone_id = secondary_zone_id
        self.shard_list = shard_list
        self.shard_search_nodes = shard_search_nodes
        self.storage_engine = storage_engine
        self.storage_type = storage_type
        self.sync_percent = sync_percent
        self.tags = tags
        self.use_cluster_backup = use_cluster_backup
        self.vpccloud_instance_ids = vpccloud_instance_ids
        self.vpcid = vpcid
        self.v_switch_id = v_switch_id
        self.vpc_auth_mode = vpc_auth_mode
        self.zone_id = zone_id

    def validate(self):
        if self.configserver_list:
            self.configserver_list.validate()
        if self.mongos_list:
            self.mongos_list.validate()
        if self.replica_sets:
            self.replica_sets.validate()
        if self.shard_list:
            self.shard_list.validate()
        if self.shard_search_nodes:
            self.shard_search_nodes.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aigateway_enabled is not None:
            result['AIGatewayEnabled'] = self.aigateway_enabled

        if self.bursting_enabled is not None:
            result['BurstingEnabled'] = self.bursting_enabled

        if self.capacity_unit is not None:
            result['CapacityUnit'] = self.capacity_unit

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.cold_data_enabled is not None:
            result['ColdDataEnabled'] = self.cold_data_enabled

        if self.configserver_list is not None:
            result['ConfigserverList'] = self.configserver_list.to_map()

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.current_kernel_version is not None:
            result['CurrentKernelVersion'] = self.current_kernel_version

        if self.dbinstance_class is not None:
            result['DBInstanceClass'] = self.dbinstance_class

        if self.dbinstance_description is not None:
            result['DBInstanceDescription'] = self.dbinstance_description

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.dbinstance_order_status is not None:
            result['DBInstanceOrderStatus'] = self.dbinstance_order_status

        if self.dbinstance_release_protection is not None:
            result['DBInstanceReleaseProtection'] = self.dbinstance_release_protection

        if self.dbinstance_status is not None:
            result['DBInstanceStatus'] = self.dbinstance_status

        if self.dbinstance_storage is not None:
            result['DBInstanceStorage'] = self.dbinstance_storage

        if self.dbinstance_type is not None:
            result['DBInstanceType'] = self.dbinstance_type

        if self.destroy_time is not None:
            result['DestroyTime'] = self.destroy_time

        if self.disaster_recovery_info is not None:
            result['DisasterRecoveryInfo'] = self.disaster_recovery_info

        if self.ebs_bandwidth is not None:
            result['EbsBandwidth'] = self.ebs_bandwidth

        if self.ebs_iops is not None:
            result['EbsIOPS'] = self.ebs_iops

        if self.ecs_bandwidth is not None:
            result['EcsBandwidth'] = self.ecs_bandwidth

        if self.ecs_iops is not None:
            result['EcsIOPS'] = self.ecs_iops

        if self.encrypted is not None:
            result['Encrypted'] = self.encrypted

        if self.encryption_key is not None:
            result['EncryptionKey'] = self.encryption_key

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.hidden_zone_id is not None:
            result['HiddenZoneId'] = self.hidden_zone_id

        if self.kind_code is not None:
            result['KindCode'] = self.kind_code

        if self.last_downgrade_time is not None:
            result['LastDowngradeTime'] = self.last_downgrade_time

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.maintain_end_time is not None:
            result['MaintainEndTime'] = self.maintain_end_time

        if self.maintain_start_time is not None:
            result['MaintainStartTime'] = self.maintain_start_time

        if self.max_connections is not None:
            result['MaxConnections'] = self.max_connections

        if self.max_iops is not None:
            result['MaxIOPS'] = self.max_iops

        if self.max_mbps is not None:
            result['MaxMBPS'] = self.max_mbps

        if self.mongos_list is not None:
            result['MongosList'] = self.mongos_list.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.provisioned_iops is not None:
            result['ProvisionedIops'] = self.provisioned_iops

        if self.readonly_replicas is not None:
            result['ReadonlyReplicas'] = self.readonly_replicas

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.replacate_id is not None:
            result['ReplacateId'] = self.replacate_id

        if self.replica_set_name is not None:
            result['ReplicaSetName'] = self.replica_set_name

        if self.replica_sets is not None:
            result['ReplicaSets'] = self.replica_sets.to_map()

        if self.replication_factor is not None:
            result['ReplicationFactor'] = self.replication_factor

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.search_node_class is not None:
            result['SearchNodeClass'] = self.search_node_class

        if self.search_node_count is not None:
            result['SearchNodeCount'] = self.search_node_count

        if self.search_node_storage is not None:
            result['SearchNodeStorage'] = self.search_node_storage

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.shard_list is not None:
            result['ShardList'] = self.shard_list.to_map()

        if self.shard_search_nodes is not None:
            result['ShardSearchNodes'] = self.shard_search_nodes.to_map()

        if self.storage_engine is not None:
            result['StorageEngine'] = self.storage_engine

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.sync_percent is not None:
            result['SyncPercent'] = self.sync_percent

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.use_cluster_backup is not None:
            result['UseClusterBackup'] = self.use_cluster_backup

        if self.vpccloud_instance_ids is not None:
            result['VPCCloudInstanceIds'] = self.vpccloud_instance_ids

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_auth_mode is not None:
            result['VpcAuthMode'] = self.vpc_auth_mode

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AIGatewayEnabled') is not None:
            self.aigateway_enabled = m.get('AIGatewayEnabled')

        if m.get('BurstingEnabled') is not None:
            self.bursting_enabled = m.get('BurstingEnabled')

        if m.get('CapacityUnit') is not None:
            self.capacity_unit = m.get('CapacityUnit')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('ColdDataEnabled') is not None:
            self.cold_data_enabled = m.get('ColdDataEnabled')

        if m.get('ConfigserverList') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverList()
            self.configserver_list = temp_model.from_map(m.get('ConfigserverList'))

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('CurrentKernelVersion') is not None:
            self.current_kernel_version = m.get('CurrentKernelVersion')

        if m.get('DBInstanceClass') is not None:
            self.dbinstance_class = m.get('DBInstanceClass')

        if m.get('DBInstanceDescription') is not None:
            self.dbinstance_description = m.get('DBInstanceDescription')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DBInstanceOrderStatus') is not None:
            self.dbinstance_order_status = m.get('DBInstanceOrderStatus')

        if m.get('DBInstanceReleaseProtection') is not None:
            self.dbinstance_release_protection = m.get('DBInstanceReleaseProtection')

        if m.get('DBInstanceStatus') is not None:
            self.dbinstance_status = m.get('DBInstanceStatus')

        if m.get('DBInstanceStorage') is not None:
            self.dbinstance_storage = m.get('DBInstanceStorage')

        if m.get('DBInstanceType') is not None:
            self.dbinstance_type = m.get('DBInstanceType')

        if m.get('DestroyTime') is not None:
            self.destroy_time = m.get('DestroyTime')

        if m.get('DisasterRecoveryInfo') is not None:
            self.disaster_recovery_info = m.get('DisasterRecoveryInfo')

        if m.get('EbsBandwidth') is not None:
            self.ebs_bandwidth = m.get('EbsBandwidth')

        if m.get('EbsIOPS') is not None:
            self.ebs_iops = m.get('EbsIOPS')

        if m.get('EcsBandwidth') is not None:
            self.ecs_bandwidth = m.get('EcsBandwidth')

        if m.get('EcsIOPS') is not None:
            self.ecs_iops = m.get('EcsIOPS')

        if m.get('Encrypted') is not None:
            self.encrypted = m.get('Encrypted')

        if m.get('EncryptionKey') is not None:
            self.encryption_key = m.get('EncryptionKey')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('HiddenZoneId') is not None:
            self.hidden_zone_id = m.get('HiddenZoneId')

        if m.get('KindCode') is not None:
            self.kind_code = m.get('KindCode')

        if m.get('LastDowngradeTime') is not None:
            self.last_downgrade_time = m.get('LastDowngradeTime')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('MaintainEndTime') is not None:
            self.maintain_end_time = m.get('MaintainEndTime')

        if m.get('MaintainStartTime') is not None:
            self.maintain_start_time = m.get('MaintainStartTime')

        if m.get('MaxConnections') is not None:
            self.max_connections = m.get('MaxConnections')

        if m.get('MaxIOPS') is not None:
            self.max_iops = m.get('MaxIOPS')

        if m.get('MaxMBPS') is not None:
            self.max_mbps = m.get('MaxMBPS')

        if m.get('MongosList') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosList()
            self.mongos_list = temp_model.from_map(m.get('MongosList'))

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('ProvisionedIops') is not None:
            self.provisioned_iops = m.get('ProvisionedIops')

        if m.get('ReadonlyReplicas') is not None:
            self.readonly_replicas = m.get('ReadonlyReplicas')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReplacateId') is not None:
            self.replacate_id = m.get('ReplacateId')

        if m.get('ReplicaSetName') is not None:
            self.replica_set_name = m.get('ReplicaSetName')

        if m.get('ReplicaSets') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSets()
            self.replica_sets = temp_model.from_map(m.get('ReplicaSets'))

        if m.get('ReplicationFactor') is not None:
            self.replication_factor = m.get('ReplicationFactor')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SearchNodeClass') is not None:
            self.search_node_class = m.get('SearchNodeClass')

        if m.get('SearchNodeCount') is not None:
            self.search_node_count = m.get('SearchNodeCount')

        if m.get('SearchNodeStorage') is not None:
            self.search_node_storage = m.get('SearchNodeStorage')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('ShardList') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardList()
            self.shard_list = temp_model.from_map(m.get('ShardList'))

        if m.get('ShardSearchNodes') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodes()
            self.shard_search_nodes = temp_model.from_map(m.get('ShardSearchNodes'))

        if m.get('StorageEngine') is not None:
            self.storage_engine = m.get('StorageEngine')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('SyncPercent') is not None:
            self.sync_percent = m.get('SyncPercent')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('UseClusterBackup') is not None:
            self.use_cluster_backup = m.get('UseClusterBackup')

        if m.get('VPCCloudInstanceIds') is not None:
            self.vpccloud_instance_ids = m.get('VPCCloudInstanceIds')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcAuthMode') is not None:
            self.vpc_auth_mode = m.get('VpcAuthMode')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodes(DaraModel):
    def __init__(
        self,
        shard_search_nodes: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodesShardSearchNodes] = None,
    ):
        self.shard_search_nodes = shard_search_nodes

    def validate(self):
        if self.shard_search_nodes:
            for v1 in self.shard_search_nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ShardSearchNodes'] = []
        if self.shard_search_nodes is not None:
            for k1 in self.shard_search_nodes:
                result['ShardSearchNodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.shard_search_nodes = []
        if m.get('ShardSearchNodes') is not None:
            for k1 in m.get('ShardSearchNodes'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodesShardSearchNodes()
                self.shard_search_nodes.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardSearchNodesShardSearchNodes(DaraModel):
    def __init__(
        self,
        node_id: str = None,
        search_node_class: str = None,
        search_node_count: str = None,
        search_node_id: str = None,
        search_node_storage: str = None,
    ):
        self.node_id = node_id
        self.search_node_class = search_node_class
        self.search_node_count = search_node_count
        self.search_node_id = search_node_id
        self.search_node_storage = search_node_storage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.search_node_class is not None:
            result['SearchNodeClass'] = self.search_node_class

        if self.search_node_count is not None:
            result['SearchNodeCount'] = self.search_node_count

        if self.search_node_id is not None:
            result['SearchNodeId'] = self.search_node_id

        if self.search_node_storage is not None:
            result['SearchNodeStorage'] = self.search_node_storage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('SearchNodeClass') is not None:
            self.search_node_class = m.get('SearchNodeClass')

        if m.get('SearchNodeCount') is not None:
            self.search_node_count = m.get('SearchNodeCount')

        if m.get('SearchNodeId') is not None:
            self.search_node_id = m.get('SearchNodeId')

        if m.get('SearchNodeStorage') is not None:
            self.search_node_storage = m.get('SearchNodeStorage')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardList(DaraModel):
    def __init__(
        self,
        shard_attribute: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardListShardAttribute] = None,
    ):
        self.shard_attribute = shard_attribute

    def validate(self):
        if self.shard_attribute:
            for v1 in self.shard_attribute:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ShardAttribute'] = []
        if self.shard_attribute is not None:
            for k1 in self.shard_attribute:
                result['ShardAttribute'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.shard_attribute = []
        if m.get('ShardAttribute') is not None:
            for k1 in m.get('ShardAttribute'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardListShardAttribute()
                self.shard_attribute.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceShardListShardAttribute(DaraModel):
    def __init__(
        self,
        connect_string: str = None,
        current_kernel_version: str = None,
        drain_status: str = None,
        ebs_bandwidth: int = None,
        ebs_iops: int = None,
        ecs_bandwidth: int = None,
        ecs_iops: int = None,
        lock_mode: str = None,
        max_connections: int = None,
        max_disk_mbps: str = None,
        max_iops: int = None,
        node_class: str = None,
        node_description: str = None,
        node_id: str = None,
        node_storage: int = None,
        port: int = None,
        readonly_replicas: int = None,
        replica_set_name: str = None,
        status: str = None,
    ):
        self.connect_string = connect_string
        self.current_kernel_version = current_kernel_version
        # draining：数据迁移中；drained：数据已迁空。未返回时不能据此认定迁移完成。
        self.drain_status = drain_status
        self.ebs_bandwidth = ebs_bandwidth
        self.ebs_iops = ebs_iops
        self.ecs_bandwidth = ecs_bandwidth
        self.ecs_iops = ecs_iops
        self.lock_mode = lock_mode
        self.max_connections = max_connections
        self.max_disk_mbps = max_disk_mbps
        self.max_iops = max_iops
        self.node_class = node_class
        self.node_description = node_description
        self.node_id = node_id
        self.node_storage = node_storage
        self.port = port
        self.readonly_replicas = readonly_replicas
        self.replica_set_name = replica_set_name
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_string is not None:
            result['ConnectString'] = self.connect_string

        if self.current_kernel_version is not None:
            result['CurrentKernelVersion'] = self.current_kernel_version

        if self.drain_status is not None:
            result['DrainStatus'] = self.drain_status

        if self.ebs_bandwidth is not None:
            result['EbsBandwidth'] = self.ebs_bandwidth

        if self.ebs_iops is not None:
            result['EbsIOPS'] = self.ebs_iops

        if self.ecs_bandwidth is not None:
            result['EcsBandwidth'] = self.ecs_bandwidth

        if self.ecs_iops is not None:
            result['EcsIOPS'] = self.ecs_iops

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.max_connections is not None:
            result['MaxConnections'] = self.max_connections

        if self.max_disk_mbps is not None:
            result['MaxDiskMbps'] = self.max_disk_mbps

        if self.max_iops is not None:
            result['MaxIOPS'] = self.max_iops

        if self.node_class is not None:
            result['NodeClass'] = self.node_class

        if self.node_description is not None:
            result['NodeDescription'] = self.node_description

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_storage is not None:
            result['NodeStorage'] = self.node_storage

        if self.port is not None:
            result['Port'] = self.port

        if self.readonly_replicas is not None:
            result['ReadonlyReplicas'] = self.readonly_replicas

        if self.replica_set_name is not None:
            result['ReplicaSetName'] = self.replica_set_name

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectString') is not None:
            self.connect_string = m.get('ConnectString')

        if m.get('CurrentKernelVersion') is not None:
            self.current_kernel_version = m.get('CurrentKernelVersion')

        if m.get('DrainStatus') is not None:
            self.drain_status = m.get('DrainStatus')

        if m.get('EbsBandwidth') is not None:
            self.ebs_bandwidth = m.get('EbsBandwidth')

        if m.get('EbsIOPS') is not None:
            self.ebs_iops = m.get('EbsIOPS')

        if m.get('EcsBandwidth') is not None:
            self.ecs_bandwidth = m.get('EcsBandwidth')

        if m.get('EcsIOPS') is not None:
            self.ecs_iops = m.get('EcsIOPS')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('MaxConnections') is not None:
            self.max_connections = m.get('MaxConnections')

        if m.get('MaxDiskMbps') is not None:
            self.max_disk_mbps = m.get('MaxDiskMbps')

        if m.get('MaxIOPS') is not None:
            self.max_iops = m.get('MaxIOPS')

        if m.get('NodeClass') is not None:
            self.node_class = m.get('NodeClass')

        if m.get('NodeDescription') is not None:
            self.node_description = m.get('NodeDescription')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeStorage') is not None:
            self.node_storage = m.get('NodeStorage')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('ReadonlyReplicas') is not None:
            self.readonly_replicas = m.get('ReadonlyReplicas')

        if m.get('ReplicaSetName') is not None:
            self.replica_set_name = m.get('ReplicaSetName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSets(DaraModel):
    def __init__(
        self,
        replica_set: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSetsReplicaSet] = None,
    ):
        self.replica_set = replica_set

    def validate(self):
        if self.replica_set:
            for v1 in self.replica_set:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ReplicaSet'] = []
        if self.replica_set is not None:
            for k1 in self.replica_set:
                result['ReplicaSet'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.replica_set = []
        if m.get('ReplicaSet') is not None:
            for k1 in m.get('ReplicaSet'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSetsReplicaSet()
                self.replica_set.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceReplicaSetsReplicaSet(DaraModel):
    def __init__(
        self,
        connection_domain: str = None,
        connection_port: str = None,
        network_type: str = None,
        replica_set_role: str = None,
        vpccloud_instance_id: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
    ):
        self.connection_domain = connection_domain
        self.connection_port = connection_port
        self.network_type = network_type
        self.replica_set_role = replica_set_role
        self.vpccloud_instance_id = vpccloud_instance_id
        self.vpcid = vpcid
        self.v_switch_id = v_switch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_domain is not None:
            result['ConnectionDomain'] = self.connection_domain

        if self.connection_port is not None:
            result['ConnectionPort'] = self.connection_port

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.replica_set_role is not None:
            result['ReplicaSetRole'] = self.replica_set_role

        if self.vpccloud_instance_id is not None:
            result['VPCCloudInstanceId'] = self.vpccloud_instance_id

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionDomain') is not None:
            self.connection_domain = m.get('ConnectionDomain')

        if m.get('ConnectionPort') is not None:
            self.connection_port = m.get('ConnectionPort')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('ReplicaSetRole') is not None:
            self.replica_set_role = m.get('ReplicaSetRole')

        if m.get('VPCCloudInstanceId') is not None:
            self.vpccloud_instance_id = m.get('VPCCloudInstanceId')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosList(DaraModel):
    def __init__(
        self,
        mongos_attribute: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosListMongosAttribute] = None,
    ):
        self.mongos_attribute = mongos_attribute

    def validate(self):
        if self.mongos_attribute:
            for v1 in self.mongos_attribute:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['MongosAttribute'] = []
        if self.mongos_attribute is not None:
            for k1 in self.mongos_attribute:
                result['MongosAttribute'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mongos_attribute = []
        if m.get('MongosAttribute') is not None:
            for k1 in m.get('MongosAttribute'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosListMongosAttribute()
                self.mongos_attribute.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceMongosListMongosAttribute(DaraModel):
    def __init__(
        self,
        connect_sting: str = None,
        connect_string: str = None,
        current_kernel_version: str = None,
        lock_mode: str = None,
        max_connections: int = None,
        max_iops: int = None,
        node_class: str = None,
        node_description: str = None,
        node_id: str = None,
        port: int = None,
        status: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        vpc_cloud_instance_id: str = None,
    ):
        self.connect_sting = connect_sting
        self.connect_string = connect_string
        self.current_kernel_version = current_kernel_version
        self.lock_mode = lock_mode
        self.max_connections = max_connections
        self.max_iops = max_iops
        self.node_class = node_class
        self.node_description = node_description
        self.node_id = node_id
        self.port = port
        self.status = status
        self.vpcid = vpcid
        self.v_switch_id = v_switch_id
        self.vpc_cloud_instance_id = vpc_cloud_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_sting is not None:
            result['ConnectSting'] = self.connect_sting

        if self.connect_string is not None:
            result['ConnectString'] = self.connect_string

        if self.current_kernel_version is not None:
            result['CurrentKernelVersion'] = self.current_kernel_version

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.max_connections is not None:
            result['MaxConnections'] = self.max_connections

        if self.max_iops is not None:
            result['MaxIOPS'] = self.max_iops

        if self.node_class is not None:
            result['NodeClass'] = self.node_class

        if self.node_description is not None:
            result['NodeDescription'] = self.node_description

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.port is not None:
            result['Port'] = self.port

        if self.status is not None:
            result['Status'] = self.status

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_cloud_instance_id is not None:
            result['VpcCloudInstanceId'] = self.vpc_cloud_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectSting') is not None:
            self.connect_sting = m.get('ConnectSting')

        if m.get('ConnectString') is not None:
            self.connect_string = m.get('ConnectString')

        if m.get('CurrentKernelVersion') is not None:
            self.current_kernel_version = m.get('CurrentKernelVersion')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('MaxConnections') is not None:
            self.max_connections = m.get('MaxConnections')

        if m.get('MaxIOPS') is not None:
            self.max_iops = m.get('MaxIOPS')

        if m.get('NodeClass') is not None:
            self.node_class = m.get('NodeClass')

        if m.get('NodeDescription') is not None:
            self.node_description = m.get('NodeDescription')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcCloudInstanceId') is not None:
            self.vpc_cloud_instance_id = m.get('VpcCloudInstanceId')

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverList(DaraModel):
    def __init__(
        self,
        configserver_attribute: List[main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverListConfigserverAttribute] = None,
    ):
        self.configserver_attribute = configserver_attribute

    def validate(self):
        if self.configserver_attribute:
            for v1 in self.configserver_attribute:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ConfigserverAttribute'] = []
        if self.configserver_attribute is not None:
            for k1 in self.configserver_attribute:
                result['ConfigserverAttribute'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.configserver_attribute = []
        if m.get('ConfigserverAttribute') is not None:
            for k1 in m.get('ConfigserverAttribute'):
                temp_model = main_models.DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverListConfigserverAttribute()
                self.configserver_attribute.append(temp_model.from_map(k1))

        return self

class DescribeDBInstanceAttributeResponseBodyDBInstancesDBInstanceConfigserverListConfigserverAttribute(DaraModel):
    def __init__(
        self,
        connect_string: str = None,
        current_kernel_version: str = None,
        lock_mode: str = None,
        max_connections: int = None,
        max_iops: int = None,
        node_class: str = None,
        node_description: str = None,
        node_id: str = None,
        node_storage: int = None,
        port: int = None,
        status: str = None,
    ):
        self.connect_string = connect_string
        self.current_kernel_version = current_kernel_version
        self.lock_mode = lock_mode
        self.max_connections = max_connections
        self.max_iops = max_iops
        self.node_class = node_class
        self.node_description = node_description
        self.node_id = node_id
        self.node_storage = node_storage
        self.port = port
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_string is not None:
            result['ConnectString'] = self.connect_string

        if self.current_kernel_version is not None:
            result['CurrentKernelVersion'] = self.current_kernel_version

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.max_connections is not None:
            result['MaxConnections'] = self.max_connections

        if self.max_iops is not None:
            result['MaxIOPS'] = self.max_iops

        if self.node_class is not None:
            result['NodeClass'] = self.node_class

        if self.node_description is not None:
            result['NodeDescription'] = self.node_description

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_storage is not None:
            result['NodeStorage'] = self.node_storage

        if self.port is not None:
            result['Port'] = self.port

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectString') is not None:
            self.connect_string = m.get('ConnectString')

        if m.get('CurrentKernelVersion') is not None:
            self.current_kernel_version = m.get('CurrentKernelVersion')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('MaxConnections') is not None:
            self.max_connections = m.get('MaxConnections')

        if m.get('MaxIOPS') is not None:
            self.max_iops = m.get('MaxIOPS')

        if m.get('NodeClass') is not None:
            self.node_class = m.get('NodeClass')

        if m.get('NodeDescription') is not None:
            self.node_description = m.get('NodeDescription')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeStorage') is not None:
            self.node_storage = m.get('NodeStorage')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

