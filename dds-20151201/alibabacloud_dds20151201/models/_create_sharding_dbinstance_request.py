# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dds20151201 import models as main_models
from darabonba.model import DaraModel

class CreateShardingDBInstanceRequest(DaraModel):
    def __init__(
        self,
        account_password: str = None,
        auto_renew: str = None,
        backup_id: str = None,
        charge_type: str = None,
        client_token: str = None,
        config_server: List[main_models.CreateShardingDBInstanceRequestConfigServer] = None,
        dbinstance_description: str = None,
        dest_region: str = None,
        dry_run: bool = None,
        encrypted: bool = None,
        encryption_key: str = None,
        engine: str = None,
        engine_version: str = None,
        global_security_group_ids: str = None,
        hidden_zone_id: str = None,
        maintain_end_time: str = None,
        maintain_start_time: str = None,
        mongos: List[main_models.CreateShardingDBInstanceRequestMongos] = None,
        network_type: str = None,
        open_search: bool = None,
        owner_account: str = None,
        owner_id: int = None,
        period: int = None,
        protocol_type: str = None,
        provisioned_iops: int = None,
        region_id: str = None,
        replica_set: List[main_models.CreateShardingDBInstanceRequestReplicaSet] = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        restore_time: str = None,
        restore_type: str = None,
        search_class: str = None,
        search_count: int = None,
        search_storage: int = None,
        secondary_zone_id: str = None,
        security_iplist: str = None,
        src_dbinstance_id: str = None,
        src_region: str = None,
        storage_engine: str = None,
        storage_type: str = None,
        ttlenabled: bool = None,
        tag: List[main_models.CreateShardingDBInstanceRequestTag] = None,
        v_switch_id: str = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The password of the root account. The password must meet the following requirements:
        # - It must contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters.
        # - Special characters include ! @ # $ % ^ & * ( ) _ + - =
        # - It must be 8 to 32 characters in length.
        # 
        # > For more information about how to resolve the issue where database connection fails because the account password in database connection string contains special characters, see [What do I do if database connection to an ApsaraDB for MongoDB instance fails because the account password in database connection string contains special characters?](https://help.aliyun.com/document_detail/471568.html).
        self.account_password = account_password
        # Specifies whether to enable auto-renewal for the instance. Valid values:
        # 
        # - **true**: enables auto-renewal.
        # - **false**: disables auto-renewal. In this case, you must manually renew the instance. This is the default value.
        # 
        # > This parameter is available only when the **ChargeType** parameter is set to **PrePaid**.
        self.auto_renew = auto_renew
        # The ID of the cluster backup.
        # 
        # 
        # > - This parameter is required only when RestoreType is set to 2 or 3.
        self.backup_id = backup_id
        # The billing method of the instance. Valid values:
        # 
        # - **PostPaid**: Pay-as-you-go. This is the default value.
        # - **PrePaid**: Subscription.
        # 
        # > If you set this parameter to **PrePaid**, you must also specify the **Period** parameter.
        self.charge_type = charge_type
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can use the client to generate the value, but you must make sure that the value is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The information of the Configserver nodes.
        # 
        # This parameter is required.
        self.config_server = config_server
        # The instance name. The value must meet the following requirements:
        # - It must start with a letter or Chinese character.
        # - It can contain digits, Chinese characters, letters, underscores (_), periods (.), and hyphens (-).
        # - It must be 2 to 256 characters in length.
        self.dbinstance_description = dbinstance_description
        # The region of the geo-redundant backup.
        self.dest_region = dest_region
        # Specifies whether to perform a dry run on the request. Valid values:
        # true: performs a dry run without executing the actual request. The system checks the request parameters, request format, service limits, and available resources. If the request fails the dry run, the corresponding error code is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # false: performs a dry run and executes the actual request if the request passes the dry run. This is the default value.
        self.dry_run = dry_run
        # Specifies whether to enable cloud disk encryption.
        self.encrypted = encrypted
        # The ID of the custom key.
        self.encryption_key = encryption_key
        # The database engine. Set the value to **MongoDB**.
        # 
        # This parameter is required.
        self.engine = engine
        # The database version number. Valid values:
        # - **8.0**
        # - **7.0**
        # - **6.0**
        # - **5.0**
        # - **4.4**
        # - **4.2**
        # - **4.0**
        # 
        # > - For more information about the constraints on storage DPI engines and versions, see [Versions and storage DPI engines](https://help.aliyun.com/document_detail/61906.html).
        # > - When you invoke this operation to clone instance, the value of this parameter must be the same as that of the source instance.
        # 
        # This parameter is required.
        self.engine_version = engine_version
        # The global IP address whitelist templates of the instance. Separate multiple templates with commas (,). Duplicate templates are not allowed.
        self.global_security_group_ids = global_security_group_ids
        # The secondary zone 2 for multi-zone deployment. Valid values:
        # - **cn-hangzhou-g**: Hangzhou Zone G.
        # - **cn-hangzhou-h**: Hangzhou Zone H.
        # - **cn-hangzhou-i**: Hangzhou Zone I.
        # - **cn-hongkong-b**: Hong Kong (China) Zone B.
        # - **cn-hongkong-c**: Hong Kong (China) Zone C.
        # - **cn-hongkong-d**: Hong Kong (China) Zone D.
        # - **cn-wulanchabu-a**: Ulanqab Zone A.
        # - **cn-wulanchabu-b**: Ulanqab Zone B.
        # - **cn-wulanchabu-c**: Ulanqab Zone C.
        # - **ap-southeast-1a**: Singapore Zone A.
        # - **ap-southeast-1b**: Singapore Zone B.
        # - **ap-southeast-1c**: Singapore Zone C.
        # - **ap-southeast-5a**: Jakarta Zone A.
        # - **ap-southeast-5b**: Jakarta Zone B.
        # - **ap-southeast-5c**: Jakarta Zone C.
        # - **eu-central-1a**: Frankfurt Zone A.
        # - **eu-central-1b**: Frankfurt Zone B.
        # - **eu-central-1c**: Frankfurt Zone C.
        # 
        # > - This parameter is available only when the instance uses cloud disks.
        # > - The value of this parameter cannot be the same as the value of **ZoneId** or **SecondaryZoneId**.
        # > - For more information about the multi-zone deployment policy for sharded cluster instances, see [Create a multi-zone sharded cluster instance](https://help.aliyun.com/document_detail/117865.html).
        self.hidden_zone_id = hidden_zone_id
        # The end time of the maintenance window.
        self.maintain_end_time = maintain_end_time
        # The start time of the maintenance window.
        self.maintain_start_time = maintain_start_time
        # The information of the mongos nodes.
        # 
        # This parameter is required.
        self.mongos = mongos
        # The network type of the instance. Valid values:
        # 
        # **VPC**: VPC.
        self.network_type = network_type
        # Specifies whether to enable the search node.
        self.open_search = open_search
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The subscription duration of the instance. Unit: months.
        # 
        # Valid values: **1** to **9**, **12**, **24**, **36**, and **60**.
        # > This parameter is required only when the **ChargeType** parameter is set to **PrePaid**.
        self.period = period
        # The type of the access protocol. Valid values:
        # - **mongodb**: MongoDB protocol.
        # - **dynamodb**: DynamoDB protocol.
        self.protocol_type = protocol_type
        # The provisioned IOPS.
        self.provisioned_iops = provisioned_iops
        # The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/61933.html) operation to query the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The information of the shard nodes.
        # 
        # This parameter is required.
        self.replica_set = replica_set
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The point in time to which you want to recover the instance. You can specify any point in time within the last seven days. Specify the time in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format. The time must be in UTC.
        # >You must specify this parameter only when you invoke this operation to clone instance. You must also specify the **SrcDBInstanceId** parameter.
        self.restore_time = restore_time
        # The backup recover instance.
        # 
        # - 1: recover the instance to a specified point in time
        # - 2: recover a released instance to a specified backup set
        # - 3: recover the instance to a specified geo-redundancy set
        self.restore_type = restore_type
        # The search node specifications.
        self.search_class = search_class
        # The number of search nodes. Default value: 2.
        self.search_count = search_count
        # The storage capacity of the search node. Unit: GB.
        self.search_storage = search_storage
        # The secondary zone 1 for multi-zone deployment. Valid values:
        # - **cn-hangzhou-g**: Hangzhou Zone G.
        # - **cn-hangzhou-h**: Hangzhou Zone H.
        # - **cn-hangzhou-i**: Hangzhou Zone I.
        # - **cn-hongkong-b**: Hong Kong (China) Zone B.
        # - **cn-hongkong-c**: Hong Kong (China) Zone C.
        # - **cn-hongkong-d**: Hong Kong (China) Zone D.
        # - **cn-wulanchabu-a**: Ulanqab Zone A.
        # - **cn-wulanchabu-b**: Ulanqab Zone B.
        # - **cn-wulanchabu-c**: Ulanqab Zone C.
        # - **ap-southeast-1a**: Singapore Zone A.
        # - **ap-southeast-1b**: Singapore Zone B.
        # - **ap-southeast-1c**: Singapore Zone C.
        # - **ap-southeast-5a**: Jakarta Zone A.
        # - **ap-southeast-5b**: Jakarta Zone B.
        # - **ap-southeast-5c**: Jakarta Zone C.
        # - **eu-central-1a**: Frankfurt Zone A.
        # - **eu-central-1b**: Frankfurt Zone B.
        # - **eu-central-1c**: Frankfurt Zone C.
        # >- This parameter is available only when the instance uses cloud disks.
        # >- The value of this parameter cannot be the same as the value of **ZoneId** or **HiddenZoneId**.
        # >- For more information about the multi-zone deployment policy for sharded cluster instances, see [Create a multi-zone sharded cluster instance](https://help.aliyun.com/document_detail/117865.html).
        self.secondary_zone_id = secondary_zone_id
        # The IP address whitelist of the instance. Separate multiple IP addresses with commas (,). Duplicate IP addresses are not allowed. The following formats are supported:
        # - 0.0.0.0/0
        # - IP addresses, such as 10.23.12.24.
        # - CIDR blocks, such as 10.23.12.0/24. 24 indicates the length of the prefix in the CIDR block, and the prefix length is 1 to 32.
        # 
        # > - You can add up to 1,000 IP addresses or CIDR blocks to the whitelist of an instance. The total number of IP addresses or CIDR blocks in all whitelist groups cannot exceed 1,000.
        # > - 0.0.0.0/0 indicates that all IP addresses can access the instance. This is a high-risk setting. Proceed with caution.
        self.security_iplist = security_iplist
        # The source instance ID.
        # >You must specify this parameter only when you invoke this operation to clone instance. You must also specify the **RestoreTime** parameter.
        self.src_dbinstance_id = src_dbinstance_id
        # The area of the source instance.
        # 
        # >- This parameter is required when the backup recover type is rebuilding a deleted instance.
        # >- This parameter is required when the backup recover type is cloning from a geo-redundancy.
        self.src_region = src_region
        # The storage DPI engine of the instance. Set the value to **WiredTiger**.
        # 
        # > - When you invoke this operation to clone instance, the value of this parameter must be the same as that of the source instance.
        # > - For more information about the constraints on storage DPI engines and versions, see [Versions and storage DPI engines](https://help.aliyun.com/document_detail/61906.html).
        self.storage_engine = storage_engine
        # The storage type. Valid values: 
        # 
        # - **cloud_essd1**: PL1 ESSD.
        # - **cloud_essd2**: PL2 ESSD.
        # - **cloud_essd3**: PL3 ESSD.
        # - **local_ssd**: Local SSD.
        # 
        # > - Instances that run MongoDB 4.4 or later support only cloud disks. If you do not specify this parameter, **cloud_essd1** is selected by default.
        # > - Instances that run MongoDB 4.2 or earlier support only local disks. If you do not specify this parameter, **local_ssd** is selected by default.
        self.storage_type = storage_type
        # Specifies whether to enable TTL index cleanup for the restored instance. A value of true or an empty value indicates that cleanup is enabled.
        self.ttlenabled = ttlenabled
        # The custom tags.
        self.tag = tag
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The VPC ID.
        self.vpc_id = vpc_id
        # The zone ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/61933.html) operation to query the zone ID.
        self.zone_id = zone_id

    def validate(self):
        if self.config_server:
            for v1 in self.config_server:
                 if v1:
                    v1.validate()
        if self.mongos:
            for v1 in self.mongos:
                 if v1:
                    v1.validate()
        if self.replica_set:
            for v1 in self.replica_set:
                 if v1:
                    v1.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_password is not None:
            result['AccountPassword'] = self.account_password

        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.backup_id is not None:
            result['BackupId'] = self.backup_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        result['ConfigServer'] = []
        if self.config_server is not None:
            for k1 in self.config_server:
                result['ConfigServer'].append(k1.to_map() if k1 else None)

        if self.dbinstance_description is not None:
            result['DBInstanceDescription'] = self.dbinstance_description

        if self.dest_region is not None:
            result['DestRegion'] = self.dest_region

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.encrypted is not None:
            result['Encrypted'] = self.encrypted

        if self.encryption_key is not None:
            result['EncryptionKey'] = self.encryption_key

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.global_security_group_ids is not None:
            result['GlobalSecurityGroupIds'] = self.global_security_group_ids

        if self.hidden_zone_id is not None:
            result['HiddenZoneId'] = self.hidden_zone_id

        if self.maintain_end_time is not None:
            result['MaintainEndTime'] = self.maintain_end_time

        if self.maintain_start_time is not None:
            result['MaintainStartTime'] = self.maintain_start_time

        result['Mongos'] = []
        if self.mongos is not None:
            for k1 in self.mongos:
                result['Mongos'].append(k1.to_map() if k1 else None)

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.open_search is not None:
            result['OpenSearch'] = self.open_search

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.period is not None:
            result['Period'] = self.period

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.provisioned_iops is not None:
            result['ProvisionedIops'] = self.provisioned_iops

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        result['ReplicaSet'] = []
        if self.replica_set is not None:
            for k1 in self.replica_set:
                result['ReplicaSet'].append(k1.to_map() if k1 else None)

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.restore_time is not None:
            result['RestoreTime'] = self.restore_time

        if self.restore_type is not None:
            result['RestoreType'] = self.restore_type

        if self.search_class is not None:
            result['SearchClass'] = self.search_class

        if self.search_count is not None:
            result['SearchCount'] = self.search_count

        if self.search_storage is not None:
            result['SearchStorage'] = self.search_storage

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.security_iplist is not None:
            result['SecurityIPList'] = self.security_iplist

        if self.src_dbinstance_id is not None:
            result['SrcDBInstanceId'] = self.src_dbinstance_id

        if self.src_region is not None:
            result['SrcRegion'] = self.src_region

        if self.storage_engine is not None:
            result['StorageEngine'] = self.storage_engine

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.ttlenabled is not None:
            result['TTLEnabled'] = self.ttlenabled

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountPassword') is not None:
            self.account_password = m.get('AccountPassword')

        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('BackupId') is not None:
            self.backup_id = m.get('BackupId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        self.config_server = []
        if m.get('ConfigServer') is not None:
            for k1 in m.get('ConfigServer'):
                temp_model = main_models.CreateShardingDBInstanceRequestConfigServer()
                self.config_server.append(temp_model.from_map(k1))

        if m.get('DBInstanceDescription') is not None:
            self.dbinstance_description = m.get('DBInstanceDescription')

        if m.get('DestRegion') is not None:
            self.dest_region = m.get('DestRegion')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('Encrypted') is not None:
            self.encrypted = m.get('Encrypted')

        if m.get('EncryptionKey') is not None:
            self.encryption_key = m.get('EncryptionKey')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('GlobalSecurityGroupIds') is not None:
            self.global_security_group_ids = m.get('GlobalSecurityGroupIds')

        if m.get('HiddenZoneId') is not None:
            self.hidden_zone_id = m.get('HiddenZoneId')

        if m.get('MaintainEndTime') is not None:
            self.maintain_end_time = m.get('MaintainEndTime')

        if m.get('MaintainStartTime') is not None:
            self.maintain_start_time = m.get('MaintainStartTime')

        self.mongos = []
        if m.get('Mongos') is not None:
            for k1 in m.get('Mongos'):
                temp_model = main_models.CreateShardingDBInstanceRequestMongos()
                self.mongos.append(temp_model.from_map(k1))

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('OpenSearch') is not None:
            self.open_search = m.get('OpenSearch')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('ProvisionedIops') is not None:
            self.provisioned_iops = m.get('ProvisionedIops')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        self.replica_set = []
        if m.get('ReplicaSet') is not None:
            for k1 in m.get('ReplicaSet'):
                temp_model = main_models.CreateShardingDBInstanceRequestReplicaSet()
                self.replica_set.append(temp_model.from_map(k1))

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('RestoreTime') is not None:
            self.restore_time = m.get('RestoreTime')

        if m.get('RestoreType') is not None:
            self.restore_type = m.get('RestoreType')

        if m.get('SearchClass') is not None:
            self.search_class = m.get('SearchClass')

        if m.get('SearchCount') is not None:
            self.search_count = m.get('SearchCount')

        if m.get('SearchStorage') is not None:
            self.search_storage = m.get('SearchStorage')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('SecurityIPList') is not None:
            self.security_iplist = m.get('SecurityIPList')

        if m.get('SrcDBInstanceId') is not None:
            self.src_dbinstance_id = m.get('SrcDBInstanceId')

        if m.get('SrcRegion') is not None:
            self.src_region = m.get('SrcRegion')

        if m.get('StorageEngine') is not None:
            self.storage_engine = m.get('StorageEngine')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('TTLEnabled') is not None:
            self.ttlenabled = m.get('TTLEnabled')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateShardingDBInstanceRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateShardingDBInstanceRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the tag.
        # > - **N** in the parameter name specifies the sequence number of the tag. For example, **Tag.1.Key** specifies the key of the first tag, and **Tag.2.Key** specifies the key of the second tag.
        self.key = key
        # The value of the tag.
        # > **N** in the parameter name specifies the sequence number of the tag. For example, **Tag.1.Value** specifies the value of the first tag, and **Tag.2.Value** specifies the value of the second tag.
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

class CreateShardingDBInstanceRequestReplicaSet(DaraModel):
    def __init__(
        self,
        class_: str = None,
        readonly_replicas: int = None,
        storage: int = None,
    ):
        # The specifications of the shard node. For more information, see [Sharded cluster instance types](https://help.aliyun.com/document_detail/311414.html).
        # 
        # > - **N** in the parameter name specifies the sequence number of the shard node. For example, **ReplicaSet.2.Class** specifies the specifications of the second shard node.
        # > - Valid values of **N**: **2** to **32**.
        # 
        # This parameter is required.
        self.class_ = class_
        # The number of read-only nodes in the shard node.
        # 
        # Valid values: **0** to **5**. Default value: **0**.
        # >**N** in the parameter name specifies the sequence number of the shard node. For example, **ReplicaSet.2.ReadonlyReplicas** specifies the number of read-only nodes in the second shard node.
        self.readonly_replicas = readonly_replicas
        # The storage capacity of the shard node. Unit: GB.
        # 
        # > - The valid values are subject to the instance specifications. For more information, see [Sharded cluster instance types](https://help.aliyun.com/document_detail/311414.html).
        # > - **N** in the parameter name specifies the sequence number of the shard node. For example, **ReplicaSet.2.Storage** specifies the storage capacity of the second shard node.
        # 
        # This parameter is required.
        self.storage = storage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_ is not None:
            result['Class'] = self.class_

        if self.readonly_replicas is not None:
            result['ReadonlyReplicas'] = self.readonly_replicas

        if self.storage is not None:
            result['Storage'] = self.storage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Class') is not None:
            self.class_ = m.get('Class')

        if m.get('ReadonlyReplicas') is not None:
            self.readonly_replicas = m.get('ReadonlyReplicas')

        if m.get('Storage') is not None:
            self.storage = m.get('Storage')

        return self

class CreateShardingDBInstanceRequestMongos(DaraModel):
    def __init__(
        self,
        class_: str = None,
    ):
        # The specifications of the mongos node. For more information, see [Sharded cluster instance types](https://help.aliyun.com/document_detail/311414.html).
        # 
        # > - **N** in the parameter name specifies the sequence number of the mongos node. For example, **Mongos.2.Class** specifies the specifications of the second mongos node.
        # > - Valid values of **N**: **2** to **32**.
        # 
        # This parameter is required.
        self.class_ = class_

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_ is not None:
            result['Class'] = self.class_

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Class') is not None:
            self.class_ = m.get('Class')

        return self

class CreateShardingDBInstanceRequestConfigServer(DaraModel):
    def __init__(
        self,
        class_: str = None,
        storage: int = None,
    ):
        # The specifications of the Configserver node. Valid values:
        # - **mdb.shard.2x.xlarge.d**: 4 cores, 8 GB (dedicated). This specification is supported only by instances that run MongoDB 4.4 or later.
        # - **dds.cs.mid**: 1 core, 2 GB (general-purpose). This specification is supported only by instances that run MongoDB 4.2 or earlier.
        # 
        # This parameter is required.
        self.class_ = class_
        # The storage capacity of the Configserver node. Unit: GB.
        # 
        # >The valid values are subject to the instance specifications. For more information, see [Sharded cluster instance types](https://help.aliyun.com/document_detail/311414.html).
        # 
        # This parameter is required.
        self.storage = storage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_ is not None:
            result['Class'] = self.class_

        if self.storage is not None:
            result['Storage'] = self.storage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Class') is not None:
            self.class_ = m.get('Class')

        if m.get('Storage') is not None:
            self.storage = m.get('Storage')

        return self

