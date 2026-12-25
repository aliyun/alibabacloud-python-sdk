2026-12-25 Version: 4.0.0
- Support API AssetAnswerSSE.
- Support API AsyncExportInventoryAsset.
- Support API AsyncExportInventoryKnowledge.
- Support API ClearCategoryMountedTables.
- Support API CloneStandardGroup.
- Support API CreateForecastAgent.
- Support API CreateWorkFlowNode.
- Support API CreateWorkFlowTemplate.
- Support API DescribeForecastAgent.
- Support API DescribeInventoryFileUploadSignature.
- Support API EditTableAssetInfo.
- Support API ExportInventoryAsset.
- Support API ExportInventoryKnowledge.
- Support API GetForecastAgentInstance.
- Support API GetInventoryExportTaskStatus.
- Support API GetMetaAgentTrialPurchaseStatus.
- Support API ListAssetCategories.
- Support API ListCategoryMountedTables.
- Support API MountTableToCategory.
- Support API SearchTenantTableKnowledge.
- Support API SetForecastAgentInstance.
- Support API TagMetaAsset.
- Support API TestInstanceConnection.
- Support API UpdateOnlineDDLParams.
- Support API UpdateWorkFlowNode.
- Support API UpdateWorkFlowTemplate.
- Delete API ChatWithDesensitize.
- Delete API ChatWithDesensitizeSSE.
- Update API AddInstance: add request parameters LoginType.
- Update API CreateDifyInstance: add request parameters DbManageType.
- Update API CreateDifyInstance: add request parameters DbResourceQuota.
- Update API CreateDifyInstance: add response parameters Body.Data.DbManageType.
- Update API CreateDifyInstance: add response parameters Body.Data.DbResourceQuota.
- Update API CreateOrder: add request parameters ParentId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.BackupVSwitchId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DbManageType.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DbResourceId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DbResourceName.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DbResourceSpec.
- Update API DescribeDifyAttribute: add response parameters Body.Root.Edition.
- Update API DescribeDifyAttribute: add response parameters Body.Root.KvStoreResourceId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.KvStoreResourceName.
- Update API DescribeDifyAttribute: add response parameters Body.Root.KvStoreResourceSpec.
- Update API DescribeDifyAttribute: add response parameters Body.Root.MajorVersion.
- Update API DescribeDifyAttribute: add response parameters Body.Root.VectordbResourceId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.VectordbResourceName.
- Update API DescribeDifyAttribute: add response parameters Body.Root.VectordbResourceSpec.
- Update API ListInstances: add request parameters SellTrust.
- Update API ListInstances: add response parameters Body.InstanceList.$.UseSsl.


2026-05-26 Version: 3.0.0
- Support API ListInventoryJobs.
- Support API SearchInventoryAsset.
- Update API CreateWorkspace: add request parameters WorkspaceRegion.
- Update API CreateWorkspace: delete request parameters RegionId.


2026-05-06 Version: 2.8.0
- Support API GetTableKnowledgeDetails.


2026-04-30 Version: 2.7.0
- Support API GetTableColumnList.
- Support API GetTableInstructions.
- Support API SearchTableAssetKnowledge.


2026-04-23 Version: 2.6.0
- Support API CheckInventoryJob.
- Support API ConfirmInventoryKnowledge.
- Support API CreateInventoryJob.
- Support API SearchInventoryKnowledge.


2026-04-20 Version: 2.5.0
- Support API AddWorkspaceUser.
- Support API ListWorkspaceUsers.
- Support API RemoveWorkspaceUser.
- Support API SearchWorkspaceRoles.
- Support API UpdateWorkspaceUser.


2026-04-16 Version: 2.4.2
- Update API ChatWithDesensitizeSSE: add request parameters ToolChoice.
- Update API ChatWithDesensitizeSSE: add request parameters Tools.


2026-04-16 Version: 2.4.2
- Update API ChatWithDesensitizeSSE: add request parameters ToolChoice.
- Update API ChatWithDesensitizeSSE: add request parameters Tools.


2026-04-08 Version: 2.4.1
- Update API ListDBTaskSQLJobDetail: add response parameters Body.DBTaskSQLJobDetailList.$.SqlId.


2026-03-27 Version: 2.4.0
- Support API SearchTableKnowledge.


