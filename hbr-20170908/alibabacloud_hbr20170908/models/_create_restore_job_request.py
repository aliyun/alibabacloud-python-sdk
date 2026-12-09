# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_hbr20170908 import models as main_models
from darabonba.model import DaraModel

class CreateRestoreJobRequest(DaraModel):
    def __init__(
        self,
        cross_account_role_name: str = None,
        cross_account_type: str = None,
        cross_account_user_id: int = None,
        edition: str = None,
        exclude: str = None,
        failback_detail: Dict[str, Any] = None,
        include: str = None,
        initiated_by_ack: bool = None,
        options: str = None,
        ots_detail: main_models.OtsTableRestoreDetail = None,
        restore_type: str = None,
        snapshot_hash: str = None,
        snapshot_id: str = None,
        source_type: str = None,
        target_bucket: str = None,
        target_container: str = None,
        target_container_cluster_id: str = None,
        target_create_time: int = None,
        target_file_system_id: str = None,
        target_instance_id: str = None,
        target_instance_name: str = None,
        target_path: str = None,
        target_prefix: str = None,
        target_table_name: str = None,
        target_time: int = None,
        udm_detail: Dict[str, Any] = None,
        udm_region_id: str = None,
        vault_id: str = None,
    ):
        # The name of the RAM role created in the original account for the cross-account backup managed by the current account.
        self.cross_account_role_name = cross_account_role_name
        # The cross-account backup type. Valid values: 
        # - SELF_ACCOUNT: current account backup
        # - CROSS_ACCOUNT: cross-account backup
        self.cross_account_type = cross_account_type
        # The ID of the original account for the cross-account backup managed by the current account.
        self.cross_account_user_id = cross_account_user_id
        # The edition of Cloud Backup. Valid values:
        # - **STANDARD**: Standard Edition. This is the default value.
        # - **BASIC**: Basic Edition. Only ECS File Backup Essential Edition is supported.
        self.edition = edition
        # The paths to exclude from the restoration. All files in the specified paths are not restored. The value can be up to 255 characters in length.
        self.exclude = exclude
        # The details of the restoration to the on-premises environment.
        self.failback_detail = failback_detail
        # The paths to restore. All files in the specified paths are restored. The value can be up to 255 characters in length.
        self.include = include
        # Specifies whether the service invocation is invoked by Container Service. Default value: false.
        self.initiated_by_ack = initiated_by_ack
        # The parameters of the restore job.
        self.options = options
        # The details of the Tablestore instance.
        self.ots_detail = ots_detail
        # The data source type of the restore destination. Valid values:
        #   - **ECS_FILE**: Restores data to ECS files.
        #   - **OSS**: Restores data to Alibaba Cloud OSS.
        #   - **NAS**: Restores data to Alibaba Cloud NAS.
        #   - **COMMON_FILE_SYSTEM**: Restores data to CPFS.
        #   - **OTS_TABLE**: Restores data to Alibaba Cloud Tablestore.
        #   - **UDM_ECS_ROLLBACK**: Restores data to an entire Alibaba Cloud ECS instance.
        #   - **CPFS**: Restores data to CPFS (agentless).
        # 
        # This parameter is required.
        self.restore_type = restore_type
        # The hash value of the backup snapshot.
        self.snapshot_hash = snapshot_hash
        # The ID of the backup snapshot.
        self.snapshot_id = snapshot_id
        # The data source type. Valid values:
        #   - **ECS_FILE**: Restores ECS files.
        #   - **OSS**: Restores data from Alibaba Cloud OSS.
        #   - **NAS**: Restores data from Alibaba Cloud NAS.
        #   - **COMMON_FILE_SYSTEM**: Restores data from CPFS with agent-based backup.
        #   - **OTS_TABLE**: Restores data from Alibaba Cloud Tablestore.
        #   - **UDM_ECS**: Restores data from an entire Alibaba Cloud ECS instance.
        #   - **CPFS**: Restores data from CPFS with agentless backup.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The name of the OSS bucket at the restore destination. This parameter is valid only when **RestoreType** is set to **OSS**.
        self.target_bucket = target_bucket
        # The details of the destination container for the restoration.
        self.target_container = target_container
        # The ID of the destination container cluster for the restoration.
        self.target_container_cluster_id = target_container_cluster_id
        # The creation time of the file system at the restore destination. This parameter is valid only when **RestoreType** is set to **NAS**. The value is a UNIX timestamp in seconds.
        self.target_create_time = target_create_time
        # The ID of the file system at the restore destination. This parameter is valid only when **RestoreType** is set to **NAS** or **CPFS**.
        self.target_file_system_id = target_file_system_id
        # The instance ID of the ECS instance at the recover destination. This parameter is valid only when **RestoreType** is set to **ECS_FILE**.
        self.target_instance_id = target_instance_id
        # The name of the destination Tablestore instance for the restoration.
        self.target_instance_name = target_instance_name
        # The file path at the restore destination. This parameter is valid only when **RestoreType** is set to **ECS_FILE**.
        self.target_path = target_path
        # The object prefix at the restore destination. This parameter is valid only when **RestoreType** is set to **OSS**.
        self.target_prefix = target_prefix
        # The name of the destination Tablestore table for the restoration.
        self.target_table_name = target_table_name
        # The point in time to which Tablestore data is restored. The value is a UNIX timestamp in seconds.
        self.target_time = target_time
        # The details of the full-copy backup. This parameter is valid only when SourceType is set to UDM_ECS. The value is a JSON string. The details to be passed vary based on the value of RestoreType:
        # - **UDM_ECS_DISK**: ECS cloud disk cloning.
        #   - **targetInstanceId**: string. Required. Instance ID of the destination ECS instance to which the cloned cloud disk is to be mounted.
        #   - **diskCategory**: string. Required. The type of the destination cloud disk.
        #   - **diskPerformanceLevel**: string. The performance level of the cloud disk. This parameter is valid when diskCategory is set to essd. Valid values: PL0, PL1, PL2, and PL3. Default value: PL1.
        # - **UDM_ECS_DISK_ROLLBACK**: ECS cloud disk restoration.
        #   - **sourceInstanceId**: string. Required. Instance ID of the source ECS instance.
        #   - **foreceRestore**: bool. Default value: false. Specifies whether to force the restoration. If foreceRestore is set to true and the backed-up cloud disk has been unmounted from the original ECS instance or mounted to a new ECS instance, the restore job still restores the cloud disk. Proceed with caution.
        #   - **bootAfterRestore**: bool. Default value: false. Specifies whether to start the ECS instance after the restoration.
        # - **UDM_ECS**: Entire ECS instance cloning.
        #   - **bootAfterRestore**: bool. Default value: false. Specifies whether to start the ECS instance after the restoration.
        #   - **diskCategory**: string. Required. The type of the destination cloud disk.
        #   - **diskPerformanceLevel**: string. The performance level of the cloud disk. This parameter is valid when diskCategory is set to essd. Valid values: PL0, PL1, PL2, and PL3. Default value: PL1.
        #   - **instanceType**: string. Required. The instance type of the destination ECS instance.
        #   - **restoredNetwork**: string. Required. The vSwitch ID of the destination ECS instance.
        #   - **securityGroup**: string. Required. The security group ID of the destination ECS instance.
        #   - **restoredName**: string. Required. The name of the destination ECS instance.
        #   - **restoredHostName**: string. Required. The hostname of the destination ECS instance.
        #   - **allocatePublicIp**: bool. Default value: false. Specifies whether to assign a public IP address to the destination ECS instance.
        #   - **privateIpAddress**: string. The internal IP address of the destination ECS instance. If this parameter is not specified, an IP address is randomly assigned by using DHCP.
        # - **UDM_ECS_ROLLBACK**: Entire ECS instance restoration.
        #   - **sourceInstanceId**: string. Required. Instance ID of the source ECS instance.
        #   - **forceRestore**: bool. Default value: false. Specifies whether to force the restoration. If forceRestore is set to true and the backed-up cloud disk has been unmounted from the original ECS instance or mounted to a new ECS instance, the restore job still restores the cloud disk. Proceed with caution.
        #   - **bootAfterRestore**: bool. Default value: false. Specifies whether to start the ECS instance after the restoration.
        self.udm_detail = udm_detail
        # The destination region for the restoration. This parameter is valid only when **SourceType** is set to **UDM_ECS**.
        self.udm_region_id = udm_region_id
        # The ID of the backup vault to which the backup snapshot belongs.
        self.vault_id = vault_id

    def validate(self):
        if self.ots_detail:
            self.ots_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cross_account_role_name is not None:
            result['CrossAccountRoleName'] = self.cross_account_role_name

        if self.cross_account_type is not None:
            result['CrossAccountType'] = self.cross_account_type

        if self.cross_account_user_id is not None:
            result['CrossAccountUserId'] = self.cross_account_user_id

        if self.edition is not None:
            result['Edition'] = self.edition

        if self.exclude is not None:
            result['Exclude'] = self.exclude

        if self.failback_detail is not None:
            result['FailbackDetail'] = self.failback_detail

        if self.include is not None:
            result['Include'] = self.include

        if self.initiated_by_ack is not None:
            result['InitiatedByAck'] = self.initiated_by_ack

        if self.options is not None:
            result['Options'] = self.options

        if self.ots_detail is not None:
            result['OtsDetail'] = self.ots_detail.to_map()

        if self.restore_type is not None:
            result['RestoreType'] = self.restore_type

        if self.snapshot_hash is not None:
            result['SnapshotHash'] = self.snapshot_hash

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.target_bucket is not None:
            result['TargetBucket'] = self.target_bucket

        if self.target_container is not None:
            result['TargetContainer'] = self.target_container

        if self.target_container_cluster_id is not None:
            result['TargetContainerClusterId'] = self.target_container_cluster_id

        if self.target_create_time is not None:
            result['TargetCreateTime'] = self.target_create_time

        if self.target_file_system_id is not None:
            result['TargetFileSystemId'] = self.target_file_system_id

        if self.target_instance_id is not None:
            result['TargetInstanceId'] = self.target_instance_id

        if self.target_instance_name is not None:
            result['TargetInstanceName'] = self.target_instance_name

        if self.target_path is not None:
            result['TargetPath'] = self.target_path

        if self.target_prefix is not None:
            result['TargetPrefix'] = self.target_prefix

        if self.target_table_name is not None:
            result['TargetTableName'] = self.target_table_name

        if self.target_time is not None:
            result['TargetTime'] = self.target_time

        if self.udm_detail is not None:
            result['UdmDetail'] = self.udm_detail

        if self.udm_region_id is not None:
            result['UdmRegionId'] = self.udm_region_id

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CrossAccountRoleName') is not None:
            self.cross_account_role_name = m.get('CrossAccountRoleName')

        if m.get('CrossAccountType') is not None:
            self.cross_account_type = m.get('CrossAccountType')

        if m.get('CrossAccountUserId') is not None:
            self.cross_account_user_id = m.get('CrossAccountUserId')

        if m.get('Edition') is not None:
            self.edition = m.get('Edition')

        if m.get('Exclude') is not None:
            self.exclude = m.get('Exclude')

        if m.get('FailbackDetail') is not None:
            self.failback_detail = m.get('FailbackDetail')

        if m.get('Include') is not None:
            self.include = m.get('Include')

        if m.get('InitiatedByAck') is not None:
            self.initiated_by_ack = m.get('InitiatedByAck')

        if m.get('Options') is not None:
            self.options = m.get('Options')

        if m.get('OtsDetail') is not None:
            temp_model = main_models.OtsTableRestoreDetail()
            self.ots_detail = temp_model.from_map(m.get('OtsDetail'))

        if m.get('RestoreType') is not None:
            self.restore_type = m.get('RestoreType')

        if m.get('SnapshotHash') is not None:
            self.snapshot_hash = m.get('SnapshotHash')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('TargetBucket') is not None:
            self.target_bucket = m.get('TargetBucket')

        if m.get('TargetContainer') is not None:
            self.target_container = m.get('TargetContainer')

        if m.get('TargetContainerClusterId') is not None:
            self.target_container_cluster_id = m.get('TargetContainerClusterId')

        if m.get('TargetCreateTime') is not None:
            self.target_create_time = m.get('TargetCreateTime')

        if m.get('TargetFileSystemId') is not None:
            self.target_file_system_id = m.get('TargetFileSystemId')

        if m.get('TargetInstanceId') is not None:
            self.target_instance_id = m.get('TargetInstanceId')

        if m.get('TargetInstanceName') is not None:
            self.target_instance_name = m.get('TargetInstanceName')

        if m.get('TargetPath') is not None:
            self.target_path = m.get('TargetPath')

        if m.get('TargetPrefix') is not None:
            self.target_prefix = m.get('TargetPrefix')

        if m.get('TargetTableName') is not None:
            self.target_table_name = m.get('TargetTableName')

        if m.get('TargetTime') is not None:
            self.target_time = m.get('TargetTime')

        if m.get('UdmDetail') is not None:
            self.udm_detail = m.get('UdmDetail')

        if m.get('UdmRegionId') is not None:
            self.udm_region_id = m.get('UdmRegionId')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

