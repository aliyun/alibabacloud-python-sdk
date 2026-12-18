2026-12-18 Version: 9.7.1
- Generated python 2015-12-01 for Dds.

2026-12-14 Version: 9.7.0
- Support API TransformDBInstanceToEcs.
- Update API CreateBackup: add request parameters Comment.
- Update API CreateDBInstance: add request parameters OpenSearch.
- Update API CreateDBInstance: add request parameters SearchClass.
- Update API CreateDBInstance: add request parameters SearchCount.
- Update API CreateDBInstance: add request parameters SearchStorage.
- Update API CreateNodeRoleTag: add request parameters ClientToken.
- Update API CreateNodeRoleTag: add request parameters DryRun.
- Update API CreateShardingDBInstance: add request parameters OpenSearch.
- Update API CreateShardingDBInstance: add request parameters SearchClass.
- Update API CreateShardingDBInstance: add request parameters SearchCount.
- Update API CreateShardingDBInstance: add request parameters SearchStorage.
- Update API DeleteNode: add request parameters DryRun.
- Update API DescribeBackups: add response parameters Body.Backups.$.Comment.
- Update API DescribeBackups: add response parameters Body.Backups.$.HasSearchBackup.
- Update API DescribeClusterBackups: add response parameters Body.ClusterBackups.$.Comment.
- Update API DescribeClusterBackups: add response parameters Body.ClusterBackups.$.Backups.$.HasSearchBackup.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.DrainStatus.
- Update API DescribeDBInstances: add request parameters KeyId.
- Update API DescribeKernelReleaseNotes: add request parameters CharacterType.
- Update API DescribePrice: add request parameters IgnoreExistingNodes.
- Update API ModifyDBInstanceAttribute: add request parameters ClientToken.
- Update API ModifyDBInstanceAttribute: add request parameters DryRun.
- Update API ModifyDBInstanceConfig: add request parameters ClientToken.
- Update API ModifyDBInstanceConfig: add request parameters DryRun.
- Update API ModifyDBInstanceDiskType: add request parameters ClientToken.
- Update API ModifyDBInstanceDiskType: add request parameters DryRun.
- Update API ModifyDBInstanceMaintainTime: add request parameters ClientToken.
- Update API ModifyDBInstanceMaintainTime: add request parameters DryRun.
- Update API ModifyDBInstanceMonitor: add request parameters ClientToken.
- Update API ModifyDBInstanceMonitor: add request parameters DryRun.
- Update API ModifyDBInstanceSpec: add request parameters DeleteRoleIds.
- Update API ModifyInstanceAutoRenewalAttribute: add request parameters ClientToken.
- Update API ModifyInstanceAutoRenewalAttribute: add request parameters DryRun.
- Update API ModifyNodeSpec: add request parameters DryRun.
- Update API ModifyNodeSpecBatch: add request parameters DryRun.
- Update API RestartDBInstance: add request parameters ClientToken.
- Update API RestartDBInstance: add request parameters DryRun.
- Update API RestartNode: add request parameters ClientToken.
- Update API RestartNode: add request parameters DryRun.
- Update API SwitchDBInstanceHA: add request parameters ClientToken.
- Update API SwitchDBInstanceHA: add request parameters DryRun.
- Update API TransformInstanceChargeType: add request parameters ClientToken.
- Update API TransformInstanceChargeType: add request parameters DryRun.
- Update API UpgradeDBInstanceEngineVersion: add request parameters ClientToken.
- Update API UpgradeDBInstanceEngineVersion: add request parameters DryRun.
- Update API UpgradeDBInstanceKernelVersion: add request parameters CharacterType.
- Update API UpgradeDBInstanceKernelVersion: add request parameters ClientToken.
- Update API UpgradeDBInstanceKernelVersion: add request parameters DryRun.