2026-03-27 Version: 2.4.0
- Support API SearchTableKnowledge.


2026-03-23 Version: 2.3.0
- Support API ListTagMetaAsset.


2026-03-19 Version: 2.2.1
- Update API GetAIOrderApprovalCommentSSE: add response parameters Body.Output.


2026-03-19 Version: 2.2.1
- Update API GetAIOrderApprovalCommentSSE: add response parameters Body.Output.


2026-03-19 Version: 2.2.0
- Support API GetAIOrderApprovalCommentSSE.
- Update API CreateDifyInstance: add request parameters DifyInstanceName.
- Update API CreateDifyInstance: add request parameters Tag.
- Update API CreateDifyInstance: add response parameters Body.Data.DifyInstanceId.
- Update API CreateDifyInstance: add response parameters Body.Data.DifyInstanceName.
- Update API DescribeDifyAttribute: add response parameters Body.Tags.
- Update API DescribeDifyAttribute: add response parameters Body.Root.AppType.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DifyInstanceId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.DifyInstanceName.
- Update API DescribeDifyAttribute: add response parameters Body.Root.RegionId.
- Update API ListDifyInstances: add response parameters Body.Tags.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.DifyInstanceId.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.DifyInstanceName.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.RegionId.


2026-02-06 Version: 2.1.6
- Update API ListDatabases: add request parameters SearchKey.


2026-02-06 Version: 2.1.6
- Update API ListDatabases: add request parameters SearchKey.


2026-01-22 Version: 2.1.5
- Update API AddInstance: add request parameters RoleArn.
- Update API CreateDifyInstance: add request parameters AutoRenew.


2026-01-10 Version: 2.1.4
- Update API CreateOrder: add request parameters RealLoginUserUid.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.Description.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.RegionCode.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.Status.


2025-12-25 Version: 2.1.3
- Update API ChatWithDesensitizeSSE: add request parameters Parameters.


2025-12-03 Version: 2.1.2
- Update API CreateMetaCategory: add request parameters Description.
- Update API CreateMetaCategory: add request parameters OwnerIds.
- Update API CreateMetaCategory: add request parameters Remark.
- Update API UpdateMetaCategory: add request parameters Description.
- Update API UpdateMetaCategory: add request parameters OwnerIds.
- Update API UpdateMetaCategory: add request parameters Remark.


2025-12-02 Version: 2.1.1
- Update API ChatWithDesensitizeSSE: add request parameters Dimensions.
- Update API ChatWithDesensitizeSSE: add request parameters Input.
- Update API CreateDifyInstance: add request parameters OnlyIntranet.


2025-11-27 Version: 2.1.0
- Support API ChatWithDesensitizeSSE.


2025-11-27 Version: 2.0.0
- Support API CheckBatchTableAccessPermission.
- Update API ChatWithDesensitize: add request parameters AudioJson.
- Update API ChatWithDesensitize: add request parameters EnableCodeInterpreter.
- Update API ChatWithDesensitize: add request parameters EnableSearch.
- Update API ChatWithDesensitize: add request parameters Logprobs.
- Update API ChatWithDesensitize: add request parameters ModalitiesList.
- Update API ChatWithDesensitize: add request parameters SearchOptions.
- Update API ChatWithDesensitize: add request parameters VlHighResolutionImages.
- Update API ChatWithDesensitize: add request parameters XDashScopeDataInspection.
- Update API ChatWithDesensitize: add response parameters Body.Data.Message.
- Update API ChatWithDesensitize: add response parameters Body.Data.StatusCode.
- Update API ChatWithDesensitize: add response parameters Body.Data.Type.
- Update API ChatWithDesensitize: add response parameters Body.Data.Choices.$.Logprobs.
- Update API ChatWithDesensitize: add response parameters Body.Data.Usage.CompletionTokensDetails.
- Update API ChatWithDesensitize: add response parameters Body.Data.Usage.PromptTokensDetails.
- Update API ChatWithDesensitize: update request parameters Messages.$' type has changed.
- Update API ChatWithDesensitize: update request parameters Messages.$' parseType has changed.
- Update API ChatWithDesensitize: update request parameters PresencePenalty' type has changed.
- Update API ChatWithDesensitize: update request parameters PresencePenalty' format has changed.
- Update API ChatWithDesensitize: update request parameters Temperature' type has changed.
- Update API ChatWithDesensitize: update request parameters Temperature' format has changed.
- Update API ChatWithDesensitize: update request parameters TopP' type has changed.
- Update API ChatWithDesensitize: update request parameters TopP' format has changed.


