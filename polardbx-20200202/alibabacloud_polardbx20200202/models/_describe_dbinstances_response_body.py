# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardbx20200202 import models as main_models
from darabonba.model import DaraModel

class DescribeDBInstancesResponseBody(DaraModel):
    def __init__(
        self,
        dbinstances: List[main_models.DescribeDBInstancesResponseBodyDBInstances] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_number: int = None,
    ):
        # The list of instances.
        self.dbinstances = dbinstances
        # The page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_number = total_number

    def validate(self):
        if self.dbinstances:
            for v1 in self.dbinstances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DBInstances'] = []
        if self.dbinstances is not None:
            for k1 in self.dbinstances:
                result['DBInstances'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_number is not None:
            result['TotalNumber'] = self.total_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dbinstances = []
        if m.get('DBInstances') is not None:
            for k1 in m.get('DBInstances'):
                temp_model = main_models.DescribeDBInstancesResponseBodyDBInstances()
                self.dbinstances.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalNumber') is not None:
            self.total_number = m.get('TotalNumber')

        return self

class DescribeDBInstancesResponseBodyDBInstances(DaraModel):
    def __init__(
        self,
        cdc_instance_name: str = None,
        cn_node_class_code: str = None,
        cn_node_count: int = None,
        columnar_instance_name: str = None,
        columnar_read_dbinstances: List[str] = None,
        commodity_code: str = None,
        contain_binlog_x: bool = None,
        cpu_type: str = None,
        create_time: str = None,
        dbinstance_name: str = None,
        dbtype: str = None,
        dbversion: str = None,
        description: str = None,
        dn_node_class_code: str = None,
        dn_node_count: int = None,
        engine: str = None,
        engine_version: str = None,
        expire_time: str = None,
        expired: bool = None,
        id: str = None,
        lock_mode: str = None,
        lock_reason: str = None,
        minor_version: str = None,
        network: str = None,
        node_class: str = None,
        node_count: int = None,
        nodes: List[main_models.DescribeDBInstancesResponseBodyDBInstancesNodes] = None,
        pay_type: str = None,
        primary_instance_id: str = None,
        primary_zone: str = None,
        read_dbinstances: List[str] = None,
        region_id: str = None,
        resource_group_id: str = None,
        secondary_zone: str = None,
        series: str = None,
        serverless_summary: main_models.DescribeDBInstancesResponseBodyDBInstancesServerlessSummary = None,
        status: str = None,
        storage_type: str = None,
        storage_used: int = None,
        support_binlog_x: bool = None,
        tag_set: List[main_models.DescribeDBInstancesResponseBodyDBInstancesTagSet] = None,
        tertiary_zone: str = None,
        topology_type: str = None,
        type: str = None,
        vpcid: str = None,
        zone_id: str = None,
        gdn_role: str = None,
        is_in_gdn: bool = None,
    ):
        # The name of the CDC node.
        self.cdc_instance_name = cdc_instance_name
        # The CN node specifications. Valid values:
        # 
        # - **polarx.x4.medium.2e**: 2 cores, 8 GB.
        # - **polarx.x4.large.2e**: 4 cores, 16 GB.
        # - **polarx.x8.large.2e**: 4 cores, 32 GB.
        # - **polarx.x4.xlarge.2e**: 8 cores, 32 GB.
        # - **polarx.x8.xlarge.2e**: 8 cores, 64 GB.
        # - **polarx.x4.2xlarge.2e**: 16 cores, 64 GB.
        # - **polarx.x8.2xlarge.2e**: 16 cores, 128 GB.
        # - **polarx.x4.4xlarge.2e**: 32 cores, 128 GB.
        # - **polarx.x8.4xlarge.2e**: 32 cores, 256 GB.
        # - **polarx.st.8xlarge.2e**: 60 cores, 470 GB.
        # - **polarx.st.12xlarge.2e**: 90 cores, 720 GB.
        self.cn_node_class_code = cn_node_class_code
        # The number of CN nodes.
        self.cn_node_count = cn_node_count
        # The name of the column store engine instance.
        self.columnar_instance_name = columnar_instance_name
        # The information about the column store read-only instance.
        self.columnar_read_dbinstances = columnar_read_dbinstances
        # The commodity code.
        self.commodity_code = commodity_code
        # Indicates whether the multi-flow log service is included. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.contain_binlog_x = contain_binlog_x
        # The CPU architecture.
        self.cpu_type = cpu_type
        # The creation time.
        self.create_time = create_time
        # The name of the database instance.
        self.dbinstance_name = dbinstance_name
        # The database type.
        self.dbtype = dbtype
        # The database version.
        self.dbversion = dbversion
        # The description of the instance.
        self.description = description
        # The DN node specifications. Valid values:
        # 
        # - **mysql.n2.medium.25**: 2 cores, 4 GB.
        # - **mysql.n4.medium.25**: 2 cores, 8 GB.
        # - **mysql.x8.medium.25**: 2 cores, 16 GB.
        # - **mysql.n2.large.25**: 4 cores, 8 GB.
        # - **mysql.n4.large.25**: 4 cores, 16 GB.
        # - **mysql.x8.large.25**: 4 cores, 32 GB.
        # - **mysql.n2.xlarge.25**: 8 cores, 16 GB.
        # - **mysql.n4.xlarge.25**: 8 cores, 32 GB.
        # - **mysql.x8.xlarge.25**: 8 cores, 64 GB.
        # - **mysql.n4.2xlarge.25**: 16 cores, 64 GB.
        # - **mysql.x8.2xlarge.25**: 16 cores, 128 GB.
        # - **mysql.x4.4xlarge.25**: 32 cores, 128 GB.
        # - **mysql.x8.4xlarge.25**: 32 cores, 256 GB.
        # - **mysql.st.8xlarge.25**: 60 cores, 470 GB.
        # - **mysql.st.12xlarge.25**: 90 cores, 720 GB.
        self.dn_node_class_code = dn_node_class_code
        # The number of DN nodes.
        self.dn_node_count = dn_node_count
        # The database engine.
        self.engine = engine
        # The DPI engine version.
        self.engine_version = engine_version
        # The expiration time.
        self.expire_time = expire_time
        # Indicates whether the instance has expired.
        self.expired = expired
        # The instance ID.
        self.id = id
        # Indicates whether the instance is locked.
        self.lock_mode = lock_mode
        # The reason why the instance is locked.
        self.lock_reason = lock_reason
        # The current Milvus version.
        self.minor_version = minor_version
        # The network type.
        self.network = network
        # The node specifications.
        self.node_class = node_class
        # The number of nodes.
        self.node_count = node_count
        # The list of nodes.
        self.nodes = nodes
        # The billing method of the instance. Valid values:
        # 
        # - **Postpaid**: Pay-as-you-go.
        # - **Prepaid**: Subscription.
        self.pay_type = pay_type
        # The primary instance ID.
        self.primary_instance_id = primary_instance_id
        # The primary zone.
        # 
        # This parameter is required.
        self.primary_zone = primary_zone
        # The list of read-only instances.
        self.read_dbinstances = read_dbinstances
        # The region ID.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The secondary zone.
        self.secondary_zone = secondary_zone
        # The instance edition. Valid values:
        # 
        # - **enterprise**: Enterprise Edition
        # - **standard**: Standard Edition
        self.series = series
        # The Serverless configuration and current resource summary. This field is not returned for instances with defined specifications.
        self.serverless_summary = serverless_summary
        # The instance status. For more information, see the following description.
        self.status = status
        # The storage type.
        self.storage_type = storage_type
        # The used storage capacity.
        self.storage_used = storage_used
        # Indicates whether the current instance supports multi-stream. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.support_binlog_x = support_binlog_x
        # The tag set.
        self.tag_set = tag_set
        # The tertiary zone in a Three-zone deployment when the instance is active.
        self.tertiary_zone = tertiary_zone
        # The topology type. Valid values:
        # 
        # - **3azones**: Three-zone deployment.
        # - **1azone**: Single-zone deployment.
        # 
        # This parameter is required.
        self.topology_type = topology_type
        # The instance type. Valid values:
        # 
        # - **ReadWrite**: Primary instance.
        # - **ReadOnly**: Read-only instance.
        self.type = type
        # The ID of the virtual private cloud (VPC).
        self.vpcid = vpcid
        # The zone ID.
        self.zone_id = zone_id
        # The GDN role.
        self.gdn_role = gdn_role
        # Indicates whether the instance belongs to a global database network (GDN).
        self.is_in_gdn = is_in_gdn

    def validate(self):
        if self.nodes:
            for v1 in self.nodes:
                 if v1:
                    v1.validate()
        if self.serverless_summary:
            self.serverless_summary.validate()
        if self.tag_set:
            for v1 in self.tag_set:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cdc_instance_name is not None:
            result['CdcInstanceName'] = self.cdc_instance_name

        if self.cn_node_class_code is not None:
            result['CnNodeClassCode'] = self.cn_node_class_code

        if self.cn_node_count is not None:
            result['CnNodeCount'] = self.cn_node_count

        if self.columnar_instance_name is not None:
            result['ColumnarInstanceName'] = self.columnar_instance_name

        if self.columnar_read_dbinstances is not None:
            result['ColumnarReadDBInstances'] = self.columnar_read_dbinstances

        if self.commodity_code is not None:
            result['CommodityCode'] = self.commodity_code

        if self.contain_binlog_x is not None:
            result['ContainBinlogX'] = self.contain_binlog_x

        if self.cpu_type is not None:
            result['CpuType'] = self.cpu_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.dbtype is not None:
            result['DBType'] = self.dbtype

        if self.dbversion is not None:
            result['DBVersion'] = self.dbversion

        if self.description is not None:
            result['Description'] = self.description

        if self.dn_node_class_code is not None:
            result['DnNodeClassCode'] = self.dn_node_class_code

        if self.dn_node_count is not None:
            result['DnNodeCount'] = self.dn_node_count

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.expired is not None:
            result['Expired'] = self.expired

        if self.id is not None:
            result['Id'] = self.id

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.lock_reason is not None:
            result['LockReason'] = self.lock_reason

        if self.minor_version is not None:
            result['MinorVersion'] = self.minor_version

        if self.network is not None:
            result['Network'] = self.network

        if self.node_class is not None:
            result['NodeClass'] = self.node_class

        if self.node_count is not None:
            result['NodeCount'] = self.node_count

        result['Nodes'] = []
        if self.nodes is not None:
            for k1 in self.nodes:
                result['Nodes'].append(k1.to_map() if k1 else None)

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.primary_instance_id is not None:
            result['PrimaryInstanceId'] = self.primary_instance_id

        if self.primary_zone is not None:
            result['PrimaryZone'] = self.primary_zone

        if self.read_dbinstances is not None:
            result['ReadDBInstances'] = self.read_dbinstances

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.secondary_zone is not None:
            result['SecondaryZone'] = self.secondary_zone

        if self.series is not None:
            result['Series'] = self.series

        if self.serverless_summary is not None:
            result['ServerlessSummary'] = self.serverless_summary.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.storage_used is not None:
            result['StorageUsed'] = self.storage_used

        if self.support_binlog_x is not None:
            result['SupportBinlogX'] = self.support_binlog_x

        result['TagSet'] = []
        if self.tag_set is not None:
            for k1 in self.tag_set:
                result['TagSet'].append(k1.to_map() if k1 else None)

        if self.tertiary_zone is not None:
            result['TertiaryZone'] = self.tertiary_zone

        if self.topology_type is not None:
            result['TopologyType'] = self.topology_type

        if self.type is not None:
            result['Type'] = self.type

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        if self.gdn_role is not None:
            result['gdnRole'] = self.gdn_role

        if self.is_in_gdn is not None:
            result['isInGdn'] = self.is_in_gdn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CdcInstanceName') is not None:
            self.cdc_instance_name = m.get('CdcInstanceName')

        if m.get('CnNodeClassCode') is not None:
            self.cn_node_class_code = m.get('CnNodeClassCode')

        if m.get('CnNodeCount') is not None:
            self.cn_node_count = m.get('CnNodeCount')

        if m.get('ColumnarInstanceName') is not None:
            self.columnar_instance_name = m.get('ColumnarInstanceName')

        if m.get('ColumnarReadDBInstances') is not None:
            self.columnar_read_dbinstances = m.get('ColumnarReadDBInstances')

        if m.get('CommodityCode') is not None:
            self.commodity_code = m.get('CommodityCode')

        if m.get('ContainBinlogX') is not None:
            self.contain_binlog_x = m.get('ContainBinlogX')

        if m.get('CpuType') is not None:
            self.cpu_type = m.get('CpuType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('DBType') is not None:
            self.dbtype = m.get('DBType')

        if m.get('DBVersion') is not None:
            self.dbversion = m.get('DBVersion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DnNodeClassCode') is not None:
            self.dn_node_class_code = m.get('DnNodeClassCode')

        if m.get('DnNodeCount') is not None:
            self.dn_node_count = m.get('DnNodeCount')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('Expired') is not None:
            self.expired = m.get('Expired')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('LockReason') is not None:
            self.lock_reason = m.get('LockReason')

        if m.get('MinorVersion') is not None:
            self.minor_version = m.get('MinorVersion')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('NodeClass') is not None:
            self.node_class = m.get('NodeClass')

        if m.get('NodeCount') is not None:
            self.node_count = m.get('NodeCount')

        self.nodes = []
        if m.get('Nodes') is not None:
            for k1 in m.get('Nodes'):
                temp_model = main_models.DescribeDBInstancesResponseBodyDBInstancesNodes()
                self.nodes.append(temp_model.from_map(k1))

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('PrimaryInstanceId') is not None:
            self.primary_instance_id = m.get('PrimaryInstanceId')

        if m.get('PrimaryZone') is not None:
            self.primary_zone = m.get('PrimaryZone')

        if m.get('ReadDBInstances') is not None:
            self.read_dbinstances = m.get('ReadDBInstances')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SecondaryZone') is not None:
            self.secondary_zone = m.get('SecondaryZone')

        if m.get('Series') is not None:
            self.series = m.get('Series')

        if m.get('ServerlessSummary') is not None:
            temp_model = main_models.DescribeDBInstancesResponseBodyDBInstancesServerlessSummary()
            self.serverless_summary = temp_model.from_map(m.get('ServerlessSummary'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('StorageUsed') is not None:
            self.storage_used = m.get('StorageUsed')

        if m.get('SupportBinlogX') is not None:
            self.support_binlog_x = m.get('SupportBinlogX')

        self.tag_set = []
        if m.get('TagSet') is not None:
            for k1 in m.get('TagSet'):
                temp_model = main_models.DescribeDBInstancesResponseBodyDBInstancesTagSet()
                self.tag_set.append(temp_model.from_map(k1))

        if m.get('TertiaryZone') is not None:
            self.tertiary_zone = m.get('TertiaryZone')

        if m.get('TopologyType') is not None:
            self.topology_type = m.get('TopologyType')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        if m.get('gdnRole') is not None:
            self.gdn_role = m.get('gdnRole')

        if m.get('isInGdn') is not None:
            self.is_in_gdn = m.get('isInGdn')

        return self

class DescribeDBInstancesResponseBodyDBInstancesTagSet(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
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

class DescribeDBInstancesResponseBodyDBInstancesServerlessSummary(DaraModel):
    def __init__(
        self,
        config_version: int = None,
        current_observed_at: str = None,
        current_pcu: float = None,
        dn_baseline_pcu: float = None,
        dn_max_pcu: float = None,
        serverless_mode: str = None,
        serverless_type: str = None,
        status: str = None,
    ):
        # The Serverless configuration version number. It increments after a configuration change.
        self.config_version = config_version
        # The time when the current PCU was observed, in UTC format.
        self.current_observed_at = current_observed_at
        # The most recently observed effective PCU for the DN.
        self.current_pcu = current_pcu
        # The baseline PCU for the DN. Valid values: 0 to 32, in increments of 0.5.
        self.dn_baseline_pcu = dn_baseline_pcu
        # The maximum PCU for the DN. Valid values: 0.5 to 32. The value must be greater than the baseline PCU.
        self.dn_max_pcu = dn_max_pcu
        # The Serverless mode. Currently, only the sensitive mode for the Standard Edition is supported.
        self.serverless_mode = serverless_mode
        # The Serverless commercial type. The value for the sensitive mode is sensitive.
        self.serverless_type = serverless_type
        # The current status of the Serverless operation or configuration.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_version is not None:
            result['ConfigVersion'] = self.config_version

        if self.current_observed_at is not None:
            result['CurrentObservedAt'] = self.current_observed_at

        if self.current_pcu is not None:
            result['CurrentPcu'] = self.current_pcu

        if self.dn_baseline_pcu is not None:
            result['DnBaselinePcu'] = self.dn_baseline_pcu

        if self.dn_max_pcu is not None:
            result['DnMaxPcu'] = self.dn_max_pcu

        if self.serverless_mode is not None:
            result['ServerlessMode'] = self.serverless_mode

        if self.serverless_type is not None:
            result['ServerlessType'] = self.serverless_type

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigVersion') is not None:
            self.config_version = m.get('ConfigVersion')

        if m.get('CurrentObservedAt') is not None:
            self.current_observed_at = m.get('CurrentObservedAt')

        if m.get('CurrentPcu') is not None:
            self.current_pcu = m.get('CurrentPcu')

        if m.get('DnBaselinePcu') is not None:
            self.dn_baseline_pcu = m.get('DnBaselinePcu')

        if m.get('DnMaxPcu') is not None:
            self.dn_max_pcu = m.get('DnMaxPcu')

        if m.get('ServerlessMode') is not None:
            self.serverless_mode = m.get('ServerlessMode')

        if m.get('ServerlessType') is not None:
            self.serverless_type = m.get('ServerlessType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribeDBInstancesResponseBodyDBInstancesNodes(DaraModel):
    def __init__(
        self,
        class_code: str = None,
        id: str = None,
        name: str = None,
        region_id: str = None,
        zone_id: str = None,
    ):
        # The instance specifications.
        self.class_code = class_code
        # The node ID.
        self.id = id
        # The node name.
        self.name = name
        # The region ID.
        self.region_id = region_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_code is not None:
            result['ClassCode'] = self.class_code

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClassCode') is not None:
            self.class_code = m.get('ClassCode')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