2026-11-19 Version: 9.6.0
- Support API DescribeAccountRoles.
- Support API DescribeDatabases.
- Update API CreateDBInstance: add request parameters DryRun.
- Update API CreateDBInstance: add request parameters MaintainEndTime.
- Update API CreateDBInstance: add request parameters MaintainStartTime.
- Update API CreateDBInstance: add request parameters TTLEnabled.
- Update API CreateNode: add request parameters DryRun.
- Update API CreateNodeBatch: add request parameters DryRun.
- Update API CreateShardingDBInstance: add request parameters DryRun.
- Update API CreateShardingDBInstance: add request parameters MaintainEndTime.
- Update API CreateShardingDBInstance: add request parameters MaintainStartTime.
- Update API CreateShardingDBInstance: add request parameters TTLEnabled.
- Update API DeleteDBInstance: add request parameters DryRun.
- Update API DescribeReplicaSetRole: add response parameters Body.ReplicaSets.$.IPAddress.
- Update API DestroyInstance: add request parameters DryRun.
- Update API ModifyDBInstanceSpec: add request parameters ClientToken.
- Update API ModifyDBInstanceSpec: add request parameters DryRun.
- Update API RenewDBInstance: add request parameters DryRun.
- Update API TransformToPrePaid: add request parameters ClientToken.
- Update API TransformToPrePaid: add request parameters DryRun.


2026-10-19 Version: 9.5.0
- Support API DescribeAdvancedBackupPolicy.
- Support API DescribeAdvancedBackupStatus.
- Support API ModifyAdvancedBackupPolicy.
- Support API ModifyAdvancedBackupStatus.
- Update API CreateAccount: add request parameters AccountDescription.
- Update API CreateAccount: add request parameters DBName.
- Update API CreateAccount: add request parameters Roles.
- Update API CreateAccount: add response parameters Body.TaskId.
- Update API DescribeAccounts: add request parameters CharacterType.
- Update API DescribeAccounts: add request parameters DBName.
- Update API DescribeAccounts: add response parameters Body.Accounts.$.DBName.
- Update API DescribeAccounts: add response parameters Body.Accounts.$.Roles.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.EbsBandwidth.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.EbsIOPS.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.EcsBandwidth.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.EcsIOPS.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.EbsBandwidth.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.EbsIOPS.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.EcsBandwidth.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.EcsIOPS.
- Update API DescribeDBInstanceEncryptionKey: add request parameters EncryptionType.
- Update API ModifyAccountDescription: add request parameters DBName.
- Update API ModifyDBInstanceSpec: add request parameters AlignPrimaryZone.
- Update API ModifyNodeSpec: add request parameters AlignPrimaryZone.
- Update API ModifyNodeSpecBatch: add request parameters AlignPrimaryZone.
- Update API ModifySecurityIps: add request parameters ClientToken.
- Update API ModifySecurityIps: add request parameters DryRun.
- Update API ResetAccountPassword: add request parameters DBName.
- Update API RestartDBInstance: add request parameters ParallelRestartMongos.


2026-08-10 Version: 9.4.2
- Generated python 2015-12-01 for Dds.

2026-07-15 Version: 9.4.1
- Update API CreateNode: add request parameters SearchDBInstanceClass.
- Update API CreateNode: add request parameters SearchNodeCount.
- Update API CreateNode: add request parameters SearchStorage.
- Update API DescribeClusterRecoverTime: add request parameters OnlyDbTableRecovery.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.AIGatewayEnabled.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardSearchNodes.
- Update API DescribeInstanceRecoverTime: add request parameters OnlyDbTableRecovery.
- Update API RestartDBInstance: add request parameters NodeType.