2025-11-23 Version: 1.77.0
- Support API ChatWithDesensitize.
- Support API ListUserOwnedResources.
- Update API DescribeDifyAttribute: add response parameters Body.Root.BillingInstanceId.
- Update API DescribeDifyAttribute: add response parameters Body.Root.ChargeType.
- Update API DescribeDifyAttribute: add response parameters Body.Root.ExpireTime.
- Update API DescribeDifyAttribute: add response parameters Body.Root.StorageType.


2025-09-26 Version: 1.76.1
- Update API GetPermApplyOrderDetail: add response parameters Body.PermApplyOrderDetail.Resources.$.RowInfo.
- Update API GetPermApplyOrderDetail: add response parameters Body.PermApplyOrderDetail.Resources.$.RowValueInfo.


2025-09-19 Version: 1.76.0
- Support API AnswerSqlSyntaxByMetaAgent.
- Support API FixSqlByMetaAgent.
- Support API OptimizeSqlByMetaAgent.
- Update API CreateDifyInstance: add response parameters Body.Data.AppUuid.
- Update API CreateDifyInstance: add response parameters Body.Data.InstanceName.
- Update API DescribeDifyEditions: add response parameters Body.Data.OpenCommunity.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.InstanceName.


2025-08-08 Version: 1.75.0
- Support API CreateWorkspace.
- Support API DeleteWorkspace.
- Support API GetWorkspace.
- Support API ListWorkspaces.
- Support API UpdateWorkspace.
- Update API ExecuteScript: add request parameters RealLoginUserUid.
- Update API GenerateSqlFromNL: add request parameters RealLoginUserUid.
- Update API GetDatabase: add request parameters RealLoginUserUid.
- Update API GetInstance: add request parameters RealLoginUserUid.
- Update API GetMetaTableDetailInfo: add request parameters RealLoginUserUid.
- Update API ListInstances: add request parameters RealLoginUserUid.
- Update API ListTables: add request parameters RealLoginUserUid.
- Update API SearchDatabase: add request parameters RealLoginUserUid.
- Update API SimplyAddInstance: add request parameters RealLoginUserUid.


2025-07-17 Version: 1.74.1
- Update API GenerateSqlFromNL: add request parameters TableNames.


2025-07-17 Version: 1.74.0
- Support API AddTableToCategory.
- Support API CreateMetaCategory.
- Support API DeleteMetaCategory.
- Support API DescribeDifyEditions.
- Support API GenMetaKnowledgeAsset.
- Support API ListMetaCategory.
- Support API ListTablesInCategory.
- Support API RemoveTableFromCategory.
- Support API UpdateMetaCategory.
- Update API CreateDifyInstance: add request parameters BackupVSwitchId.
- Update API CreateDifyInstance: add request parameters Edition.
- Update API CreateDifyInstance: add request parameters EnableExtraEndpoint.
- Update API CreateDifyInstance: add request parameters MajorVersion.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.CreatedTime.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.Edition.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.EnterpriseInternetUrl.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.EnterpriseIntranetUrl.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.InternetUrl.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.IntranetUrl.
- Update API ListDifyInstances: add response parameters Body.Root.Data.$.MajorVersion.
- Update API ListInstances: add request parameters Region.


2025-06-18 Version: 1.73.1
- Update API GetInstance: add response parameters Body.Instance.SellTrust.
- Update API ListInstances: add response parameters Body.InstanceList.$.SellTrust.
- Update API RegisterInstance: add request parameters ResourceGroup.


2025-06-11 Version: 1.73.0
- Support API EditMetaKnowledgeAsset.
- Support API GetTableKnowledgeInfo.
- Support API ListTableColumns.


2025-05-22 Version: 1.72.1
- Update API CreateDataImportOrder: add request parameters RealLoginUserUid.


2025-05-09 Version: 1.72.0
- Support API SimplyAddInstance.


