2026-12-27 Version: 3.15.4
- Update API DescribeOpenSearchInfo: add response parameters Body.Data.Instance.ResourceGroupId.
- Update API DescribeOpenSearchTopology: add request parameters EndTime.
- Update API DescribeOpenSearchTopology: add request parameters StartTime.
- Update API DescribeOpenSearchTopology: add response parameters Body.Data.HistoryNodes.
- Update API DescribeOpenSearchTopology: add response parameters Body.Data.Nodes.$.PhyInstanceName.


2026-12-16 Version: 3.15.3
- Update API DescribeBackupPolicy: add response parameters Body.Data.EnableImmutableBackup.
- Update API UpdateBackupPolicy: add request parameters EnableImmutableBackup.
- Update API UpdateBackupPolicy: add response parameters Body.Data.EnableImmutableBackup.


2026-12-13 Version: 3.15.2
- Update API CreateDBInstance: add request parameters CpuType.
- Update API CreateDBInstance: add request parameters ServerlessConfiguration.
- Update API CreateDBInstance: add request parameters SpecCategory.
- Update API CreateDBInstance: add request parameters SpecificationComplete.
- Update API CreateDBInstance: add response parameters Body.ConfigVersion.
- Update API CreateDBInstance: add response parameters Body.Status.
- Update API DeleteDBInstance: add response parameters Body.Data.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.ServerlessSummary.
- Update API DescribeDBInstances: add response parameters Body.DBInstances.$.ServerlessSummary.
- Update API DescribeTasks: add response parameters Body.Items.$.WorkflowId.
- Update API RestoreDBInstance: add request parameters ServerlessConfiguration.
- Update API RestoreDBInstance: add request parameters TargetMode.
- Update API RestoreDBInstance: add response parameters Body.ConfigVersion.
- Update API RestoreDBInstance: add response parameters Body.Status.


2026-12-09 Version: 3.15.1
- Update API DescribeContext0Info: add response parameters Body.Data.Instance.SSLEnabled.


2026-12-09 Version: 3.15.0
- Support API QueryShow.


2026-11-24 Version: 3.14.1
- Generated python 2020-02-02 for polardbx.

2026-10-30 Version: 3.13.2
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.SearchEnabled.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.SearchInstance.


2026-10-28 Version: 3.13.1
- Generated python 2020-02-02 for polardbx.

2026-08-31 Version: 3.12.0
- Support API QueryColumnarLog.
- Support API QueryColumnarLogSSE.
- Update API ExecuteMetaQuery: add request parameters MaxResultRows.
- Update API ExecuteMetaQuery: add response parameters Body.Data.AppliedOffset.
- Update API ExecuteMetaQuery: add response parameters Body.Data.AppliedRowLimit.
- Update API ExecuteMetaQuery: add response parameters Body.Data.HasMore.
- Update API ExecuteMetaQuery: add response parameters Body.Data.RecordsSizeBytes.
- Update API ExecuteMetaQuery: add response parameters Body.Data.ReturnedRowCount.


2026-08-22 Version: 3.11.0
- Support API AllocateContext0PublicConnection.
- Support API CreateContext0.
- Support API CreateOpenSearch.
- Support API CreateOpenSearchAccount.
- Support API CreateOpenSearchWhitelistGroup.
- Support API DeleteContext0.
- Support API DeleteOpenSearch.
- Support API DeleteOpenSearchAccount.
- Support API DeleteOpenSearchWhitelistGroup.
- Support API DescribeContext0Config.
- Support API DescribeContext0Info.
- Support API DescribeContext0SecurityIps.
- Support API DescribeOpenSearchAccountInfo.
- Support API DescribeOpenSearchConnectionInfo.
- Support API DescribeOpenSearchInfo.
- Support API DescribeOpenSearchInstances.
- Support API DescribeOpenSearchNodes.
- Support API DescribeOpenSearchResourceUsage.
- Support API DescribeOpenSearchTopology.
- Support API DescribeOpenSearchWhitelists.
- Support API DisableOpenSearchPublicEndpoint.
- Support API EnableOpenSearchPublicEndpoint.
- Support API ModifyContext0SecurityIps.
- Support API ModifyOpenSearchAccessProtocol.
- Support API ModifyOpenSearchClass.
- Support API ModifyOpenSearchWhitelistGroup.
- Support API ReleaseContext0PublicConnection.
- Support API ResetOpenSearchPassword.
- Support API RestartOpenSearch.
- Support API ScaleInOpenSearch.
- Support API ScaleOutOpenSearch.


