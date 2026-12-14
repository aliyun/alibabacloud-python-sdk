2026-12-14 Version: 2.9.0
- Support API UpdateSnapshotExpireTime.


2026-12-11 Version: 2.8.0
- Support API GetSnapshotErrorFileDownloadLink.


2026-12-09 Version: 2.7.2
- Update API ExecutePolicyV2: add request parameters All.


2026-10-23 Version: 2.7.1
- Update API DescribeVaults: add response parameters Body.Vaults.$.BackupPlanStatistics.Cpfs.


2026-08-25 Version: 2.6.3
- Update API CreatePolicyV2: add request parameters Rules.$.DataSourceFilters.$.AccountScope.
- Update API CreatePolicyV2: add request parameters Rules.$.DataSourceFilters.$.Accounts.
- Update API DescribePoliciesV2: add request parameters AccountScope.
- Update API DescribePoliciesV2: add request parameters Accounts.
- Update API DescribePoliciesV2: add request parameters RuleScope.
- Update API DescribePoliciesV2: add response parameters Body.Policies.$.Rules.$.DataSourceFilters.$.AccountScope.
- Update API DescribePoliciesV2: add response parameters Body.Policies.$.Rules.$.DataSourceFilters.$.Accounts.
- Update API UpdatePolicyV2: add request parameters Rules.$.DataSourceFilters.$.AccountScope.
- Update API UpdatePolicyV2: add request parameters Rules.$.DataSourceFilters.$.Accounts.


2026-04-13 Version: 2.6.1
- Update API DescribeRestoreJobs2: add response parameters Body.RestoreJobs.$.SourceResourceId.
- Update API ListProtectedResources: add request parameters HasSnapshot.
- Update API ListProtectedResources: add response parameters Body.ProtectedResources.$.BackupPlanCount.
- Update API ListProtectedResources: add response parameters Body.ProtectedResources.$.ResourceRegionId.


2026-03-31 Version: 2.6.0
- Support API DescribeDataSources.
- Support API RemoveDataSource.
- Support API UpdateDataSource.


2026-03-30 Version: 2.5.0
- Support API AddDataSource.


2026-03-30 Version: 2.5.0
- Support API AddDataSource.


2026-03-30 Version: 2.5.0
- Support API AddDataSource.


2026-03-30 Version: 2.5.0
- Support API AddDataSource.


2026-03-24 Version: 2.4.1
- Update API DescribeBackupJobs2: add response parameters Body.BackupJobs.$.TriggerMode.


2026-03-19 Version: 2.4.0
- Support API BrowseFiles.
- Support API GetBasicStatistics.
- Update API CreateBackupPlan: add request parameters Edition.


2026-01-06 Version: 2.3.1
- Update API DescribeCrossAccounts: add response parameters Body.CrossAccounts.$.CrossAccountType.


2025-12-16 Version: 2.3.0
- Support API CreateVaultReplication.
- Support API DeleteVaultReplication.
- Update API CreateVault: add request parameters Replication.
- Update API DescribeVaults: add request parameters Replication.
- Update API DescribeVaults: add request parameters VaultOwnerId.
- Update API DescribeVaults: add response parameters Body.Vaults.$.ReplicationSourceOwnerId.
- Update API DescribeVaults: add response parameters Body.Vaults.$.ReplicationStatus.
- Update API DescribeVaults: add response parameters Body.Vaults.$.ReplicationTargetOwnerId.
- Update API DescribeVaults: add response parameters Body.Vaults.$.ReplicationTargetVaultId.
- Update API DescribeVaults: add response parameters Body.Vaults.$.RsTargetAccountIds.
- Update API DescribeVaults: add response parameters Body.Vaults.$.VaultOwnerId.


2025-11-20 Version: 2.2.0
- Support API ListProtectedResources.


2025-10-11 Version: 2.1.10
- Update API DescribeUdmSnapshots: add response parameters Body.Snapshots.$.ArchiveErrorMessage.
- Update API DescribeUdmSnapshots: add response parameters Body.Snapshots.$.ArchiveStatus.
- Update API DescribeUdmSnapshots: add response parameters Body.Snapshots.$.ArchiveTriggerTime.


2025-09-10 Version: 2.1.9
- Update API CancelBackupJob: add request parameters Edition.
- Update API CancelRestoreJob: add request parameters Edition.
- Update API CreateRestoreJob: add request parameters Edition.
- Update API DeleteBackupPlan: add request parameters Edition.
- Update API DescribeBackupJobs2: add request parameters Edition.
- Update API DescribeBackupPlans: add request parameters Edition.
- Update API DescribeBackupPlans: add response parameters Body.BackupPlans.$.LatestFinishJobId.
- Update API DescribeRestoreJobs2: add request parameters Edition.
- Update API DescribeRestoreJobs2: add response parameters Body.RestoreJobs.$.SourceInstanceId.
- Update API DisableBackupPlan: add request parameters Edition.
- Update API EnableBackupPlan: add request parameters Edition.
- Update API ExecuteBackupPlan: add request parameters Edition.
- Update API SearchHistoricalSnapshots: add request parameters Edition.
- Update API SearchHistoricalSnapshots: add response parameters Body.Snapshots.$.ProtectedDataSize.
- Update API UpdateBackupPlan: add request parameters Edition.


2025-08-07 Version: 2.1.8
- Generated python 2017-09-08 for hbr.

2025-08-05 Version: 2.1.7
- Update API DescribeBackupPlans: add response parameters Body.BackupPlans.$.BusinessStatus.
- Update API DescribeHanaBackupPlans: add response parameters Body.HanaBackupPlans.$.BusinessStatus.
- Update API DescribePoliciesV2: add response parameters Body.Policies.$.BusinessStatus.