2025-05-09 Version: 1.71.0
- Support API DescribeDifyAttribute.
- Support API DescribeDifyRegions.
- Support API GenerateSqlFromNL.
- Support API ListDifyInstances.
- Support API RedeployDifyInstance.


2025-03-17 Version: 1.70.2
- Update API CreateDifyInstance: add param NatGatewayOption.
- Update API ListDataLakeCatalog: add param WorkspaceId.


2025-03-13 Version: 1.70.1
- Generated python 2018-11-01 for dms-enterprise.

2025-03-13 Version: 1.70.0
- Support API TryRunTaskFlow.
- Update API BatchCreateDataLakePartitions: add param WorkspaceId.
- Update API BatchDeleteDataLakePartitions: add param WorkspaceId.
- Update API BatchUpdateDataLakePartitions: add param WorkspaceId.
- Update API CreateDataLakeDatabase: add param WorkspaceId.
- Update API CreateDataLakePartition: add param WorkspaceId.
- Update API CreateDataLakeTable: add param WorkspaceId.
- Update API DeleteDataLakeDatabase: add param WorkspaceId.
- Update API DeleteDataLakePartition: add param WorkspaceId.
- Update API DeleteDataLakeTable: add param WorkspaceId.
- Update API GetDataLakeCatalog: add param WorkspaceId.
- Update API GetDataLakeDatabase: add param WorkspaceId.
- Update API GetDataLakePartition: add param WorkspaceId.
- Update API GetDataLakeTable: add param WorkspaceId.
- Update API ListDataLakeCatalog: add param SessionToken.
- Update API ListDataLakeDatabase: add param WorkspaceId.
- Update API ListDataLakeFunction: add param WorkspaceId.
- Update API ListDataLakeFunctionName: add param WorkspaceId.
- Update API ListDataLakePartition: add param WorkspaceId.
- Update API ListDataLakePartitionByFilter: add param WorkspaceId.
- Update API ListDataLakePartitionName: add param WorkspaceId.
- Update API ListDataLakeTable: add param WorkspaceId.
- Update API ListDataLakeTableName: add param WorkspaceId.
- Update API ListDataLakeTablebaseInfo: add param WorkspaceId.
- Update API UpdateDataLakeDatabase: add param WorkspaceId.
- Update API UpdateDataLakePartition: add param WorkspaceId.
- Update API UpdateDataLakeTable: add param WorkspaceId.


2025-02-28 Version: 1.69.1
- Update API UpdateTaskContentV2: add param RegionId.
- Update API UpdateTaskContentV2: update param NodeContent.
- Update API UpdateTaskContentV2: update param NodeId.
- Update API UpdateTaskContentV2: update response param.


2024-12-30 Version: 1.65.0
- Support API BatchCreateDataLakePartitions.
- Support API BatchDeleteDataLakePartitions.
- Support API BatchUpdateDataLakePartitions.
- Support API CreateDataLakeDatabase.
- Support API CreateDataLakePartition.
- Support API CreateDataLakeTable.
- Support API DeleteDataLakeDatabase.
- Support API DeleteDataLakePartition.
- Support API DeleteDataLakeTable.
- Support API GetDataLakePartition.
- Support API ListDataLakePartition.
- Support API ListDataLakePartitionByFilter.
- Support API ListDataLakePartitionName.
- Support API ListDataLakeTable.
- Support API ListDataLakeTableName.
- Support API UpdateDataLakeDatabase.
- Support API UpdateDataLakePartition.
- Support API UpdateDataLakeTable.


2024-12-17 Version: 1.64.1
- Update API SetWorkflowExtraInfo: update param WorkflowInstanceId.


2024-12-11 Version: 1.64.0
- Support API AddAuthorityTemplateItems.
- Support API CreateAbacAuthorization.
- Support API CreateAbacPolicy.
- Support API DeleteAbacAuthorization.
- Support API DeleteAbacPolicy.
- Support API GetAbacPolicy.
- Support API GetDataLakeCatalog.
- Support API GetDataLakeDatabase.
- Support API GetDataLakeTable.
- Support API ListAbacAuthorizations.
- Support API ListAbacPolicies.
- Support API ListAuthorizedDatabasesForUser.
- Support API ListAuthorizedInstancesForUser.
- Support API ListAuthorizedUsersForDatabase.
- Support API ListAuthorizedUsersForInstance.
- Support API ListDataLakeCatalog.
- Support API ListDataLakeDatabase.
- Support API ListDataLakeTablebaseInfo.
- Support API SetWorkflowExtraInfo.
- Support API UpdateAbacPolicy.
- Update API GetApprovalDetail: update response param.


