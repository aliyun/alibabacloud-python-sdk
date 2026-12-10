2026-12-10 Version: 8.2.1
- Update API GetConversationMessages: add response parameters Body.data.executionError.
- Update API ListArtifacts: add request parameters reportPath.
- Update API ListArtifacts: add response parameters Body.data.reportContent.
- Update API ListArtifacts: add response parameters Body.data.sharedSystemTask.


2026-12-07 Version: 8.2.0
- Support API GetDiagnosisCount.
- Support API GetDisasterRecovery.
- Support API GetErrorMsg.
- Support API GetFuxiSensor.
- Support API GetLogviewTableDownloadUrl.
- Support API GetMatrixByParserTypeAndId.
- Support API GetOperationHistory.
- Support API GetSQLJobDiagnosis.
- Support API GetSubStatusHistory.
- Support API GetTaskType.
- Support API ListCrossRegionRepTables.
- Support API ListDisasterRecoveries.
- Support API ListDisasterRecoveryAz.
- Support API ListDisasterRecoveryPartitions.
- Support API ListDisasterRecoveryTables.
- Support API ListProjectDrProgress.
- Support API MessageInfo.
- Support API SaveLogview.
- Support API TriggerSQLJobDiagnosis.
- Update API GetProject: add response parameters Body.data.ipWhiteList.pvlIdList.


2026-12-04 Version: 8.1.0
- Support API AddImage.
- Support API AddMyFocusResource.
- Support API AddTenantUsers.
- Support API ApplyAutoCluster.
- Support API CheckRamRole.
- Support API CheckTunnelAdditional.
- Support API CreateCrossRegionReplication.
- Support API CreateDisasterRecovery.
- Support API CreateLivyServer.
- Support API CreateMaterializedView.
- Support API CreateNetworkLink.
- Support API CreateQuotaRoutingRule.
- Support API CreateSchema.
- Support API CreateSparkSession.
- Support API CreateTenantRole.
- Support API DeleteCrossRegionReplication.
- Support API DeleteDisasterRecovery.
- Support API DeleteLivyServer.
- Support API DeleteMaterializedView.
- Support API DeleteSchema.
- Support API DescribeRegions.
- Support API ExistLxResources.
- Support API GetAclAuthInfo.
- Support API GetAutoClusterEstimatedUtility.
- Support API GetAutoClusterEstimatedUtilityByProject.
- Support API GetAutoClusterInfo.
- Support API GetAutoClusterSuggestion.
- Support API GetAutoClusterUtility.
- Support API GetAutoClusterUtilityByProject.
- Support API GetAutoMvDetail.
- Support API GetAutoMvUtility.
- Support API GetAutoMvUtilityByProject.
- Support API GetAutoMvUtilityTrend.
- Support API GetAutoMvUtilityTrendByProject.
- Support API GetCrossRegionReplicationTrends.
- Support API GetEcsQuotaUsage.
- Support API GetEffectivePlan.
- Support API GetExistUserResourceRegion.
- Support API GetFunctionInfo.
- Support API GetIfSupportMultiAz.
- Support API GetImage.
- Support API GetJobAnalyzeQuotaDistribution.
- Support API GetJobAnalyzeQuotaUsage.
- Support API GetJobCount.
- Support API GetJobLogView.
- Support API GetJobSummaryByPreCompute.
- Support API GetLivyServer.
- Support API GetMaterializedView.
- Support API GetMaterializedViewsUtility.
- Support API GetMaterializedViewsUtilityByProject.
- Support API GetMetric.
- Support API GetMvRecommendation.
- Support API GetMvRecommendationsUtility.
- Support API GetMvRecommendationsUtilityByProject.
- Support API GetNetworkLink.
- Support API GetPeriodicTask.
- Support API GetQuotaRoutingRule.
- Support API GetResourceInfo.
- Support API GetSparkSession.
- Support API GetStorageSuggestion.
- Support API GetStorageSuggestionByProject.
- Support API GetStorageSuggestionDownloadUrl.
- Support API GetStorageSuggestionEstimateInfo.
- Support API GetStorageSuggestionEstimateSummary.
- Support API GetStorageSuggestionSummary.
- Support API GetStorageSuggestionSummaryByProject.
- Support API GetTenant.
- Support API GetTenantRolePolicy.
- Support API GetTenantSetting.
- Support API GetTenantUser.
- Support API GetUserInfoByProject.
- Support API ListAllTenantRoles.
- Support API ListAutoClusterInfo.
- Support API ListAutoClusterInfoByProject.
- Support API ListAutoClusterJobInfo.
- Support API ListAutoClusterSuggestion.
- Support API ListAutoClusterSuggestionByProject.
- Support API ListAutoClusterSuggestionJobInfo.
- Support API ListAutoMv.
- Support API ListAutoMvByProject.
- Support API ListAutoMvProjects.
- Support API ListAvailableReplicationRegions.
- Support API ListCrossRegionReplications.
- Support API ListEndpointByRegion.
- Support API ListImages.
- Support API ListLivyServer.
- Support API ListMaterializedViewJobInfo.
- Support API ListMaterializedViews.
- Support API ListMvRecommendationJobInfo.
- Support API ListMvRecommendations.
- Support API ListMvRecommendationsByProject.
- Support API ListMyFocusResource.
- Support API ListNetworkLinks.
- Support API ListOutboundInternetAddress.
- Support API ListPeriodicTaskJobs.
- Support API ListPeriodicTasks.
- Support API ListProjectMvRecommendations.
- Support API ListQuotaRoutingRules.
- Support API ListResourcePackage.
- Support API ListSchemas.
- Support API ListSimilarJobInfos.
- Support API ListTablePartitions.
- Support API ListTagResources.
- Support API ListTenantObjectBindingsByAsync.
- Support API ListTenantUsers.
- Support API ListTopJobInfo.
- Support API ListUserResource.
- Support API ListUsersInfoByProject.
- Support API ListVswZonesByRegion.
- Support API LivyProxy.
- Support API OperateOdpsCatalog.
- Support API PageQueryProjectUserInfo.
- Support API PreviewTable.
- Support API QueryParentTunnelMetric.
- Support API RefreshSubUsers.
- Support API RemoveImage.
- Support API RemoveMyFocusResource.
- Support API RemoveNetworkLink.
- Support API RemoveQuotaRoutingRule.
- Support API RemoveTenantRole.
- Support API RemoveTenantUsers.
- Support API SetTableStorageTier.
- Support API SwitchCrossRegionReplication.
- Support API TagResources.
- Support API UntagResources.
- Support API UpdateAutoMvProject.
- Support API UpdateComputePayAsYouGoQuota.
- Support API UpdateLivyServer.
- Support API UpdateOutboundInternetAddress.
- Support API UpdateProjectSecurity.
- Support API UpdateProjectStatus.
- Support API UpdateProjectTrustedProjects.
- Support API UpdateQuotaRoutingRule.
- Support API UpdateTenantRolePolicy.
- Support API UpdateTenantRolesToUser.
- Support API UpdateTenantSetting.
- Support API UpdateTenantUserRoles.
- Update API ChatSse: add request parameters workflowRequest.
- Update API GetConversationMessages: add response parameters Body.data.messages.$.workflowResult.
- Update API GetConversationMessages: add response parameters Body.data.messages.$.workflowResultVersion.
- Update API GetConversationMessages: add response parameters Body.data.messages.$.commandSelection.workflowDraft.
- Update API GetConversationMessages: add response parameters Body.data.messages.$.commandSelection.workflowExecution.