2026-04-13 Version: 9.4.0
- Support API DescribeBinlogFiles.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ColdDataEnabled.
- Update API DescribeMongoDBLogConfig: add response parameters Body.HotTtlForV2Standard.
- Update API DescribeMongoDBLogConfig: add response parameters Body.TtlForV2Standard.
- Update API DescribePrice: add response parameters Body.Order.Coupons.$.ActivityExtInfo.
- Update API DescribePrice: add response parameters Body.Order.Coupons.$.Effective.
- Update API DescribeRenewalPrice: add response parameters Body.Order.Coupons.$.ActivityExtInfo.
- Update API DescribeRenewalPrice: add response parameters Body.Order.Coupons.$.Effective.
- Update API DescribeReplicaSetRole: add response parameters Body.ConnectionStringSuffix.
- Update API DescribeShardingNetworkAddress: add response parameters Body.ConnectionStringSuffix.
- Update API ModifyAuditPolicy: add request parameters HotStoragePeriod.
- Update API ModifyDBInstanceConnectionString: add request parameters ForceModifySuffix.
- Update API ModifyDBInstanceConnectionString: add request parameters NetworkType.
- Update API ModifyDBInstanceConnectionString: add request parameters PortModifyOnly.
- Update API ModifyDBInstanceConnectionString: add response parameters Body.ModifiedConnectionString.


2025-12-29 Version: 9.3.0
- Support API CancelActiveOperationTasks.
- Support API CreateNodeRoleTag.
- Support API DeleteBackup.
- Support API DescribeRdsVSwitchs.
- Support API DescribeRdsVpcs.
- Support API DescribeRoleTagStatus.
- Support API DescribeVpcsForMongoDB.
- Support API ModifyActiveOperationMaintenanceConfig.
- Support API ModifyBackupExpireTime.
- Update API DescribeDBInstancePerformance: add request parameters SearchId.
- Update API DescribeDBInstanceSSL: add response parameters Body.ForceEncryption.
- Update API DescribeShardingNetworkAddress: add request parameters NetworkType.
- Update API ModifyDBInstanceSSL: add request parameters ForceEncryption.


2025-11-03 Version: 9.2.1
- Update API CreateBackup: add response parameters Body.BackupJobId.
- Update API DescribeBackups: add request parameters BackupJobId.
- Update API DescribeBackups: add request parameters ResourceGroupId.
- Update API DescribeClusterBackups: add request parameters BackupJobId.
- Update API DescribeClusterBackups: add request parameters ResourceGroupId.
- Update API DescribeClusterRecoverTime: add request parameters ResourceGroupId.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.SearchNodeClass.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.SearchNodeCount.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.SearchNodeStorage.
- Update API DescribeInstanceRecoverTime: add request parameters ResourceGroupId.
- Update API ModifyDBInstanceSpec: add request parameters SearchNodeClass.
- Update API ModifyDBInstanceSpec: add request parameters SearchNodeCount.
- Update API ModifyDBInstanceSpec: add request parameters SearchNodeStorage.


2025-08-27 Version: 9.2.0
- Support API AllocateDBInstanceSrvNetworkAddress.
- Support API ModifySrvNetworkAddress.
- Update API DescribeActiveOperationTasks: add response parameters Body.Items.$.TaskParams.
- Update API DescribeClusterRecoverTime: add request parameters DestRegion.
- Update API DescribeClusterRecoverTime: add request parameters SrcRegion.
- Update API DescribeInstanceRecoverTime: add request parameters DestRegion.
- Update API DescribeInstanceRecoverTime: add request parameters SrcRegion.
- Update API DescribePrice: add response parameters Body.SubOrders.$.ModuleInstance.$.UnitPriceUnit4Buy.
- Update API DescribeUserEncryptionKeyList: add request parameters RoleARN.
- Update API ModifyDBInstanceSpec: add request parameters TargetHiddenZoneId.
- Update API ModifyDBInstanceSpec: add request parameters TargetSecondaryZoneId.
- Update API ModifyDBInstanceSpec: add request parameters TargetVswitchId.
- Update API ModifyDBInstanceSpec: add request parameters TargetZoneId.
- Update API ModifyNodeSpec: add request parameters TargetHiddenZoneId.
- Update API ModifyNodeSpec: add request parameters TargetSecondaryZoneId.
- Update API ModifyNodeSpec: add request parameters TargetVswitchId.
- Update API ModifyNodeSpec: add request parameters TargetZoneId.
- Update API ModifyNodeSpecBatch: add request parameters TargetHiddenZoneId.
- Update API ModifyNodeSpecBatch: add request parameters TargetSecondaryZoneId.
- Update API ModifyNodeSpecBatch: add request parameters TargetVswitchId.
- Update API ModifyNodeSpecBatch: add request parameters TargetZoneId.