2024-11-27 Version: 1.63.0
- Support API AddAuthorityTemplateItems.
- Support API CreateAbacAuthorization.
- Support API CreateAbacPolicy.
- Support API DeleteAbacAuthorization.
- Support API DeleteAbacPolicy.
- Support API GetAbacPolicy.
- Support API GetDataLakeCatalog.
- Support API GetDataLakeDatabase.
- Support API GetDataLakeTable.
- Support API ListAbacAuthorizations.
- Support API ListAbacPolicies.
- Support API ListAuthorizedDatabasesForUser.
- Support API ListAuthorizedInstancesForUser.
- Support API ListAuthorizedUsersForDatabase.
- Support API ListAuthorizedUsersForInstance.
- Support API ListDataLakeCatalog.
- Support API ListDataLakeDatabase.
- Support API ListDataLakeTablebaseInfo.
- Support API SetWorkflowExtraInfo.
- Support API UpdateAbacPolicy.
- Update API GetApprovalDetail: update response param.


2024-10-17 Version: 1.62.0
- Support API PauseDataExportJob.
- Support API RemoveDataExportJob.
- Support API RestartDataExportJob.
- Support API SuspendDataExportJob.
- Update API GetDataExportOrderDetail: update response param.
- Update API ListUsers: update param Role.
- Update API SearchDatabase: update param PageSize.
- Update API SearchDatabase: update response param.


2024-08-02 Version: 1.61.3
- Generated python 2018-11-01 for dms-enterprise.

2024-07-11 Version: 1.61.2
- Update API ApproveOrder: add param RealLoginUserUid.
- Update API CreateDataCorrectOrder: add param RealLoginUserUid.
- Update API CreateDataExportOrder: add param RealLoginUserUid.
- Update API ExecuteDataCorrect: add param RealLoginUserUid.
- Update API ExecuteDataExport: add param RealLoginUserUid.
- Update API GetDataExportDownloadURL: add param RealLoginUserUid.
- Update API SubmitOrderApproval: add param RealLoginUserUid.


2024-05-13 Version: 1.61.1
- Update API CreateDataArchiveOrder: update param Param.


2024-04-26 Version: 1.61.0
- Support API GetTableDesignProjectFlow.
- Support API GetTableDesignProjectInfo.


2024-04-18 Version: 1.60.1
- Update API ApproveOrder: add param NewApproverList.
- Update API GetDataCorrectOrderDetail: update response param.


2024-04-16 Version: 1.60.0
- Support API ListSensitiveColumnInfo.


2024-03-27 Version: 1.59.1
- Update API AddInstance: add param UseSsl.
- Update API ModifyInstance: add param UseSsl.
- Update API ModifyInstance: update param DatabasePassword.
- Update API ModifyInstance: update param DatabaseUser.
- Update API ModifyInstance: update param DbaId.
- Update API ModifyInstance: update param EnvType.
- Update API ModifyInstance: update param ExportTimeout.
- Update API ModifyInstance: update param Host.
- Update API ModifyInstance: update param InstanceAlias.
- Update API ModifyInstance: update param InstanceSource.
- Update API ModifyInstance: update param InstanceType.
- Update API ModifyInstance: update param NetworkType.
- Update API ModifyInstance: update param Port.
- Update API ModifyInstance: update param QueryTimeout.
- Update API ModifyInstance: update param SafeRule.
- Update API RevokeUserPermission: update param DbId.
- Update API UpdateTaskFlowNameAndDesc: update response param.


2024-01-23 Version: 1.59.0
- Generated python 2018-11-01 for dms-enterprise.

2024-01-19 Version: 1.58.0
- Generated python 2018-11-01 for dms-enterprise.

2023-12-26 Version: 1.57.2
- Generated python 2018-11-01 for dms-enterprise.

2023-12-06 Version: 1.57.1
- Generated python 2018-11-01 for dms-enterprise.

2023-11-07 Version: 1.57.0
- Generated python 2018-11-01 for dms-enterprise.