2026-07-16 Version: 3.9.0
- Support API CreateServiceAccount.
- Support API DeleteServiceAccount.
- Support API DescribeServiceAccount.
- Support API ExecuteMetaQuery.
- Update API CreatePolardbxSupabaseInstance: add request parameters NodeSpec.


2026-07-03 Version: 3.8.0
- Support API CheckHealth.
- Support API CreatePolardbxSupabaseInstance.
- Support API CreateSupabaseNetType.
- Support API DeletePolardbxSupabaseInstance.
- Support API DeleteSupabaseNetType.
- Support API DescribeSupabaseApiKey.
- Support API DescribeSupabaseInstanceAttribute.
- Support API DescribeSupabaseInstances.
- Support API DescribeSupabaseIpWhitelist.
- Support API ModifySupabaseDashboardPassword.
- Support API ModifySupabaseSecurityIPList.
- Support API RestartSupabaseInstance.


2026-06-24 Version: 3.7.0
- Support API AllocateMem0PublicConnection.
- Support API ReleaseMem0PublicConnection.


2026-06-23 Version: 3.6.0
- Support API CreateGatewayConsumerForPolarDBX.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.AiGatewayEnabled.


2026-06-18 Version: 3.5.0
- Support API DescribeMem0SecurityIps.
- Support API ModifyMem0SecurityIps.
- Support API ResetMem0AccountPassword.
- Update API CreateMem0: add response parameters Body.AccessDeniedDetail.
- Update API DeleteMem0: add response parameters Body.AccessDeniedDetail.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.DnStorageSpace.
- Update API DescribeMem0Info: add response parameters Body.AccessDeniedDetail.


2026-06-18 Version: 3.5.0
- Support API DescribeMem0SecurityIps.
- Support API ModifyMem0SecurityIps.
- Support API ResetMem0AccountPassword.
- Update API CreateMem0: add response parameters Body.AccessDeniedDetail.
- Update API DeleteMem0: add response parameters Body.AccessDeniedDetail.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.DnStorageSpace.
- Update API DescribeMem0Info: add response parameters Body.AccessDeniedDetail.


2026-06-09 Version: 3.4.2
- Update API DescribeCdcVersionList: add request parameters InstanceName.


2026-05-22 Version: 3.4.1
- Update API DeleteSubCNInstance: add request parameters InstanceClusterName.


2026-05-09 Version: 3.4.0
- Support API CreateGdnStandbyMember.
- Support API CreateSubCNInstance.
- Support API DeleteSubCNInstance.
- Support API DescribeDBInstanceEndpoint.
- Support API UpdateCustinsParam.
- Update API AllocateInstancePublicConnection: add request parameters InstanceClusterName.
- Update API DescribeDBInstanceTopology: add response parameters Body.Data.LogicInstanceTopology.Items.$.InstanceClusterName.
- Update API DescribeDBInstanceTopology: add response parameters Body.Data.LogicInstanceTopology.Items.$.ReadType.
- Update API ModifyDBInstanceVip: add request parameters InstanceClusterName.


2026-05-07 Version: 3.3.0
- Support API RestoreDBInstance.


2026-04-08 Version: 3.2.0
- Support API CreateMem0.
- Support API DeleteMem0.
- Support API DescribeMem0Info.


2026-04-03 Version: 3.1.7
- Update API DescribeParameterTemplates: add response parameters Body.Data.Parameters.$.UserChangable.


2026-03-16 Version: 3.1.6
- Update API SwitchGdnMemberRole: add request parameters DstMainConnectString.
- Update API SwitchGdnMemberRole: add request parameters DstMainPort.
- Update API SwitchGdnMemberRole: add request parameters IsModifyEndpoint.
- Update API SwitchGdnMemberRole: add request parameters SrcMainConnectString.
- Update API SwitchGdnMemberRole: add request parameters SrcMainPort.


2026-03-04 Version: 3.1.5
- Update API CreateDBInstance: add request parameters OriginMinorVersion.
- Update API CreateDBInstance: add request parameters StorageType.


2026-02-26 Version: 3.1.4
- Update API DescribeBackupPolicy: add response parameters Body.Data.CrossRegionFilterValue.
- Update API UpdateBackupPolicy: add request parameters CrossRegionFilterValue.
- Update API UpdateBackupPolicy: add response parameters Body.Data.CrossRegionFilterValue.


2026-01-22 Version: 3.1.3
- Update API DescribeDBInstances: add request parameters Description.


2025-12-18 Version: 3.1.2
- Update API CreateDBInstance: add request parameters Description.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.EngineVersion.
- Update API DescribeDBInstances: add response parameters Body.DBInstances.$.EngineVersion.