2025-07-31 Version: 9.1.0
- Support API ModifyDBInstanceAttribute.
- Update API CreateBackup: add request parameters BackupRetentionPeriod.
- Update API DescribeBackupPolicy: add response parameters Body.PreserveOneEachHour.
- Update API DescribeBackups: add response parameters Body.Backups.$.BackupExpireTime.
- Update API DescribeClusterBackups: add response parameters Body.ClusterBackups.$.BackupExpireTime.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.DisasterRecoveryInfo.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstances.$.ShardList.$.ReplicaSetName.
- Update API DescribePrice: add response parameters Body.Order.TotalCostAmount.
- Update API ModifyBackupPolicy: add request parameters PreserveOneEachHour.
- Update API ModifyDBInstanceSSL: add request parameters SwitchMode.
- Update API ModifyDBInstanceTDE: add request parameters SwitchMode.
- Update API ModifyParameters: add request parameters SwitchMode.
- Update API RestartDBInstance: add request parameters SwitchMode.
- Update API RestartNode: add request parameters SwitchMode.


2025-04-09 Version: 9.0.0
- Support API DescribeDBInstanceSpecInfo.
- Update API DescribeActiveOperationTasks: add request parameters ResourceGroupId.
- Update API DescribeAvailabilityZones: add request parameters InstanceType.
- Update API DescribeHistoryTasks: add request parameters ResourceGroupId.
- Update API DescribeHistoryTasks: update response parameters Body.Items.$.Status' type has changed.
- Update API DescribeHistoryTasks: update response parameters Body.Items.$.Status' format has changed.
- Update API DescribeHistoryTasksStat: add request parameters ResourceGroupId.
- Update API ModifyActiveOperationTasks: add request parameters ResourceGroupId.


2025-02-10 Version: 8.2.0
- Support API CheckServiceLinkedRole.
- Support API DescribeActiveOperationMaintenanceConfig.
- Support API DescribeActiveOperationTask.
- Support API DescribeActiveOperationTaskRegion.
- Support API ModifyDBInstanceConfig.
- Update API CreateAccount: add param CharacterType.
- Update API CreateDBInstance: update param EngineVersion.
- Update API CreateShardingDBInstance: update param RestoreType.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstancesOverview: add param ShowTags.
- Update API DescribePrice: update response param.
- Update API ModifyAccountDescription: add param CharacterType.
- Update API ModifySecurityIps: update param ModifyMode.
- Update API ModifySecurityIps: update response param.


2024-11-05 Version: 8.1.1
- Generated python 2015-12-01 for Dds.

2024-11-05 Version: 8.1.0
- Support API DescribeRestoreDBInstanceList.
- Update API CheckRecoveryCondition: add param EngineVersion.
- Update API DescribeBackups: update response param.
- Update API DescribeClusterBackups: update response param.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstanceMonitor: update response param.
- Update API DescribeReplicaSetRole: update response param.
- Update API DescribeShardingNetworkAddress: update response param.
- Update API UpgradeDBInstanceEngineVersion: add param SwitchMode.
- Update API UpgradeDBInstanceKernelVersion: add param SwitchMode.


2024-08-28 Version: 8.0.1
- Update API DescribeDBInstanceAttribute: update response param.