2023-10-19 Version: 1.56.1
- Generated python 2018-11-01 for dms-enterprise.

2023-10-12 Version: 1.56.0
- Generated python 2018-11-01 for dms-enterprise.

2023-10-11 Version: 1.55.1
- Generated python 2018-11-01 for dms-enterprise.

2023-09-28 Version: 1.55.0
- Generated python 2018-11-01 for dms-enterprise.

2023-09-21 Version: 1.54.0
- Generated python 2018-11-01 for dms-enterprise.

2023-08-24 Version: 1.53.2
- Generated python 2018-11-01 for dms-enterprise.

2023-08-24 Version: 1.53.2
- Generated python 2018-11-01 for dms-enterprise.

2023-08-10 Version: 1.53.1
- Generated python 2018-11-01 for dms-enterprise.

2023-07-12 Version: 1.53.0
- Change API CreateDataArchiveOrder and GetDataArchiveCount to public.

2023-07-06 Version: 1.52.0
- Modify GetDataArchiveOrderDetail API. Add output parameter: TempTableNameMap.

2023-06-30 Version: 1.51.0
- Modify ListTaskFlowsByPage API. Add output parameter: DagOwnerId.
- Modify ReRunTaskFlowInstance, ReSumeTaskFlowInstance: input parameter DagVersion is not required.

2023-05-25 Version: 1.50.0
- Support AnalyzeLineage API.
- Modify ListTaskFlowsByPage API. Add input parameters: DagIdList. Add output parameters: CronSwitch, CronStr, CronParam, TriggerType, CronType, TimeZoneId
- Modify BackFill API. Add output parameters DagInstanceId (same as the existed parameter NodeId).
- Modify ListTaskFlowInstance API. Add Input parameters: StartBizTime、EndBizTime.

2023-05-18 Version: 1.49.0
- Support GetDatabase, GetPhysicalDatabase to return InstanceAlias information.

2023-05-15 Version: 1.48.0
- Support SkipDataCorrectRowCheck API.

2023-04-27 Version: 1.47.0
- Support GetDataExportPreCheckDetail API.
- Modify GetOpLog API.

2023-04-24 Version: 1.46.0
- Supported GetDatabaseExportOrderDetail,CreateDatabaseExportOrder,CreateDataExportOrder API.
- Supported CreateDataTrackOrder,GetDataTrackJobDegree,GetDataTrackJobTableMeta,GetDataTrackOrderDetail,SearchDataTrackResult,DownloadDataTrackResult,QueryDataTrackResultDownloadStatus API.

2023-04-11 Version: 1.45.0
- Supported ListDataImportSQLPreCheckDetail,GetDataImportSQL,ListDataImportSQLType API.

2023-01-13 Version: 1.44.0
- Supported GetProxy, ListProxies to return RegionId information.
- Supported SearchDatabase to return CatalogName information.

2022-12-21 Version: 1.43.0
- Supported GetProxyAccess API.

2022-12-02 Version: 1.42.0
- Supported GetStructSyncOrderDetail OrderId param required.

2022-11-23 Version: 1.41.0
- Supported GetDataCronClearConfig,GetDataCorrectRollbackFile,GetOrderAttachmentFile API.

2022-10-28 Version: 1.40.0
- Support BuyPayAsYouGoOrder, RefundPayAsYouGoOrder, ListEffectiveOrders, ListClassificationTemplates.
- Modify RegisterInstance, UpdateInstance, ListInstances, GetInstance, GetApprovalDetail.

2022-07-27 Version: 1.38.0
- Support ListProxies API to return protocolType, protocolPort and remove mysqlPort.
- Support GetProxy API to return protocolType, protocolPort and remove mysqlPort.

2022-06-08 Version: 1.37.0
- Support GetDataCorrectOrderDetail API to return execMode type.
- Support CreateDataCorrectOrder, CreateFreeLockCorrectOrder API submit with execMode type.


2022-04-21 Version: 1.36.0
- Add API OfflineTaskFlow.

2022-04-15 Version: 1.35.0
- Rename the return of ListTaskFlow API.

2022-04-12 Version: 1.34.0
- Remove redundant input for API ListTaskFlow.