2026-12-03 Version: 8.0.0
- Support API CancelAgentChat.
- Support API ChatSse.
- Support API GetConversationMessages.
- Support API GetMmsNetworkBandwidth.
- Support API GetProgress.
- Support API GetSpeed.
- Support API ListArtifacts.
- Support API ListConversations.
- Support API QueryDataAnalysisGraph.
- Support API RespondAgentAction.
- Delete API ListTunnelQuotaTimer.
- Delete API UpdateTunnelQuotaTimer.
- Update API GetComputeQuotaPlan: add response parameters Body.data.quota.parameter.autoScaleCPULimit.
- Update API GetComputeQuotaPlan: add response parameters Body.data.quota.subQuotaInfoList.$.parameter.autoScaleCPULimit.
- Update API ListComputeQuotaPlan: add response parameters Body.data.planList.$.quota.parameter.autoScaleCPULimit.
- Update API ListComputeQuotaPlan: add response parameters Body.data.planList.$.quota.subQuotaInfoList.$.parameter.autoScaleCPULimit.
- Update API UpdateComputeQuotaPlan: add request parameters body.quota.parameter.autoScaleCPULimit.
- Update API UpdateComputeQuotaPlan: add request parameters body.quota.subQuotaInfoList.$.parameter.autoScaleCPULimit.


2026-10-13 Version: 7.2.0
- Support API GetLogviewDownloadUrl.


2026-10-13 Version: 7.1.4
- Generated python 2022-01-04 for MaxCompute.