2024-08-01 Version: 8.0.0
- Support API RestartNode.
- Delete API RestoreDBInstance.
- Update API CheckRecoveryCondition: add param DestRegion.
- Update API CheckRecoveryCondition: add param InstanceType.
- Update API CheckRecoveryCondition: add param RestoreType.
- Update API CheckRecoveryCondition: add param SrcRegion.
- Update API CreateDBInstance: add param RestoreType.
- Update API CreateDBInstance: add param SrcRegion.
- Update API CreateDBInstance: update param Engine.
- Update API CreateDBInstance: update param EngineVersion.
- Update API CreateDBInstance: update param StorageEngine.
- Update API CreateShardingDBInstance: add param BackupId.
- Update API CreateShardingDBInstance: add param DestRegion.
- Update API CreateShardingDBInstance: add param RestoreType.
- Update API CreateShardingDBInstance: add param SrcRegion.
- Update API DescribeBackupPolicy: add param InstanceType.
- Update API DescribeBackupPolicy: add param SrcRegion.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackups: add param DestRegion.
- Update API DescribeBackups: add param SrcRegion.
- Update API DescribeBackups: update response param.
- Update API DescribeClusterBackups: add param DestRegion.
- Update API DescribeClusterBackups: add param SrcRegion.
- Update API DescribeClusterBackups: update response param.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstancePerformance: add param Interval.
- Update API DescribeDBInstances: update response param.
- Update API DescribePrice: update response param.
- Update API DestroyInstance: update param DBInstanceId.
- Update API DestroyInstance: update param InstanceId.
- Update API MigrateAvailableZone: add param HiddenZoneId.
- Update API MigrateAvailableZone: add param SecondaryZoneId.
- Update API ModifyBackupPolicy: add param BackupRetentionPolicyOnClusterDeletion.
- Update API ModifyBackupPolicy: add param CrossBackupPeriod.
- Update API ModifyBackupPolicy: add param CrossBackupType.
- Update API ModifyBackupPolicy: add param CrossLogRetentionType.
- Update API ModifyBackupPolicy: add param CrossLogRetentionValue.
- Update API ModifyBackupPolicy: add param CrossRetentionType.
- Update API ModifyBackupPolicy: add param CrossRetentionValue.
- Update API ModifyBackupPolicy: add param DestRegion.
- Update API ModifyBackupPolicy: add param EnableCrossLogBackup.
- Update API ModifyBackupPolicy: add param InstanceType.
- Update API ModifyBackupPolicy: add param SrcRegion.
- Update API ModifyBackupPolicy: update param PreferredBackupPeriod.
- Update API ModifyBackupPolicy: update param PreferredBackupTime.


2024-04-16 Version: 7.0.0
- Update API DescribeBackupTasks: update param BackupJobId.
- Update API DescribeBackupTasks: update response param.
- Update API DescribeBackups: update response param.
- Update API MigrateAvailableZone: delete param Category.
- Update API ModifyTaskInfo: update param StepName.
- Update API ModifyTaskInfo: update param TaskAction.


2024-04-07 Version: 6.4.1
- Update API DescribePrice: update response param.


2024-04-01 Version: 6.4.0
- Support API ModifyDBInstanceDiskType.


2024-03-25 Version: 6.3.1
- Update API DescribeBackups: update response param.


2024-03-20 Version: 6.3.0
- Support API DescribeBackupStorage.
- Support API DescribeBackupTasks.
- Support API DescribeInstanceRecoverTime.
- Support API ModifyActiveOperationTasks.
- Update API CreateDBInstance: update param EngineVersion.
- Update API CreateShardingDBInstance: update param EngineVersion.
- Update API CreateShardingDBInstance: update param NetworkType.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackups: update response param.
- Update API DescribePrice: update response param.
- Update API MigrateAvailableZone: add param Category.
- Update API ModifyBackupPolicy: add param HighFrequencyBackupRetention.
- Update API ReleaseNodePrivateNetworkAddress: add param ConnectionType.
- Update API ReleasePublicNetworkAddress: add param ConnectionType.