2025-04-07 Version: 2.1.6
- Update API DescribeBackupClients: add request parameters Filters.


2025-03-06 Version: 2.1.5
- Update API DescribeClients: update response param.
- Update API UpdatePolicyV2: update param Rules.


2025-03-02 Version: 2.1.4
- Update API DescribeVaults: add param VaultName.


2025-02-20 Version: 2.1.3
- Update API CreateBackupPlan: add param ClusterId.
- Update API CreateBackupPlan: add param DataSourceId.
- Update API DescribeBackupJobs2: update response param.
- Update API DescribeUdmSnapshots: update response param.


2024-12-27 Version: 2.1.0
- Support API DeleteAirEcsInstance.
- Update API DeleteUdmDisk: update param DiskId.
- Update API DescribeBackupJobs2: update response param.
- Update API DescribeClients: update param ClientType.
- Update API StartHanaDatabaseAsync: update param ClusterId.
- Update API StartHanaDatabaseAsync: update param VaultId.
- Update API StopHanaDatabaseAsync: update param ClusterId.
- Update API StopHanaDatabaseAsync: update param VaultId.
- Update API UpdateHanaRetentionSetting: update param ClusterId.
- Update API UpdateHanaRetentionSetting: update param VaultId.


2024-12-10 Version: 2.0.3
- Update API CreatePolicyBindings: update param PolicyBindingList.
- Update API CreatePolicyV2: update param Rules.
- Update API DescribeBackupPlans: update response param.
- Update API DescribeClients: update param VaultId.
- Update API DescribePoliciesV2: update response param.
- Update API DescribePolicyBindings: update response param.
- Update API SearchHistoricalSnapshots: update param Query.
- Update API UninstallClient: update param VaultId.
- Update API UpdatePolicyBinding: update param AdvancedOptions.
- Update API UpdatePolicyV2: update param Rules.


2024-11-13 Version: 2.0.2
- Update API CreatePolicyBindings: update param PolicyBindingList.
- Update API CreatePolicyV2: update param Rules.
- Update API DescribePoliciesV2: update response param.
- Update API DescribePolicyBindings: update response param.
- Update API UpdatePolicyBinding: update param AdvancedOptions.
- Update API UpdatePolicyV2: update param Rules.


2024-10-30 Version: 2.0.1
- Update API DescribeVaults: update response param.


2024-10-08 Version: 2.0.0
- Support API DeleteUdmDisk.
- Support API DeleteUdmEcsInstance.
- Delete API AttachNasFileSystem.
- Update API CreateBackupJob: update param Detail.
- Update API CreateBackupJob: update param InstanceId.
- Update API CreateClients: add param CrossAccountRoleName.
- Update API CreateClients: add param CrossAccountType.
- Update API CreateClients: add param CrossAccountUserId.
- Update API CreateClients: update response param.
- Update API CreateHanaInstance: add param CrossAccountRoleName.
- Update API CreateHanaInstance: add param CrossAccountType.
- Update API CreateHanaInstance: add param CrossAccountUserId.
- Update API CreatePolicyBindings: update param PolicyBindingList.
- Update API CreatePolicyV2: add param PolicyType.
- Update API CreatePolicyV2: update param Rules.
- Update API CreateReplicationVault: add param EncryptType.
- Update API CreateReplicationVault: add param KmsKeyId.
- Update API CreateVault: update response param.
- Update API DeleteClient: update response param.
- Update API DescribeBackupJobs2: update response param.
- Update API DescribeHanaBackupPlans: update param PageNumber.
- Update API DescribeHanaBackupPlans: update param PageSize.
- Update API DescribeHanaInstances: update response param.
- Update API DescribePoliciesV2: update response param.
- Update API DescribePolicyBindings: update response param.
- Update API DescribeRegions: delete param NeedVaultCount.
- Update API DescribeRegions: update response param.
- Update API DescribeVaults: update response param.
- Update API UninstallClient: update response param.
- Update API UpdatePolicyBinding: add param Exclude.
- Update API UpdatePolicyBinding: add param Include.
- Update API UpdatePolicyBinding: add param Source.
- Update API UpdatePolicyBinding: add param SpeedLimit.
- Update API UpdatePolicyBinding: update param Disabled.
- Update API UpdatePolicyV2: update param Rules.


2024-02-23 Version: 1.0.6
- Update API CreateClients: update response param.
- Update API CreatePolicyV2: update param Rules.
- Update API CreateVault: update response param.
- Update API DeleteClient: update response param.
- Update API DescribePoliciesV2: update response param.
- Update API UninstallClient: update response param.
- Update API UpdatePolicyV2: update param Rules.


2024-02-21 Version: 1.0.5
- Update API CreatePolicyV2: update param Rules.
- Update API DescribePoliciesV2: update response param.
- Update API UpdatePolicyV2: update param Rules.


2024-02-20 Version: 1.0.4
- Update API DescribePoliciesV2: update response param.


2024-02-01 Version: 1.0.3
- Update API DescribeVaultsupdate response param.


2024-01-30 Version: 1.0.2
- Update API CreateBackupPlanadd Disabled param.
update VaultId param.
- Update API DeleteBackupPlanadd RequireNoRunningJobs param.
update VaultId param.
- Update API DescribeBackupPlansupdate response param.
- Update API DescribeVaultReplicationRegionsupdate VaultId param.


2024-01-25 Version: 1.0.1
- Generated python 2017-09-08 for hbr.

2024-01-05 Version: 1.0.0
- Generated python 2017-09-08 for hbr.