2026-09-20 Version: 7.1.3
- Update API GetProject: add response parameters Body.data.securityProperties.enableNamespacePrivilege.


2026-09-18 Version: 7.1.2
- Update API UpdateMmsTimer: add request parameters body.tableBlackList.
- Update API UpdateMmsTimer: add request parameters body.tableWhiteList.


2026-05-29 Version: 7.1.0
- Support API DeleteRole.


2026-05-27 Version: 7.0.1
- Generated python 2022-01-04 for MaxCompute.

2026-05-27 Version: 7.0.0
- Support API ListComputeMetricsBySignature.
- Support API ListInstances.
- Support API ListMmsTimers.
- Support API RetryMmsTask.
- Support API SumBills.
- Support API SumBillsByDate.
- Support API SumComputeMetricsByRecord.
- Support API SumComputeMetricsByUsage.
- Support API SumDailyBillsByItem.
- Support API SumStorageMetricsByType.
- Support API TriggerMmsTimer.
- Support API UpdateMmsDb.
- Support API UpdateMmsTable.
- Support API UpdateMmsTables.
- Support API UpdateMmsTimer.
- Update API ListComputeMetricsByInstance: delete request parameters body.region.
- Update API ListComputeMetricsByInstance: delete response parameters Body.errorCode.
- Update API ListComputeMetricsByInstance: delete response parameters Body.errorMsg.
- Update API QueryTunnelMetricDetail: add request parameters body.codeList.
- Update API SumStorageMetricsByDate: delete request parameters body.region.
- Update API SumStorageMetricsByDate: delete request parameters body.userId.
- Update API SumStorageMetricsByDate: delete response parameters Body.errorCode.
- Update API SumStorageMetricsByDate: delete response parameters Body.errorMsg.


2026-04-08 Version: 6.1.0
- Support API CreateMmsTimer.
- Support API DeleteMmsTimer.
- Support API GetMmsTimer.
- Support API ListMmsDataSourceConfigItems.
- Support API ListMmsTimerLogs.


2026-03-31 Version: 6.0.1
- Update API ListMmsDataSources: add response parameters Body.data.objectList.$.scanErrMsg.
- Update API ListMmsDataSources: add response parameters Body.data.objectList.$.scanStatus.


2026-03-18 Version: 6.0.0
- Support API CreateQuota.
- Update API CreateMmsFetchMetadataJob: add request parameters body.
- Update API CreateMmsFetchMetadataJob: add request The number of query or body parameters has changed from zero to many.
- Update API GetMmsDataSource: add response parameters Body.data.config.$.subItems.
- Update API QueryQuotaMetric: add request parameters body.subMetric.


2025-11-25 Version: 5.2.1
- Update API ListJobInfos: add request parameters body.extNodeNameList.
- Update API ListJobInfos: add request parameters body.taskNameList.
- Update API ListJobInfos: add response parameters Body.data.jobInfoList.$.extNodeName.
- Update API ListJobInfos: add response parameters Body.data.jobInfoList.$.extPlatformId.
- Update API ListJobInfos: add response parameters Body.data.jobInfoList.$.taskName.
- Update API ListJobSnapshotInfos: add response parameters Body.data.jobInfoList.$.extPlatformId.


2025-11-24 Version: 5.2.0
- Support API UpdateProjectModelTier.


2025-11-06 Version: 5.1.0
- Support API DeleteProject.


2025-10-31 Version: 5.0.2
- Update API GetProject: add request parameters withQuotaProductType.
- Update API GetProject: add request parameters withStorageTierInfo.
- Update API ListMmsJobs: add request parameters timerId.


2025-10-27 Version: 5.0.1
- Update API ListQuotas: add response parameters Body.data.quotaInfoList.$.subQuotaInfoList.$.parameter.autoScaleCPULimit.
- Update API ListQuotas: add response parameters Body.data.quotaInfoList.$.subQuotaInfoList.$.parameter.maxGu.
- Update API ListQuotas: add response parameters Body.data.quotaInfoList.$.subQuotaInfoList.$.parameter.minGu.
- Update API ListQuotas: add response parameters Body.quotaInfoList.$.subQuotaInfoList.$.parameter.autoScaleCPULimit.