2024-03-11 Version: 6.2.0
- Support API DescribeBackupStorage.
- Support API DescribeBackupTasks.
- Support API DescribeInstanceRecoverTime.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackups: update response param.
- Update API DescribePrice: update response param.
- Update API ModifyBackupPolicy: add param HighFrequencyBackupRetention.


2024-03-06 Version: 6.1.0
- Support API DescribeBackupTasks.
- Support API DescribeInstanceRecoverTime.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackups: update response param.
- Update API DescribePrice: update response param.
- Update API ModifyBackupPolicy: add param HighFrequencyBackupRetention.
- Update API ModifyBackupPolicy: delete param SecurityToken.


2024-02-27 Version: 6.0.0
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackups: update response param.
- Update API ModifyBackupPolicy: add param HighFrequencyBackupRetention.
- Update API ModifyBackupPolicy: delete param SecurityToken.


2024-02-21 Version: 5.0.7
- Generated python 2015-12-01 for Dds.

2024-01-31 Version: 5.0.6
- Update API DescribePriceupdate response param.
- Update API RenewDBInstanceadd AutoRenew param.


2024-01-30 Version: 5.0.5
- Update API DescribeDBInstancesupdate ExpireTime param.


2024-01-22 Version: 5.0.4
- Generated python 2015-12-01 for Dds.

2024-01-10 Version: 5.0.3
- Generated python 2015-12-01 for Dds.

2024-01-10 Version: 5.0.2
- Generated python 2015-12-01 for Dds.

2023-12-26 Version: 5.0.1
- Generated python 2015-12-01 for Dds.

2023-12-13 Version: 5.0.0
- Generated python 2015-12-01 for Dds.

2023-11-03 Version: 4.0.1
- Generated python 2015-12-01 for Dds.

2023-10-31 Version: 4.0.0
- Generated python 2015-12-01 for Dds.

2023-10-20 Version: 3.8.0
- Generated python 2015-12-01 for Dds.

2023-10-19 Version: 3.7.7
- Generated python 2015-12-01 for Dds.

2023-10-17 Version: 3.7.6
- Generated python 2015-12-01 for Dds.

2023-09-18 Version: 3.7.5
- Generated python 2015-12-01 for Dds.

2023-09-11 Version: 3.7.4
- Generated python 2015-12-01 for Dds.

2023-09-01 Version: 3.7.3
- Generated python 2015-12-01 for Dds.

2023-08-25 Version: 3.7.2
- Generated python 2015-12-01 for Dds.

2023-08-24 Version: 3.7.1
- Generated python 2015-12-01 for Dds.

2023-08-09 Version: 3.7.0
- Generated python 2015-12-01 for Dds.

2023-03-31 Version: 3.6.16
- Update by SDK platform.

2023-03-17 Version: 3.6.15
- Update by SDK platform.

2023-02-17 Version: 3.6.14
- Update by SDK platform.

2023-02-02 Version: 3.6.13
- Update by SDK platform.

2022-12-29 Version: 3.6.12
- Update by SDK platform.

2022-10-19 Version: 3.6.11
- Update by SDK platform.

2022-10-08 Version: 3.6.10
- Update by SDK platform.

2022-07-19 Version: 3.6.9
- Update by SDK platform.

2022-06-27 Version: 3.6.8
- Update by SDK platform.

2022-06-14 Version: 3.6.7
- Update by SDK platform.

2022-04-19 Version: 3.6.6
- Update by SDK platform.

2022-01-28 Version: 3.6.5
- Update by SDK platform.

2022-01-12 Version: 1.0.7
- Update sdk by platform.

2022-01-12 Version: 1.0.6
- Update sdk by platform.

2021-12-31 Version: 1.0.5
- Update mongodb sdk.

2021-11-23 Version: 1.0.4
- AMP version.

2021-05-10 Version: 1.0.3
- AMP Version Change.

2021-05-08 Version: 1.0.2
- AMP Version Change.

2021-03-30 Version: 1.0.1
- Generated python 2015-12-01 for Dds.

2021-02-17 Version: 1.0.0
- AMP Version Change.