2022-04-06 Version: 1.33.0
- Support output dagName, dagOwnerId for api listTaskFlowAndScenario.
- Change output DbType to DwDbType for api GetLhSpaceByName.

2022-03-31 Version: 1.32.0
- Supported ListTaskFlow, ListTaskFlowInstance, GetTaskInstanceRelation, GetLhSpaceByName, DeleteLakeHouseSpace, DeleteTaskFlow API.

2022-03-24 Version: 1.31.0
- Supported CreateLakeHouseSpace,AddLhMembers,DeleteLhMembers,ListLhTaskFlowAndScenario,ChangeLhDagOwner,ReDeployLhDagVersion API.

2022-03-18 Version: 1.30.0
- Supported CreateStandardGroup, ListStandardGroups API.

2022-03-10 Version: 1.29.0
- Disabled Spark Job API.

2022-01-21 Version: 1.28.0
- Supported RestartDataCorrectSQLJob,PauseDataCorrectSQLJob API.
- Supported ListDataCorrectPreCheckSQL to return tableNames information.

2022-01-07 Version: 1.27.0
- Supported GetSparkJobDetail,GetSparkJobExecutorLogs,KillSparkJob,GetSparkJobDriverLog,GetSparkJobLog,SubmitSparkJob API.

2021-12-20 Version: 1.26.0
- Supported ListLogicDatabases to return Alias information.
- Supported ListDBTaskSQLJobDetail to return sql execute startTime and endTime information.

2021-11-29 Version: 1.25.0
- Supported ListLogicTableRouteConfig, AddLogicTableRouteConfig, DeleteLogicTableRouteConfig API.
- Supported ModifyDataCorrectExecSQL, RetryDataCorrectPreCheck API.
- Supported GetDBTaskSQLJobLog API.
- Supported ListDBTaskSQLJobDetail to return execute log information.

2021-11-18 Version: 1.24.0
- Support ListInstanceLoginAuditLog, ListProxySQLExecAuditLog API.
- Support GetOpLog API to return OpUserId information.

2021-11-04 Version: 1.23.0
- Support ListSQLExecAuditLog API.
- Support ListUsers, GetUser API to return information of Email, Webhook and DingRobot.
- Support GetApprovalDetail API to return information of CreateTime.

2021-10-25 Version: 1.22.0
- Support ListInstances and GetInstance API to return StandardGroup information.
- Support ListUserPermissions, GrantUserPermission, GrantUserPermission to operate instance permission.
- Support ChangeColumnSecLevel API.
- Support CreateLogicDatabase, EditLogicDatabase, DeleteLogicDatabase API.

2021-08-12 Version: 1.21.0
- Support CreateProxy, DeleteProxy, GetProxy, ListProxies, CreateProxyAccess, DeleteProxyAccess, ListProxyAccesses, InspectProxyAccessSecret Safety Protection Management APIs.

2021-07-06 Version: 1.20.0
- Support ListDataCorrectPreCheckDB,ListDataCorrectPreCheckSQL Order API.

2021-06-28 Version: 1.19.0
- Support GetSQLReviewOptimizeDetail,ListSQLReviewOriginSQL Order API.

2021-04-22 Version: 1.17.0
- Support GetPhysicalDatabase API.

2021-04-12 Version: 1.16.0
- Support GetDBTopology API.

2021-03-30 Version: 1.15.1
- Generated python 2018-11-01 for dms-enterprise.

2021-03-30 Version: 1.15.0
- Support ListDDLPublishRecords API.
- Fixed GetMetaTableColumn, GetMetaTableDetailInfo API response param DataLength lack of precision.

2021-03-10 Version: 1.14.0
- Support CreateDataCorrectOrder, CreateDataImportOrder, CreateFreeLockCorrectOrder, CreateDataCronClearOrder API.
- Support GetDataCorrectTaskDetail API.
- Support GetTableTopology API.
- Support CreateOrder API to apply order attachment.

2021-03-01 Version: 1.13.0
- Support TableStructSync Order API.
- Support Upload File API.
- Support GetOwnerApplyOrderDetail, GetPermApplyOrderDetail API.
- Support ListDBTaskSQLJob, ListDBTaskSQLJobDetail API.
- Support GetDataCorrectSQLFile API.

2020-12-30 Version: 1.0.0
- AMP Version Change.