2025-11-25 Version: 3.1.1
- Update API DescribeComponentPropeties: add request parameters StorageType.


2025-10-14 Version: 3.1.0
- Support API AttachColumnarInstance.
- Support API CheckSqlAuditSlsStatus.
- Support API CloseEngineMigration.
- Support API ConfirmNoConnection.
- Support API CreateCustomEndpoint.
- Support API CreateDataImportTask.
- Support API CreateGdnInstance.
- Support API CreateRplInspectionTask.
- Support API CreateSQLEvaluateTask.
- Support API CreateStoragePool.
- Support API CreateStructureImportTask.
- Support API CreateTransformOperation.
- Support API DeleteCustomEndpoint.
- Support API DeleteEvaluateAndImportTask.
- Support API DeleteGdnInstance.
- Support API DescribeAvailableCrossRegions.
- Support API DescribeCdcClassList.
- Support API DescribeCdcVersionList.
- Support API DescribeColumnarClassList.
- Support API DescribeColumnarInfo.
- Support API DescribeColumnarVersionList.
- Support API DescribeComponentPropeties.
- Support API DescribeCustomEndpointList.
- Support API DescribeDataImportTaskInfo.
- Support API DescribeEnabledCrossRegions.
- Support API DescribeEvaluateAndImportTask.
- Support API DescribeEvaluateAndImportTasks.
- Support API DescribeParameterGroups.
- Support API DescribePolarxDataNodes.
- Support API DescribeRdsVpcs.
- Support API DescribeRdsVswitches.
- Support API DescribeRplInspectionTask.
- Support API DescribeShowStorageInfo.
- Support API DescribeSqlAuditInfo.
- Support API DescribeSqlFlashbackTaskList.
- Support API DescribeStoragePoolInfo.
- Support API DescribeStructureImportTaskInfo.
- Support API DescribeTransformStatus.
- Support API DisableSqlAudit.
- Support API EnableSqlAudit.
- Support API MigrateDBInstance.
- Support API ModifyCdcClass.
- Support API ModifyColumnarClass.
- Support API ModifyCustomEndpoint.
- Support API ModifyCustomEndpointNet.
- Support API ModifyDBInstanceMaintainTime.
- Support API ModifyDBInstanceVip.
- Support API ModifyEngineMigration.
- Support API PreCheckSqlFlashbackTask.
- Support API RefreshImportMeta.
- Support API ResetAccountPasswordRestrict.
- Support API RestartDataImportTask.
- Support API SkipCurrentStep.
- Support API StartSwitchDatabase.
- Support API StopDataImportTask.
- Support API SubmitSqlFlashbackTask.
- Support API UpgradeCDCVersion.
- Support API UpgradeColumnarVersion.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.GdnMode.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.RplConflictStrategy.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.RplDmlStrategy.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.RplSyncDdl.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.MemberList.$.DataSyncStatus.
- Update API DescribeGdnInstances: add response parameters Body.Data.GdnInstanceList.$.MemberList.$.ReadWriteStatus.


2025-09-10 Version: 3.0.4
- Update API DescribeDBInstances: add response parameters Body.DBInstances.$.Nodes.$.Name.


2025-09-10 Version: 3.0.4
- Update API DescribeDBInstances: add response parameters Body.DBInstances.$.Nodes.$.Name.


2025-07-16 Version: 3.0.3
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.CpuType.


2025-07-03 Version: 3.0.2
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBInstance.StorageType.
- Update API DescribeDBInstances: add response parameters Body.DBInstances.$.StorageType.


2025-04-01 Version: 3.0.1
- Generated python 2020-02-02 for polardbx.

2025-04-01 Version: 3.0.0
- Support API DescribeCdcInfo.
- Update API CreateDBInstance: update request parameters CNNodeCount' type has changed.
- Update API CreateDBInstance: update request parameters CNNodeCount' format has changed.
- Update API CreateDBInstance: update request parameters DNNodeCount' type has changed.
- Update API CreateDBInstance: update request parameters DNNodeCount' format has changed.
- Update API DescribeSlowLogRecords: add response parameters Body.Items.$.TemplateId.
- Update API UpdatePolarDBXInstanceNode: update request parameters CNNodeCount' type has changed.
- Update API UpdatePolarDBXInstanceNode: update request parameters CNNodeCount' format has changed.
- Update API UpdatePolarDBXInstanceNode: update request parameters DNNodeCount' type has changed.
- Update API UpdatePolarDBXInstanceNode: update request parameters DNNodeCount' format has changed.
- Update API UpdatePolarDBXInstanceNode: update request parameters DbInstanceNodeCount' type has changed.
- Update API UpdatePolarDBXInstanceNode: update request parameters DbInstanceNodeCount' format has changed.


