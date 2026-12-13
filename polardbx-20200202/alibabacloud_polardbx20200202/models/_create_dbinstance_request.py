# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_polardbx20200202 import models as main_models
from darabonba.model import DaraModel

class CreateDBInstanceRequest(DaraModel):
    def __init__(
        self,
        auto_renew: bool = None,
        cnnode_count: int = None,
        client_token: str = None,
        cn_class: str = None,
        cpu_type: str = None,
        dbnode_class: str = None,
        dbnode_count: int = None,
        dnnode_count: int = None,
        description: str = None,
        dn_class: str = None,
        dn_storage_space: str = None,
        engine_version: str = None,
        extra_params: Dict[str, str] = None,
        is_columnar_read_dbinstance: bool = None,
        is_read_dbinstance: bool = None,
        network_type: str = None,
        origin_minor_version: str = None,
        pay_type: str = None,
        period: str = None,
        primary_dbinstance_name: str = None,
        primary_zone: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        secondary_zone: str = None,
        series: str = None,
        serverless_configuration: main_models.CreateDBInstanceRequestServerlessConfiguration = None,
        spec_category: str = None,
        specification_complete: bool = None,
        storage_type: str = None,
        tertiary_zone: str = None,
        topology_type: str = None,
        used_time: int = None,
        vpcid: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # Specifies whether to enable auto-renewal. Default value: true. Valid values:
        # - **true**: Enables auto-renewal.
        # - **false**: Disables auto-renewal.
        self.auto_renew = auto_renew
        # The number of compute nodes.
        self.cnnode_count = cnnode_count
        # The client token that is used to ensure the idempotence of the request. You can specify a unique value for each request.
        self.client_token = client_token
        # The compute node class. This parameter is required when you create an Enterprise Edition instance and is not required for a Standard Edition instance.
        # 
        # Enterprise Edition local node specifications:
        # 
        # - **polarx.x4.medium.2e**: 2 vCPUs, 8 GB (general-purpose)
        # - **polarx.x4.large.2e**: 4 vCPUs, 16 GB (general-purpose)
        # - **polarx.x4.xlarge.2e**: 8 vCPUs, 32 GB (general-purpose)
        # - **polarx.x4.2xlarge.2e**: 16 vCPUs, 64 GB (general-purpose)
        # - **polarx.x8.large.2e**: 4 vCPUs, 32 GB (dedicated)
        # - **polarx.x2.large.2x**: 8 vCPUs, 16 GB (dedicated)
        # - **polarx.x4.xlarge.2x**: 8 vCPUs, 32 GB (dedicated)
        # - **polarx.x8.xlarge.2e**: 8 vCPUs, 64 GB (dedicated)
        # - **polarx.x8.2xlarge.2e**: 16 vCPUs, 128 GB (dedicated)
        # - **polarx.x4.4xlarge.2e**: 32 vCPUs, 128 GB (dedicated)
        # - **polarx.x8.4xlarge.2e**: 32 vCPUs, 256 GB (dedicated)
        # - **polarx.st.8xlarge.2e**: 60 vCPUs, 470 GB (dedicated)
        # - **polarx.st.12xlarge.2e**: 90 vCPUs, 720 GB (dedicated)
        # 
        # 
        # Enterprise Edition cloud node specifications:
        # - **polarx.x4.medium.c2e**: 2 vCPUs, 8 GB (general-purpose)
        # - **polarx.x4.large.c2e**: 4 vCPUs, 16 GB (general-purpose)
        # - **polarx.x4.xlarge.c2e**: 8 vCPUs, 32 GB (general-purpose)
        # - **polarx.x4.2xlarge.c2e**: 16 vCPUs, 64 GB (general-purpose)
        # - **polarx.x8.large.c2e**: 4 vCPUs, 32 GB (dedicated)
        # - **polarx.x2.large.c2x**: 8 vCPUs, 16 GB (dedicated)
        # - **polarx.x4.xlarge.c2x**: 8 vCPUs, 32 GB (dedicated)
        # - **polarx.x8.xlarge.c2e**: 8 vCPUs, 64 GB (dedicated)
        # - **polarx.x8.2xlarge.c2e**: 16 vCPUs, 128 GB (dedicated)
        # - **polarx.x4.4xlarge.c2e**: 32 vCPUs, 128 GB (dedicated)
        # - **polarx.x8.4xlarge.c2e**: 32 vCPUs, 256 GB (dedicated)
        # - **polarx.st.8xlarge.c2e**: 60 vCPUs, 470 GB (dedicated)
        # - **polarx.st.12xlarge.c2e**: 90 vCPUs, 720 GB (dedicated)
        self.cn_class = cn_class
        # The CPU architecture type.
        self.cpu_type = cpu_type
        # The node class for the Standard Edition. This parameter is required when you create a Standard Edition instance and is not required for an Enterprise Edition instance.
        # 
        # Standard Edition local disk specifications:
        # - **mysql.n8.small.25**: 1 vCPU, 8 GB (general-purpose)
        # - **mysql.n2.medium.25**: 2 vCPUs, 4 GB (general-purpose)
        # - **mysql.n4.medium.25**: 2 vCPUs, 8 GB (general-purpose)
        # - **mysql.n8.medium.25**: 2 vCPUs, 16 GB (general-purpose)
        # - **mysql.n2.large.25**: 4 vCPUs, 8 GB (general-purpose)
        # - **mysql.n4.large.25**: 4 vCPUs, 16 GB (general-purpose)
        # - **mysql.n8.large.25**: 4 vCPUs, 32 GB (general-purpose)
        # - **mysql.n2.xlarge.25**: 8 vCPUs, 16 GB (general-purpose)
        # - **mysql.n4.xlarge.25**: 8 vCPUs, 32 GB (general-purpose)
        # - **mysql.n8.xlarge.25**: 8 vCPUs, 64 GB (general-purpose)
        # - **mysql.n2.2xlarge.25**: 16 vCPUs, 32 GB (general-purpose)
        # - **mysql.n4.2xlarge.25**: 16 vCPUs, 64 GB (general-purpose)
        # - **mysql.n8.2xlarge.25**: 16 vCPUs, 128 GB (general-purpose)
        # - **mysql.x2.medium.25**: 2 vCPUs, 4 GB (dedicated)
        # - **mysql.x4.medium.25**: 2 vCPUs, 8 GB (dedicated)
        # - **mysql.x8.medium.25**: 2 vCPUs, 16 GB (dedicated)
        # - **mysql.x2.large.25**: 4 vCPUs, 8 GB (dedicated)
        # - **mysql.x4.large.25**: 4 vCPUs, 16 GB (dedicated)
        # - **mysql.x8.large.25**: 4 vCPUs, 32 GB (dedicated)
        # - **mysql.x2.xlarge.25**: 8 vCPUs, 16 GB (dedicated)
        # - **mysql.x4.xlarge.25**: 8 vCPUs, 32 GB (dedicated)
        # - **mysql.x8.xlarge.25**: 8 vCPUs, 64 GB (dedicated)
        # - **mysql.x2.2xlarge.25**: 16 vCPUs, 32 GB (dedicated)
        # - **mysql.x4.2xlarge.25**: 16 vCPUs, 64 GB (dedicated)
        # - **mysql.x8.2xlarge.25**: 16 vCPUs, 128 GB (dedicated)
        # - **mysql.x4.4xlarge.25**: 32 vCPUs, 128 GB (dedicated)
        # - **mysql.x8.4xlarge.25**: 32 vCPUs, 256 GB (dedicated)
        # - **mysql.x4.8xlarge.25**: 64 vCPUs, 256 GB (dedicated)
        # - **mysql.x8.8xlarge.25**: 64 vCPUs, 512 GB (dedicated)
        # - **mysql.st.12xlarge.25**: 90 vCPUs, 720 GB (dedicated)
        # 
        # Standard Edition cloud disk specifications:
        # - **polarx.mysql.n2.medium.c25**: 2 vCPUs, 4 GB (general-purpose)
        # - **polarx.mysql.n4.medium.c25**: 2 vCPUs, 8 GB (general-purpose)
        # - **polarx.mysql.n8.medium.c25**: 2 vCPUs, 16 GB (general-purpose)
        # - **polarx.mysql.n2.large.c25**: 4 vCPUs, 8 GB (general-purpose)
        # - **polarx.mysql.n4.large.c25**: 4 vCPUs, 16 GB (general-purpose)
        # - **polarx.mysql.n8.large.c25**: 4 vCPUs, 32 GB (general-purpose)
        # - **polarx.mysql.n2.xlarge.c25**: 8 vCPUs, 16 GB (general-purpose)
        # - **polarx.mysql.n4.xlarge.c25**: 8 vCPUs, 32 GB (general-purpose)
        # - **polarx.mysql.n8.xlarge.c25**: 8 vCPUs, 64 GB (general-purpose)
        # - **polarx.mysql.x2.medium.c25**: 2 vCPUs, 4 GB (dedicated)
        # - **polarx.mysql.x4.medium.c25**: 2 vCPUs, 8 GB (dedicated)
        # - **polarx.mysql.x8.medium.c25**: 2 vCPUs, 16 GB (dedicated)
        # - **polarx.mysql.x2.large.c25**: 4 vCPUs, 8 GB (dedicated)
        # - **polarx.mysql.x4.large.c25**: 4 vCPUs, 16 GB (dedicated)
        # - **polarx.mysql.x8.large.c25**: 4 vCPUs, 32 GB (dedicated)
        # - **polarx.mysql.x2.xlarge.c25**: 8 vCPUs, 16 GB (dedicated)
        # - **polarx.mysql.x4.xlarge.c25**: 8 vCPUs, 32 GB (dedicated)
        # - **polarx.mysql.x8.xlarge.c25**: 8 vCPUs, 64 GB (dedicated)
        # - **polarx.mysql.x2.2xlarge.c25**: 16 vCPUs, 32 GB (dedicated)
        # - **polarx.mysql.x4.2xlarge.c25**: 16 vCPUs, 64 GB (dedicated)
        # - **polarx.mysql.x8.2xlarge.c25**: 16 vCPUs, 128 GB (dedicated)
        # - **polarx.mysql.x2.4xlarge.c25**: 32 vCPUs, 64 GB (dedicated)
        # - **polarx.mysql.x4.4xlarge.c25**: 32 vCPUs, 128 GB (dedicated)
        # - **polarx.mysql.x8.4xlarge.c25**: 32 vCPUs, 256 GB (dedicated)
        # - **polarx.mysql.x2.8xlarge.c25**: 64 vCPUs, 128 GB (dedicated)
        # - **polarx.mysql.x4.8xlarge.c25**: 64 vCPUs, 256 GB (dedicated)
        # - **polarx.mysql.x8.8xlarge.c25**: 64 vCPUs, 512 GB (dedicated)
        self.dbnode_class = dbnode_class
        # The number of nodes in the instance. Valid values:
        # - Standard Edition: 1.
        # - Enterprise Edition: A value greater than or equal to 2.
        self.dbnode_count = dbnode_count
        # The number of storage nodes.
        self.dnnode_count = dnnode_count
        # The description of the database.
        self.description = description
        # The storage node class. This parameter is required when you create an Enterprise Edition instance and is not required for a Standard Edition instance.
        # 
        # Enterprise Edition local node specifications:
        # 
        # - **mysql.n2.medium.25**: 2 vCPUs, 4 GB (general-purpose)
        # - **mysql.n4.medium.25**: 2 vCPUs, 8 GB (general-purpose)
        # - **mysql.n2.large.25**: 4 vCPUs, 8 GB (general-purpose)
        # - **mysql.n4.large.25**: 4 vCPUs, 16 GB (general-purpose)
        # - **mysql.n4.xlarge.25**: 8 vCPUs, 32 GB (general-purpose)
        # - **mysql.n4.2xlarge.25**: 16 vCPUs, 64 GB (general-purpose)
        # - **mysql.x4.large.25**: 4 vCPUs, 16 GB (dedicated)
        # - **mysql.x8.large.25**: 4 vCPUs, 32 GB (dedicated)
        # - **mysql.x2.xlarge.25**: 8 vCPUs, 16 GB (dedicated)
        # - **mysql.x8.xlarge.25**: 8 vCPUs, 64 GB (dedicated)
        # - **mysql.x8.2xlarge.25**: 16 vCPUs, 128 GB (dedicated)
        # - **mysql.x4.4xlarge.25**: 32 vCPUs, 128 GB (dedicated)
        # - **mysql.x8.4xlarge.25**: 32 vCPUs, 256 GB (dedicated)
        # - **mysql.st.8xlarge.25**: 60 vCPUs, 470 GB (dedicated)
        # - **mysql.st.12xlarge.25**: 90 vCPUs, 720 GB (dedicated)
        # - **mysql.x8.45xlarge.25**: 180 vCPUs, 1440 GB (dedicated)
        # - **mysql.x8.60xlarge.25**: 240 vCPUs, 1920 GB (dedicated)
        # 
        # 
        # Enterprise Edition cloud node specifications:
        # 
        # - **polarx.mysql.n2.medium.c25**: 2 vCPUs, 4 GB (general-purpose)
        # - **polarx.mysql.n4.medium.c25**: 2 vCPUs, 8 GB (general-purpose)
        # - **polarx.mysql.n2.large.c25**: 4 vCPUs, 8 GB (general-purpose)
        # - **polarx.mysql.n4.large.c25**: 4 vCPUs, 16 GB (general-purpose)
        # - **polarx.mysql.n4.xlarge.c25**: 8 vCPUs, 32 GB (general-purpose)
        # - **polarx.mysql.n4.2xlarge.c25**: 16 vCPUs, 64 GB (general-purpose)
        # - **polarx.mysql.x4.large.c25**: 4 vCPUs, 16 GB (dedicated)
        # - **polarx.mysql.x8.large.c25**: 4 vCPUs, 32 GB (dedicated)
        # - **polarx.mysql.x2.xlarge.c25**: 8 vCPUs, 16 GB (dedicated)
        # - **polarx.mysql.x8.xlarge.c25**: 8 vCPUs, 64 GB (dedicated)
        # - **polarx.mysql.x8.2xlarge.c25**: 16 vCPUs, 128 GB (dedicated)
        # - **polarx.mysql.x4.4xlarge.c25**: 32 vCPUs, 128 GB (dedicated)
        # - **polarx.mysql.x8.4xlarge.c25**: 32 vCPUs, 256 GB (dedicated)
        # - **polarx.mysql.st.8xlarge.c25**: 60 vCPUs, 470 GB (dedicated)
        # - **polarx.mysql.st.12xlarge.c25**: 90 vCPUs, 720 GB (dedicated)
        # - **polarx.mysql.x8.45xlarge.c25**: 180 vCPUs, 1440 GB (dedicated)
        # - **polarx.mysql.x8.60xlarge.c25**: 240 vCPUs, 1920 GB (dedicated)
        self.dn_class = dn_class
        # The disk space size of the storage node.
        self.dn_storage_space = dn_storage_space
        # The MySQL DPI engine version. Valid values: 5.7 and 8.0.
        # 
        # This parameter is required.
        self.engine_version = engine_version
        # The extra parameters.
        self.extra_params = extra_params
        # Specifies whether the created instance is a column store read-only instance.
        self.is_columnar_read_dbinstance = is_columnar_read_dbinstance
        # Specifies whether the instance is a read-only instance. Valid values:
        # - **true**: The instance is a read-only instance.
        # - **false**: The instance is not a read-only instance.
        self.is_read_dbinstance = is_read_dbinstance
        # The network type. Only VPC is supported.
        self.network_type = network_type
        # The minor version number. This parameter is generally not required.
        self.origin_minor_version = origin_minor_version
        # The billing method of the instance. Valid values:
        # - **PREPAY**: Subscription.
        # - **POSTPAY**: Pay-as-you-go.
        # 
        # This parameter is required.
        self.pay_type = pay_type
        # The billing cycle. For subscription instances, valid values are Year and Month. For pay-as-you-go instances, the default value is Hour.
        self.period = period
        # The name of the primary instance. This parameter is required if the instance is a read-only instance.
        self.primary_dbinstance_name = primary_dbinstance_name
        # The primary zone.
        self.primary_zone = primary_zone
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The resource group ID. This parameter can be left empty and is currently not supported.
        self.resource_group_id = resource_group_id
        # The secondary zone.
        self.secondary_zone = secondary_zone
        # The edition of the instance. Valid values:
        # - enterprise: Enterprise Edition.
        # - standard: Standard Edition.
        self.series = series
        # The Serverless configuration. This parameter is required when PayType is set to Serverless. Only the Standard Edition with agile DN Serverless is supported. The CN PCU field is not supported. The classCode uses 1 PCU as the resource unit. DnBaselinePcu is configured independently, and the initial resources are calculated by multiplying the unit resources by DnBaselinePcu. The valid range for users is 0.5 to 32 PCUs. The scale-to-zero feature is not available.
        self.serverless_configuration = serverless_configuration
        # The specification category. Valid values: general, exclusive, col_general, and col_exclusive. This parameter is required when SpecificationComplete is set to true.
        self.spec_category = spec_category
        # Specifies whether to enable the complete specification selection mode. If this parameter is set to true, the backend uses the SpecCategory and all specification parameters provided by the caller, and no longer performs server-side specification inference.
        self.specification_complete = specification_complete
        # The storage type. Valid values:
        # - custom_local_ssd: Local disk.
        # - cloud_auto: Cloud disk.
        self.storage_type = storage_type
        # The tertiary active zone in a Three-zone deployment.
        self.tertiary_zone = tertiary_zone
        # The topology type. Valid values:
        # - **3azones**: Three-zone deployment (three active zones).
        # - **1azone**: Single-zone deployment (one active zone).
        # 
        # This parameter is required.
        self.topology_type = topology_type
        # The subscription duration when the billing method is subscription. You can specify a duration in months or years.
        # 
        # > If Period is set to Year, valid values are 1, 2, and 3.
        self.used_time = used_time
        # The VPC ID.
        self.vpcid = vpcid
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The zone ID of the instance.
        self.zone_id = zone_id

    def validate(self):
        if self.serverless_configuration:
            self.serverless_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.cnnode_count is not None:
            result['CNNodeCount'] = self.cnnode_count

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cn_class is not None:
            result['CnClass'] = self.cn_class

        if self.cpu_type is not None:
            result['CpuType'] = self.cpu_type

        if self.dbnode_class is not None:
            result['DBNodeClass'] = self.dbnode_class

        if self.dbnode_count is not None:
            result['DBNodeCount'] = self.dbnode_count

        if self.dnnode_count is not None:
            result['DNNodeCount'] = self.dnnode_count

        if self.description is not None:
            result['Description'] = self.description

        if self.dn_class is not None:
            result['DnClass'] = self.dn_class

        if self.dn_storage_space is not None:
            result['DnStorageSpace'] = self.dn_storage_space

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.extra_params is not None:
            result['ExtraParams'] = self.extra_params

        if self.is_columnar_read_dbinstance is not None:
            result['IsColumnarReadDBInstance'] = self.is_columnar_read_dbinstance

        if self.is_read_dbinstance is not None:
            result['IsReadDBInstance'] = self.is_read_dbinstance

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.origin_minor_version is not None:
            result['OriginMinorVersion'] = self.origin_minor_version

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.period is not None:
            result['Period'] = self.period

        if self.primary_dbinstance_name is not None:
            result['PrimaryDBInstanceName'] = self.primary_dbinstance_name

        if self.primary_zone is not None:
            result['PrimaryZone'] = self.primary_zone

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.secondary_zone is not None:
            result['SecondaryZone'] = self.secondary_zone

        if self.series is not None:
            result['Series'] = self.series

        if self.serverless_configuration is not None:
            result['ServerlessConfiguration'] = self.serverless_configuration.to_map()

        if self.spec_category is not None:
            result['SpecCategory'] = self.spec_category

        if self.specification_complete is not None:
            result['SpecificationComplete'] = self.specification_complete

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.tertiary_zone is not None:
            result['TertiaryZone'] = self.tertiary_zone

        if self.topology_type is not None:
            result['TopologyType'] = self.topology_type

        if self.used_time is not None:
            result['UsedTime'] = self.used_time

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('CNNodeCount') is not None:
            self.cnnode_count = m.get('CNNodeCount')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CnClass') is not None:
            self.cn_class = m.get('CnClass')

        if m.get('CpuType') is not None:
            self.cpu_type = m.get('CpuType')

        if m.get('DBNodeClass') is not None:
            self.dbnode_class = m.get('DBNodeClass')

        if m.get('DBNodeCount') is not None:
            self.dbnode_count = m.get('DBNodeCount')

        if m.get('DNNodeCount') is not None:
            self.dnnode_count = m.get('DNNodeCount')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DnClass') is not None:
            self.dn_class = m.get('DnClass')

        if m.get('DnStorageSpace') is not None:
            self.dn_storage_space = m.get('DnStorageSpace')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('ExtraParams') is not None:
            self.extra_params = m.get('ExtraParams')

        if m.get('IsColumnarReadDBInstance') is not None:
            self.is_columnar_read_dbinstance = m.get('IsColumnarReadDBInstance')

        if m.get('IsReadDBInstance') is not None:
            self.is_read_dbinstance = m.get('IsReadDBInstance')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('OriginMinorVersion') is not None:
            self.origin_minor_version = m.get('OriginMinorVersion')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('PrimaryDBInstanceName') is not None:
            self.primary_dbinstance_name = m.get('PrimaryDBInstanceName')

        if m.get('PrimaryZone') is not None:
            self.primary_zone = m.get('PrimaryZone')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SecondaryZone') is not None:
            self.secondary_zone = m.get('SecondaryZone')

        if m.get('Series') is not None:
            self.series = m.get('Series')

        if m.get('ServerlessConfiguration') is not None:
            temp_model = main_models.CreateDBInstanceRequestServerlessConfiguration()
            self.serverless_configuration = temp_model.from_map(m.get('ServerlessConfiguration'))

        if m.get('SpecCategory') is not None:
            self.spec_category = m.get('SpecCategory')

        if m.get('SpecificationComplete') is not None:
            self.specification_complete = m.get('SpecificationComplete')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('TertiaryZone') is not None:
            self.tertiary_zone = m.get('TertiaryZone')

        if m.get('TopologyType') is not None:
            self.topology_type = m.get('TopologyType')

        if m.get('UsedTime') is not None:
            self.used_time = m.get('UsedTime')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateDBInstanceRequestServerlessConfiguration(DaraModel):
    def __init__(
        self,
        dn_baseline_pcu: float = None,
        dn_max_pcu: float = None,
        rule_template_version: str = None,
        rules: List[main_models.CreateDBInstanceRequestServerlessConfigurationRules] = None,
        serverless_mode: str = None,
    ):
        # The baseline PCU for the data node (DN). Valid values: 0.5 to 32, in increments of 0.5. The value is strictly verified by the backend. The agile mode only supports DN elastic scaling, and scale-to-zero is not available.
        self.dn_baseline_pcu = dn_baseline_pcu
        # The maximum PCU for the DN. Valid values: 0.5 to 32, in increments of 0.5. The value must be greater than DnBaselinePcu and is strictly verified by the backend.
        self.dn_max_pcu = dn_max_pcu
        # The version of the elastic scaling rule template. This parameter must be provided together with a non-empty Rules list.
        self.rule_template_version = rule_template_version
        # The list of elastic scaling rules. You must specify at least one valid rule.
        self.rules = rules
        # The Serverless mode. Currently, only SENSITIVE for the Standard Edition agile mode is supported.
        self.serverless_mode = serverless_mode

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dn_baseline_pcu is not None:
            result['DnBaselinePcu'] = self.dn_baseline_pcu

        if self.dn_max_pcu is not None:
            result['DnMaxPcu'] = self.dn_max_pcu

        if self.rule_template_version is not None:
            result['RuleTemplateVersion'] = self.rule_template_version

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        if self.serverless_mode is not None:
            result['ServerlessMode'] = self.serverless_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DnBaselinePcu') is not None:
            self.dn_baseline_pcu = m.get('DnBaselinePcu')

        if m.get('DnMaxPcu') is not None:
            self.dn_max_pcu = m.get('DnMaxPcu')

        if m.get('RuleTemplateVersion') is not None:
            self.rule_template_version = m.get('RuleTemplateVersion')

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.CreateDBInstanceRequestServerlessConfigurationRules()
                self.rules.append(temp_model.from_map(k1))

        if m.get('ServerlessMode') is not None:
            self.serverless_mode = m.get('ServerlessMode')

        return self

class CreateDBInstanceRequestServerlessConfigurationRules(DaraModel):
    def __init__(
        self,
        category: str = None,
        metric_expressions: List[main_models.CreateDBInstanceRequestServerlessConfigurationRulesMetricExpressions] = None,
        rule_num: int = None,
        silence_period: int = None,
        window: int = None,
    ):
        # The category of the elastic scaling rule. Valid values:
        # - enlarge: scale-out.
        # - shrink: scale-in.
        self.category = category
        # The list of metric expressions that trigger the rule.
        self.metric_expressions = metric_expressions
        # The rule number, which must be a positive integer.
        self.rule_num = rule_num
        # The silence period after the rule is triggered, in seconds.
        self.silence_period = silence_period
        # The size of the calculation window for the rule.
        self.window = window

    def validate(self):
        if self.metric_expressions:
            for v1 in self.metric_expressions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        result['MetricExpressions'] = []
        if self.metric_expressions is not None:
            for k1 in self.metric_expressions:
                result['MetricExpressions'].append(k1.to_map() if k1 else None)

        if self.rule_num is not None:
            result['RuleNum'] = self.rule_num

        if self.silence_period is not None:
            result['SilencePeriod'] = self.silence_period

        if self.window is not None:
            result['Window'] = self.window

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        self.metric_expressions = []
        if m.get('MetricExpressions') is not None:
            for k1 in m.get('MetricExpressions'):
                temp_model = main_models.CreateDBInstanceRequestServerlessConfigurationRulesMetricExpressions()
                self.metric_expressions.append(temp_model.from_map(k1))

        if m.get('RuleNum') is not None:
            self.rule_num = m.get('RuleNum')

        if m.get('SilencePeriod') is not None:
            self.silence_period = m.get('SilencePeriod')

        if m.get('Window') is not None:
            self.window = m.get('Window')

        return self

class CreateDBInstanceRequestServerlessConfigurationRulesMetricExpressions(DaraModel):
    def __init__(
        self,
        metric: str = None,
        operator: str = None,
        threshold: float = None,
    ):
        # The name of the metric, such as cpu_usage.
        self.metric = metric
        # The comparison operator for the metric.
        self.operator = operator
        # The threshold that triggers the metric. The CPU utilization is expressed as a percentage.
        self.threshold = threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.metric is not None:
            result['Metric'] = self.metric

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.threshold is not None:
            result['Threshold'] = self.threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Metric') is not None:
            self.metric = m.get('Metric')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Threshold') is not None:
            self.threshold = m.get('Threshold')

        return self