2025-10-24 Version: 5.0.0
- Support API QueryQuotaMetric.
- Update API CreateMmsJob: add request parameters body.enableDataMigration.
- Update API CreateMmsJob: add request parameters body.enableSchemaMigration.
- Update API GetMmsDataSource: add response parameters Body.data.dstProject.
- Update API GetMmsDataSource: add response parameters Body.data.dstProjects.
- Update API GetMmsDb: add response parameters Body.data.dstName.
- Update API GetMmsDb: add response parameters Body.data.dstProjectName.
- Update API GetMmsPartition: add response parameters Body.data.dbId.
- Update API GetMmsPartition: add response parameters Body.data.dstProjectName.
- Update API GetMmsPartition: add response parameters Body.data.dstSchemaName.
- Update API GetMmsPartition: add response parameters Body.data.dstTableName.
- Update API GetMmsPartition: add response parameters Body.data.dstValue.
- Update API GetMmsPartition: delete response parameters Body.data.DbId.
- Update API GetMmsTable: add response parameters Body.data.dstName.
- Update API GetMmsTable: add response parameters Body.data.dstProjectName.
- Update API GetMmsTable: add response parameters Body.data.dstSchemaName.
- Update API ListMmsDataSources: add response parameters Body.data.objectList.$.dstProject.
- Update API ListMmsDataSources: add response parameters Body.data.objectList.$.dstProjects.
- Update API ListMmsDbs: add response parameters Body.data.objectList.$.dstName.
- Update API ListMmsDbs: add response parameters Body.data.objectList.$.dstProjectName.
- Update API ListMmsPartitions: add request parameters tableId.
- Update API ListMmsPartitions: add response parameters Body.data.objectList.$.dbId.
- Update API ListMmsPartitions: add response parameters Body.data.objectList.$.dstProjectName.
- Update API ListMmsPartitions: add response parameters Body.data.objectList.$.dstSchemaName.
- Update API ListMmsPartitions: add response parameters Body.data.objectList.$.dstTableName.
- Update API ListMmsPartitions: add response parameters Body.data.objectList.$.dstValue.
- Update API ListMmsPartitions: delete response parameters Body.data.objectList.$.DbId.
- Update API ListMmsTables: add request parameters dstName.
- Update API ListMmsTables: add request parameters dstProjectName.
- Update API ListMmsTables: add request parameters dstSchemaName.
- Update API ListMmsTables: add response parameters Body.data.objectList.$.dstName.
- Update API ListMmsTables: add response parameters Body.data.objectList.$.dstProjectName.
- Update API ListMmsTables: add response parameters Body.data.objectList.$.dstSchemaName.
- Update API ListQuotas: add response parameters Body.data.quotaInfoList.$.subQuotaInfoList.$.parameter.adhocSlot.
- Update API ListQuotas: add response parameters Body.data.quotaInfoList.$.subQuotaInfoList.$.parameter.slotNum.
- Update API ListQuotas: add response parameters Body.quotaInfoList.$.subQuotaInfoList.$.parameter.adhocSlot.
- Update API ListQuotas: add response parameters Body.quotaInfoList.$.subQuotaInfoList.$.parameter.maxGu.
- Update API ListQuotas: add response parameters Body.quotaInfoList.$.subQuotaInfoList.$.parameter.minGu.
- Update API ListQuotas: add response parameters Body.quotaInfoList.$.subQuotaInfoList.$.parameter.slotNum.


2025-08-05 Version: 4.4.0
- Support API SumStorageMetricsByDate.
- Update API GetProject: add response parameters Body.data.properties.externalProjectProperties.externalCatalogId.
- Update API GetProject: add response parameters Body.data.properties.externalProjectProperties.foreignServerName.
- Update API GetProject: add response parameters Body.data.properties.externalProjectProperties.foreignServerType.
- Update API GetProject: add response parameters Body.data.properties.externalProjectProperties.tableFormat.
- Update API GetProject: add response parameters Body.data.properties.externalProjectProperties.warehouse.


2025-07-11 Version: 4.3.0
- Support API GetStorageAmountSummary.
- Support API GetStorageSizeSummary.
- Support API GetStorageSummaryCompared.
- Support API ListStorageProjectsInfo.
- Support API QueryStorageMetric.
- Support API UpdateUsersToRole.


2025-05-30 Version: 4.2.1
- Generated python 2022-01-04 for MaxCompute.

2025-04-23 Version: 4.2.0
- Support API QueryTunnelMetric.
- Support API QueryTunnelMetricDetail.


2025-03-25 Version: 4.1.1
- Update API UpdateProjectBasicMeta: update param body.