2025-02-18 Version: 2.2.2
- Update API DescribeGdnInstances: update response param.
- Update API SwitchGdnMemberRole: add param TaskTimeout.


2025-01-09 Version: 2.2.1
- Generated python 2020-02-02 for polardbx.

2025-01-08 Version: 2.2.0
- Support API DescribeGdnInstances.
- Support API SwitchGdnMemberRole.


2025-01-02 Version: 2.1.0
- Support API DescribeSlowLogRecords.


2024-12-13 Version: 2.0.2
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstances: update response param.


2024-12-12 Version: 2.0.1
- Update API ModifyDBInstanceClass: add param DnStorageSpace.


2024-12-04 Version: 2.0.0
- Support API DescribeOpenBackupSet.
- Update API AllocateInstancePublicConnection: delete param AccessKeyId.
- Update API AllocateInstancePublicConnection: delete param AccessKeyId.
- Update API CreateBackup: update response param.
- Update API CreateDBInstance: add param DnStorageSpace.
- Update API CreateDBInstance: add param ExtraParams.
- Update API CreateDBInstance: add param Series.
- Update API DescribeArchiveTableList: add param Action.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackupSetList: update response param.
- Update API DescribeColdDataBasicInfo: add param Action.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstanceTopology: add param MinuteSimple.
- Update API DescribeDBInstanceTopology: update response param.
- Update API DescribeDBInstances: add param DbVersion.
- Update API DescribeDBInstances: update param RegionId.
- Update API DescribeDBInstances: update response param.
- Update API DescribeParameterTemplates: add param EngineVersion.
- Update API DescribeParameterTemplates: update param DBInstanceId.
- Update API DescribeParameters: update response param.
- Update API DescribeScaleOutMigrateTaskList: add param RegionId.
- Update API DescribeScaleOutMigrateTaskList: delete param AccessKeyId.
- Update API DescribeScaleOutMigrateTaskList: delete param AccessKeyId.
- Update API ModifyParameter: add param ParameterGroupId.
- Update API ModifyParameter: update param Parameters.
- Update API ReleaseInstancePublicConnection: delete param AccessKeyId.
- Update API ReleaseInstancePublicConnection: delete param AccessKeyId.
- Update API ReleaseInstancePublicConnection: delete param Action.
- Update API ReleaseInstancePublicConnection: delete param OwnerAccount.
- Update API ReleaseInstancePublicConnection: delete param OwnerId.
- Update API ReleaseInstancePublicConnection: delete param ResourceOwnerAccount.
- Update API ReleaseInstancePublicConnection: delete param ResourceOwnerId.
- Update API UpdateBackupPolicy: update response param.


2024-06-19 Version: 1.0.15
- Update API CreateBackup: update response param.
- Update API CreateDBInstance: add param DnStorageSpace.
- Update API CreateDBInstance: add param Series.
- Update API DescribeArchiveTableList: add param Action.
- Update API DescribeBackupPolicy: update response param.
- Update API DescribeBackupSetList: update response param.
- Update API DescribeColdDataBasicInfo: add param Action.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstanceTopology: update response param.
- Update API DescribeDBInstances: update param RegionId.
- Update API DescribeDBInstances: update response param.
- Update API DescribeScaleOutMigrateTaskList: add param RegionId.
- Update API UpdateBackupPolicy: update response param.


2023-12-21 Version: 1.0.14
- Generated python 2020-02-02 for polardbx.

2023-12-14 Version: 1.0.13
- Generated python 2020-02-02 for polardbx.

2023-11-25 Version: 1.0.12
- Generated python 2020-02-02 for polardbx.

2023-09-01 Version: 1.0.11
- Generated python 2020-02-02 for polardbx.

2022-03-25 Version: 1.0.10
- Fixed some bugs.

2022-03-16 Version: 1.0.9
- Fixed some bugs.

2022-02-08 Version: 1.0.8
- Generated python 2020-02-02 for polardbx.

2021-12-30 Version: 1.0.7
- Fixed some bugs.

2021-12-07 Version: 1.0.6
- Fixed some bugs.

2021-11-18 Version: 1.0.5
- Fixed some bugs.

2021-11-17 Version: 1.0.4
- Fixed some bugs.

2021-11-02 Version: 1.0.3
- Fix some problem.

2021-10-27 Version: 1.0.2
- Fix some problem.

2021-10-12 Version: 1.0.1
- Fix some problem.

2021-03-31 Version: 1.0.0
- Generated python 2020-02-02 for polardbx.

