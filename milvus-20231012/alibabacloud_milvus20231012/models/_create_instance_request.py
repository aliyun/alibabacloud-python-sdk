# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_milvus20231012 import models as main_models
from darabonba.model import DaraModel

class CreateInstanceRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        region_id: str = None,
        ai_function: bool = None,
        auto_backup: bool = None,
        auto_pay: bool = None,
        auto_renew: bool = None,
        backup_restore_info: main_models.CreateInstanceRequestBackupRestoreInfo = None,
        components: List[main_models.CreateInstanceRequestComponents] = None,
        configuration: str = None,
        db_admin_password: str = None,
        db_version: str = None,
        encrypted: bool = None,
        ha: bool = None,
        instance_name: str = None,
        is_multi_az_storage: bool = None,
        kms_key_id: str = None,
        load_replicas: int = None,
        multi_zone_mode: str = None,
        node_type: str = None,
        payment_duration: int = None,
        payment_duration_unit: str = None,
        payment_type: str = None,
        promotion_no: str = None,
        resource_group_id: str = None,
        tags: List[main_models.CreateInstanceRequestTags] = None,
        v_switch_ids: List[main_models.CreateInstanceRequestVSwitchIds] = None,
        vpc_id: str = None,
        zone_id: str = None,
        client_token: str = None,
    ):
        # Specifies whether to only validate the creation request. If you set this parameter to true, only the creation parameters and purchasing conditions are validated. If the validation succeeds, the system returns HTTP 200 and success is set to true. No instance or order is created, and the ClientToken is not consumed. If you set this parameter to false or do not specify this parameter, the instance is created normally.
        self.dry_run = dry_run
        # The region ID.
        self.region_id = region_id
        # Specifies whether to enable the AI function.
        self.ai_function = ai_function
        # Specifies whether to enable automatic backup.
        self.auto_backup = auto_backup
        # Specifies whether to enable automatic payment. Default value: true. Valid values:
        # - true: Automatic payment.
        # - false: Only generates an order without payment.
        self.auto_pay = auto_pay
        # Specifies whether to enable auto-renewal. This parameter takes effect only when the billing method of the instance is set to Subscription.
        self.auto_renew = auto_renew
        # The backup and restoration information.
        self.backup_restore_info = backup_restore_info
        # The component information.
        self.components = components
        # The configuration item.
        self.configuration = configuration
        # The database password.
        self.db_admin_password = db_admin_password
        # The Milvus version.
        # 
        # This parameter is required.
        self.db_version = db_version
        # Specifies whether to enable OSS encryption.
        self.encrypted = encrypted
        # Specifies whether to enable high availability.
        self.ha = ha
        # The instance name.
        self.instance_name = instance_name
        # Specifies whether to enable multi-zone storage.
        self.is_multi_az_storage = is_multi_az_storage
        # The ID of the KMS key used for encryption.
        self.kms_key_id = kms_key_id
        # The number of loaded replicas.
        self.load_replicas = load_replicas
        # The zone configuration.
        self.multi_zone_mode = multi_zone_mode
        # The QueryNode type.
        self.node_type = node_type
        # The subscription duration.
        self.payment_duration = payment_duration
        # The billing unit.
        self.payment_duration_unit = payment_duration_unit
        # The billing method.
        # 
        # This parameter is required.
        self.payment_type = payment_type
        # The coupon code.
        self.promotion_no = promotion_no
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The instance tags.
        self.tags = tags
        # The vSwitches.
        self.v_switch_ids = v_switch_ids
        # The VPC ID.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id
        # The primary zone.
        # 
        # This parameter is required.
        self.zone_id = zone_id
        # The client token that is used to ensure the idempotence of the request. The client generates the token and ensures that it is unique across different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token

    def validate(self):
        if self.backup_restore_info:
            self.backup_restore_info.validate()
        if self.components:
            for v1 in self.components:
                 if v1:
                    v1.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.v_switch_ids:
            for v1 in self.v_switch_ids:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.ai_function is not None:
            result['aiFunction'] = self.ai_function

        if self.auto_backup is not None:
            result['autoBackup'] = self.auto_backup

        if self.auto_pay is not None:
            result['autoPay'] = self.auto_pay

        if self.auto_renew is not None:
            result['autoRenew'] = self.auto_renew

        if self.backup_restore_info is not None:
            result['backupRestoreInfo'] = self.backup_restore_info.to_map()

        result['components'] = []
        if self.components is not None:
            for k1 in self.components:
                result['components'].append(k1.to_map() if k1 else None)

        if self.configuration is not None:
            result['configuration'] = self.configuration

        if self.db_admin_password is not None:
            result['dbAdminPassword'] = self.db_admin_password

        if self.db_version is not None:
            result['dbVersion'] = self.db_version

        if self.encrypted is not None:
            result['encrypted'] = self.encrypted

        if self.ha is not None:
            result['ha'] = self.ha

        if self.instance_name is not None:
            result['instanceName'] = self.instance_name

        if self.is_multi_az_storage is not None:
            result['isMultiAzStorage'] = self.is_multi_az_storage

        if self.kms_key_id is not None:
            result['kmsKeyId'] = self.kms_key_id

        if self.load_replicas is not None:
            result['loadReplicas'] = self.load_replicas

        if self.multi_zone_mode is not None:
            result['multiZoneMode'] = self.multi_zone_mode

        if self.node_type is not None:
            result['nodeType'] = self.node_type

        if self.payment_duration is not None:
            result['paymentDuration'] = self.payment_duration

        if self.payment_duration_unit is not None:
            result['paymentDurationUnit'] = self.payment_duration_unit

        if self.payment_type is not None:
            result['paymentType'] = self.payment_type

        if self.promotion_no is not None:
            result['promotionNo'] = self.promotion_no

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        result['vSwitchIds'] = []
        if self.v_switch_ids is not None:
            for k1 in self.v_switch_ids:
                result['vSwitchIds'].append(k1.to_map() if k1 else None)

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['zoneId'] = self.zone_id

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('aiFunction') is not None:
            self.ai_function = m.get('aiFunction')

        if m.get('autoBackup') is not None:
            self.auto_backup = m.get('autoBackup')

        if m.get('autoPay') is not None:
            self.auto_pay = m.get('autoPay')

        if m.get('autoRenew') is not None:
            self.auto_renew = m.get('autoRenew')

        if m.get('backupRestoreInfo') is not None:
            temp_model = main_models.CreateInstanceRequestBackupRestoreInfo()
            self.backup_restore_info = temp_model.from_map(m.get('backupRestoreInfo'))

        self.components = []
        if m.get('components') is not None:
            for k1 in m.get('components'):
                temp_model = main_models.CreateInstanceRequestComponents()
                self.components.append(temp_model.from_map(k1))

        if m.get('configuration') is not None:
            self.configuration = m.get('configuration')

        if m.get('dbAdminPassword') is not None:
            self.db_admin_password = m.get('dbAdminPassword')

        if m.get('dbVersion') is not None:
            self.db_version = m.get('dbVersion')

        if m.get('encrypted') is not None:
            self.encrypted = m.get('encrypted')

        if m.get('ha') is not None:
            self.ha = m.get('ha')

        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')

        if m.get('isMultiAzStorage') is not None:
            self.is_multi_az_storage = m.get('isMultiAzStorage')

        if m.get('kmsKeyId') is not None:
            self.kms_key_id = m.get('kmsKeyId')

        if m.get('loadReplicas') is not None:
            self.load_replicas = m.get('loadReplicas')

        if m.get('multiZoneMode') is not None:
            self.multi_zone_mode = m.get('multiZoneMode')

        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')

        if m.get('paymentDuration') is not None:
            self.payment_duration = m.get('paymentDuration')

        if m.get('paymentDurationUnit') is not None:
            self.payment_duration_unit = m.get('paymentDurationUnit')

        if m.get('paymentType') is not None:
            self.payment_type = m.get('paymentType')

        if m.get('promotionNo') is not None:
            self.promotion_no = m.get('promotionNo')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.CreateInstanceRequestTags()
                self.tags.append(temp_model.from_map(k1))

        self.v_switch_ids = []
        if m.get('vSwitchIds') is not None:
            for k1 in m.get('vSwitchIds'):
                temp_model = main_models.CreateInstanceRequestVSwitchIds()
                self.v_switch_ids.append(temp_model.from_map(k1))

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('zoneId') is not None:
            self.zone_id = m.get('zoneId')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateInstanceRequestVSwitchIds(DaraModel):
    def __init__(
        self,
        vsw_id: str = None,
        zone_id: str = None,
    ):
        # The ID of the vSwitch in the zone.
        self.vsw_id = vsw_id
        # The zone.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vsw_id is not None:
            result['vswId'] = self.vsw_id

        if self.zone_id is not None:
            result['zoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('vswId') is not None:
            self.vsw_id = m.get('vswId')

        if m.get('zoneId') is not None:
            self.zone_id = m.get('zoneId')

        return self

class CreateInstanceRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the resource tag.
        self.key = key
        # The value of the resource tag.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class CreateInstanceRequestComponents(DaraModel):
    def __init__(
        self,
        cu_num: int = None,
        cu_type: str = None,
        data_disk: main_models.CreateInstanceRequestComponentsDataDisk = None,
        disk_size_type: str = None,
        replica: int = None,
        type: str = None,
    ):
        # The number of CUs.
        # 
        # This parameter is required.
        self.cu_num = cu_num
        # The CU type.
        self.cu_type = cu_type
        # The QueryNode data disk configuration. This parameter is supported only when type is set to query.
        self.data_disk = data_disk
        # The QueryNode configuration. Set to Large for storage-optimized configurations and Normal for other configurations.
        self.disk_size_type = disk_size_type
        # The number of replicas.
        # 
        # This parameter is required.
        self.replica = replica
        # The component type.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.data_disk:
            self.data_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu_num is not None:
            result['cuNum'] = self.cu_num

        if self.cu_type is not None:
            result['cuType'] = self.cu_type

        if self.data_disk is not None:
            result['dataDisk'] = self.data_disk.to_map()

        if self.disk_size_type is not None:
            result['diskSizeType'] = self.disk_size_type

        if self.replica is not None:
            result['replica'] = self.replica

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cuNum') is not None:
            self.cu_num = m.get('cuNum')

        if m.get('cuType') is not None:
            self.cu_type = m.get('cuType')

        if m.get('dataDisk') is not None:
            temp_model = main_models.CreateInstanceRequestComponentsDataDisk()
            self.data_disk = temp_model.from_map(m.get('dataDisk'))

        if m.get('diskSizeType') is not None:
            self.disk_size_type = m.get('diskSizeType')

        if m.get('replica') is not None:
            self.replica = m.get('replica')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateInstanceRequestComponentsDataDisk(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        performance_level: str = None,
        size: int = None,
        storage_class: str = None,
    ):
        # Specifies whether to enable the QueryNode data disk.
        self.enabled = enabled
        # The performance level (PL) of the ESSD. Valid values: PL0, PL1, PL2, and PL3. If StorageClass is not specified, this field is parsed.
        self.performance_level = performance_level
        # The size of the data disk. Unit: GiB.
        self.size = size
        # The storage class of the data disk. Valid values: alicloud-disk-essd-pl0, alicloud-disk-essd-pl1, alicloud-disk-essd-pl2, and alicloud-disk-essd-pl3.
        self.storage_class = storage_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.performance_level is not None:
            result['performanceLevel'] = self.performance_level

        if self.size is not None:
            result['size'] = self.size

        if self.storage_class is not None:
            result['storageClass'] = self.storage_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('performanceLevel') is not None:
            self.performance_level = m.get('performanceLevel')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')

        return self

class CreateInstanceRequestBackupRestoreInfo(DaraModel):
    def __init__(
        self,
        backup_id: str = None,
        backup_name: str = None,
        source_cluster_id: str = None,
    ):
        # The backup ID.
        self.backup_id = backup_id
        # The backup name.
        self.backup_name = backup_name
        # The source cluster ID.
        self.source_cluster_id = source_cluster_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_id is not None:
            result['backupId'] = self.backup_id

        if self.backup_name is not None:
            result['backupName'] = self.backup_name

        if self.source_cluster_id is not None:
            result['sourceClusterId'] = self.source_cluster_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')

        if m.get('backupName') is not None:
            self.backup_name = m.get('backupName')

        if m.get('sourceClusterId') is not None:
            self.source_cluster_id = m.get('sourceClusterId')

        return self