2025-03-10 Version: 4.1.0
- Support API GetJobInfo.
- Support API ListComputeMetricsByInstance.
- Support API ListJobMetric.
- Support API ListJobSnapshotInfos.
- Update API CreateMmsJob: update param body.
- Update API GetMmsJob: update response param.
- Update API GetProject: update response param.
- Update API ListComputeQuotaPlan: update response param.
- Update API ListJobInfos: update response param.
- Update API ListMmsJobs: update response param.
- Update API UpdateComputeQuotaSchedule: add param scheduleTimezone.
- Update API UpdateComputeQuotaSchedule: update param body.
- Update API UpdateTunnelQuotaTimer: add param timezone.
- Update API UpdateTunnelQuotaTimer: update param body.


2025-02-18 Version: 4.0.0
- Support API ListComputeMetricsByInstance.
- Support API ListJobMetric.
- Support API ListJobSnapshotInfos.
- Update API CreateMmsJob: update param body.
- Update API GetMmsJob: update response param.
- Update API ListComputeQuotaPlan: update response param.
- Update API ListMmsJobs: update response param.
- Update API UpdateComputeQuotaSchedule: add param scheduleTimezone.
- Update API UpdateComputeQuotaSchedule: update param body.
- Update API UpdateTunnelQuotaTimer: add param timezone.
- Update API UpdateTunnelQuotaTimer: update param body.


2025-01-02 Version: 3.1.0
- Support API ApplyComputeQuotaPlan.
- Support API CreateComputeQuotaPlan.
- Support API DeleteComputeQuotaPlan.
- Support API GetComputeEffectivePlan.
- Support API GetComputeQuotaPlan.
- Support API GetComputeQuotaSchedule.
- Support API ListComputeQuotaPlan.
- Support API UpdateComputeQuotaPlan.
- Support API UpdateComputeQuotaSchedule.
- Support API UpdateComputeSubQuota.


2024-12-23 Version: 3.0.0
- Support API CreateMmsDataSource.
- Support API CreateMmsFetchMetadataJob.
- Support API CreateMmsJob.
- Support API DeleteMmsDataSource.
- Support API DeleteMmsJob.
- Support API GetMmsAsyncTask.
- Support API GetMmsDataSource.
- Support API GetMmsDb.
- Support API GetMmsFetchMetadataJob.
- Support API GetMmsJob.
- Support API GetMmsPartition.
- Support API GetMmsTable.
- Support API GetMmsTask.
- Support API GetQuotaUsage.
- Support API ListMmsDataSources.
- Support API ListMmsDbs.
- Support API ListMmsJobs.
- Support API ListMmsPartitions.
- Support API ListMmsTables.
- Support API ListMmsTaskLogs.
- Support API ListMmsTasks.
- Support API ListStoragePartitionsInfo.
- Support API ListStorageTablesInfo.
- Support API ListTunnelQuotaTimer.
- Support API QueryQuota.
- Support API RetryMmsJob.
- Support API StartMmsJob.
- Support API StopMmsJob.
- Support API UpdateMmsDataSource.
- Support API UpdateProjectBasicMeta.
- Support API UpdateProjectDefaultQuota.
- Support API UpdateTunnelQuotaTimer.
- Delete API CreateQuotaSchedule.
- Delete API UpdateQuota.
- Update API GetProject: update response param.
- Update API GetRoleAclOnObject: update response param.
- Update API GetTableInfo: update response param.
- Update API ListJobInfos: add param body.
- Update API ListJobInfos: update param body.
- Update API ListJobInfos: update response param.
- Update API ListProjects: update response param.
- Update API ListTables: update response param.


2024-06-24 Version: 2.3.1
- Update API GetProject: update response param.


2024-04-17 Version: 2.3.0
- Support API GetTableInfo.
- Update API GetProject: update response param.


2024-02-28 Version: 2.2.0
- Support API GetTableInfo.


2024-02-28 Version: 2.2.0
- Support API GetTableInfo.


2024-01-08 Version: 2.1.1
- Generated python 2022-01-04 for MaxCompute.

2023-12-11 Version: 2.1.0
- Generated python 2022-01-04 for MaxCompute.

2023-12-10 Version: 2.0.4
- Generated python 2022-01-04 for MaxCompute.

2023-11-16 Version: 2.0.3
- Generated python 2022-01-04 for MaxCompute.

2023-11-14 Version: 2.0.2
- Generated python 2022-01-04 for MaxCompute.

2023-10-24 Version: 2.0.1
- Generated python 2022-01-04 for MaxCompute.

2023-10-10 Version: 2.0.0
- Generated python 2022-01-04 for MaxCompute.

2023-04-20 Version: 1.1.0
- Supported Project API.
- Supported Quota API.
- Supported Tenant API.

2022-05-10 Version: 1.0.0
- Add Quotas API.

