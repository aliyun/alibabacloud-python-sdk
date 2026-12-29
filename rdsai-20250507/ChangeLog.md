2026-12-29 Version: 3.13.5
- Update API CreateContextDatabaseSyncJob: add request parameters CustomMetadataMapping.
- Update API CreateContextDatabaseSyncJob: add request parameters JobConfig.
- Update API GetContextDatabaseSyncJob: add response parameters Body.Data.CustomMetadataMapping.
- Update API GetContextDatabaseSyncJob: add response parameters Body.Data.JobConfig.
- Update API GetContextDatabaseSyncJob: add response parameters Body.Data.MetadataMapping.
- Update API GetContextDatabaseSyncRun: add response parameters Body.Data.Summary.Nodes.
- Update API ListContextDatabaseSyncJobs: add response parameters Body.Data.Jobs.$.CustomMetadataMapping.
- Update API ListContextDatabaseSyncJobs: add response parameters Body.Data.Jobs.$.JobConfig.
- Update API ListContextDatabaseSyncJobs: add response parameters Body.Data.Jobs.$.MetadataMapping.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.ItemKind.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.NodeItemKey.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.NodeResult.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.WriteState.
- Update API ListContextDatabaseSyncRuns: add response parameters Body.Data.Runs.$.Summary.Nodes.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.Enabled.
- Update API ModifyScheduledTask: add request parameters Enabled.
- Update API UpdateContextDatabaseSyncJob: add request parameters CustomMetadataMapping.
- Update API UpdateContextDatabaseSyncJob: add request parameters JobConfig.


2026-12-24 Version: 3.13.4
- Update API ListAgentUsageConversations: add request parameters UsageTypes.


2026-12-23 Version: 3.13.3
- Update API ListAgentUsageConversations: add request parameters PageNumber.


2026-12-15 Version: 3.13.2
- Update API DescribeAppInstanceAttribute: add response parameters Body.Archived.
- Update API ListAgentUsageConversations: add response parameters Body.Data.TotalCount.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.LinkHop.
- Update API ListContextDatabaseSyncRunItems: add response parameters Body.Data.Items.$.LinkParentProviderDocumentId.


2026-12-08 Version: 3.13.1
- Update API GetContextDatabaseSyncRun: add response parameters Body.Data.Force.
- Update API ListContextDatabaseSyncRuns: add response parameters Body.Data.Runs.$.Force.
- Update API ListContextDatabaseSyncSourceTreeNodes: add request parameters DiscoveryScope.
- Update API ListContextDatabaseSyncSourceTreeNodes: add request parameters PageSize.
- Update API ListContextDatabaseSyncSourceTreeNodes: add request parameters ParentKey.
- Update API ListContextDatabaseSyncSourceTreeNodes: add response parameters Body.Data.$.ChildrenDiscoveredAt.
- Update API ListContextDatabaseSyncSourceTreeNodes: add response parameters Body.Data.$.Expanded.
- Update API StartContextDatabaseSyncRun: add request parameters Force.
- Update API StartContextDatabaseSyncSourceDiscovery: add request parameters DiscoveryScope.
- Update API StartContextDatabaseSyncSourceDiscovery: add request parameters ParentKey.


2026-12-04 Version: 3.13.0
- Generated python 2025-05-07 for RdsAi.

2026-11-25 Version: 3.12.0
- Support API ListLLMGatewayMetrics.


2026-11-25 Version: 3.11.1
- Generated python 2025-05-07 for RdsAi.

2026-11-23 Version: 3.11.0
- Support API GetContextDatabaseCreditUsageSummary.
- Support API GetContextDatabaseCreditUsageSummaryByMember.
- Support API GetContextDatabaseUsage.
- Support API ListContextDatabaseCreditUsageRecords.


2026-11-12 Version: 3.10.4
- Generated python 2025-05-07 for RdsAi.

2026-11-12 Version: 3.10.4
- Generated python 2025-05-07 for RdsAi.

2026-11-11 Version: 3.10.3
- Generated python 2025-05-07 for RdsAi.

2026-11-04 Version: 3.10.1
- Generated python 2025-05-07 for RdsAi.

2026-10-13 Version: 3.10.0
- Support API AddContextDatabaseSyncJobExclusion.
- Support API CancelContextDatabaseSyncDiscovery.
- Support API CancelContextDatabaseSyncRun.
- Support API CreateContextDatabaseSyncConnection.
- Support API CreateContextDatabaseSyncJob.
- Support API CreateContextDatabaseSyncSource.
- Support API DeleteContextDatabaseSyncConnection.
- Support API DeleteContextDatabaseSyncJob.
- Support API DeleteContextDatabaseSyncSource.
- Support API GetContextDatabaseSyncConnection.
- Support API GetContextDatabaseSyncConnectionAuthorization.
- Support API GetContextDatabaseSyncDiscoveryTask.
- Support API GetContextDatabaseSyncJob.
- Support API GetContextDatabaseSyncJobReadiness.
- Support API GetContextDatabaseSyncJobSchedule.
- Support API GetContextDatabaseSyncRun.
- Support API GetContextDatabaseSyncSource.
- Support API GetContextDatabaseSyncSourceSelection.
- Support API ListContextDatabaseSyncConnections.
- Support API ListContextDatabaseSyncJobDocuments.
- Support API ListContextDatabaseSyncJobExclusions.
- Support API ListContextDatabaseSyncJobs.
- Support API ListContextDatabaseSyncPlugins.
- Support API ListContextDatabaseSyncRunItems.
- Support API ListContextDatabaseSyncRunLogs.
- Support API ListContextDatabaseSyncRuns.
- Support API ListContextDatabaseSyncSourceTreeNodes.
- Support API ListContextDatabaseSyncSources.
- Support API RemoveContextDatabaseSyncJobExclusion.
- Support API RetryFailedContextDatabaseSyncRun.
- Support API StartContextDatabaseSyncRun.
- Support API StartContextDatabaseSyncSourceDiscovery.
- Support API UpdateContextDatabaseSyncConnection.
- Support API UpdateContextDatabaseSyncConnectionCredential.
- Support API UpdateContextDatabaseSyncJob.
- Support API UpdateContextDatabaseSyncJobSchedule.
- Support API UpdateContextDatabaseSyncSource.
- Support API UpdateContextDatabaseSyncSourceSelection.
- Support API VerifyContextDatabaseSyncConnection.
- Update API CreateSkill: add request parameters UpdateNote.
- Update API CreateSkill: add response parameters Body.Action.
- Update API CreateSkill: add response parameters Body.BundleHash.
- Update API CreateSkill: add response parameters Body.SkillId.
- Update API CreateSkill: add response parameters Body.VersionId.
- Update API GetSkill: add request parameters Download.
- Update API GetSkill: add request parameters Path.
- Update API GetSkill: add request parameters VersionId.
- Update API GetSkill: add response parameters Body.BundleHash.
- Update API GetSkill: add response parameters Body.BundleSizeBytes.
- Update API GetSkill: add response parameters Body.Capabilities.
- Update API GetSkill: add response parameters Body.DownloadUrl.
- Update API GetSkill: add response parameters Body.ExpiresAt.
- Update API GetSkill: add response parameters Body.File.
- Update API GetSkill: add response parameters Body.Files.
- Update API GetSkill: add response parameters Body.Frontmatter.
- Update API GetSkill: add response parameters Body.SkillId.
- Update API GetSkill: add response parameters Body.SkillMarkdown.
- Update API GetSkill: add response parameters Body.Version.
- Update API GetSkill: add response parameters Body.VersionId.
- Update API GetSkill: add response parameters Body.Visibility.
- Update API GetSkill: add response parameters Body.Versions.$.FileCount.
- Update API GetSkill: add response parameters Body.Versions.$.Source.
- Update API GetSkill: add response parameters Body.Versions.$.UpdateNote.
- Update API ListSkill: add request parameters Query.
- Update API ListSkill: add request parameters Scope.
- Update API ListSkill: add request parameters Sort.
- Update API ListSkill: add request parameters Source.
- Update API ListSkill: add response parameters Body.Data.$.ActiveVersion.
- Update API ListSkill: add response parameters Body.Data.$.Visibility.
- Update API ModifyMessagesFeedbacks: add request parameters WorkspaceId.
- Update API UpdateSkill: add request parameters UpdateNote.
- Update API UpdateSkill: add request parameters UploadId.
- Update API UpdateSkill: add request parameters UploadToken.
- Update API UpdateSkill: add request parameters WorkspaceId.
- Update API UpdateSkill: add response parameters Body.Action.
- Update API UpdateSkill: add response parameters Body.BundleHash.
- Update API UpdateSkill: add response parameters Body.SkillId.
- Update API UpdateSkill: add response parameters Body.VersionId.


2026-09-16 Version: 3.9.3
- Update API ChatMessages: add request parameters Inputs.ResumeCallId.
- Update API ChatMessages: add request parameters Inputs.ToolApprovalMode.
- Update API ChatMessages: add request parameters Inputs.WorkspaceId.
- Update API ChatMessages: add response parameters Body.ApprovalStatus.
- Update API ChatMessages: add response parameters Body.CallId.
- Update API ChatMessages: add response parameters Body.Description.
- Update API ChatMessages: add response parameters Body.RoundId.
- Update API ChatMessages: add response parameters Body.ToolArguments.
- Update API ChatMessages: add response parameters Body.ToolName.
- Update API ChatMessagesTaskStop: add request parameters WorkspaceId.
- Update API CreateSkill: add request parameters UploadId.
- Update API CreateSkill: add request parameters UploadToken.
- Update API CreateSkill: add request parameters WorkspaceId.
- Update API CreateSkill: add response parameters Body.CatalogRevision.
- Update API CreateSkill: add response parameters Body.Skill.
- Update API CreateSkill: add response parameters Body.Version.
- Update API DeleteSkill: add request parameters WorkspaceId.
- Update API DeleteSkill: add response parameters Body.CatalogRevision.
- Update API DeleteSkill: add response parameters Body.Deleted.
- Update API DeleteSkill: add response parameters Body.SkillId.
- Update API GetConversations: add request parameters WorkspaceId.
- Update API GetConversations: add response parameters Body.Data.$.Status.
- Update API GetMessages: add request parameters WorkspaceId.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.ApprovalStatus.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.CallId.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.ConversationId.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.Description.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.MessageId.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.RoundId.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.ToolArguments.
- Update API GetMessages: add response parameters Body.Data.$.Events.$.ToolName.
- Update API GetMessages: add response parameters Body.Data.$.MessageFiles.$.UploadFileId.
- Update API GetSkill: add request parameters WorkspaceId.
- Update API GetSkill: add response parameters Body.ActiveVersionId.
- Update API GetSkill: add response parameters Body.Category.
- Update API GetSkill: add response parameters Body.DisplayName.
- Update API GetSkill: add response parameters Body.Icon.
- Update API GetSkill: add response parameters Body.IsDeleted.
- Update API GetSkill: add response parameters Body.Scope.
- Update API GetSkill: add response parameters Body.Slug.
- Update API GetSkill: add response parameters Body.Versions.
- Update API ListSkill: add request parameters WorkspaceId.
- Update API ListSkill: add response parameters Body.Data.$.ActiveVersionId.
- Update API ListSkill: add response parameters Body.Data.$.Category.
- Update API ListSkill: add response parameters Body.Data.$.DisplayName.
- Update API ListSkill: add response parameters Body.Data.$.Icon.
- Update API ListSkill: add response parameters Body.Data.$.IsDeleted.
- Update API ListSkill: add response parameters Body.Data.$.Scope.
- Update API ListSkill: add response parameters Body.Data.$.Slug.


2026-08-24 Version: 3.9.0
- Support API GetChatModel.
- Update API CreateSandboxTemplate: add request parameters Image.
- Update API CreateSandboxTemplate: add request parameters Tags.
- Update API DescribeSandboxTemplates: add response parameters Body.SandboxTemplates.$.Image.
- Update API DescribeSandboxTemplates: add response parameters Body.SandboxTemplates.$.Tags.
- Update API ModifySandboxTemplate: add request parameters Image.
- Update API ModifySandboxTemplate: add request parameters Tags.


2026-08-20 Version: 3.8.2
- Generated python 2025-05-07 for RdsAi.

2026-08-06 Version: 3.7.0
- Support API DescribeMOTokenUsageSummary.


2026-08-05 Version: 3.6.3
- Update API ChatMessages: add request parameters Inputs.ModelId.


2026-07-31 Version: 3.6.2
- Update API CreateInspectionTask: add request parameters TemplateId.
- Update API CreateScheduledTask: add request parameters TemplateId.
- Update API GetInspectionReport: add response parameters Body.TemplateId.
- Update API GetInspectionReport: add response parameters Body.TemplateName.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.TemplateId.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.TemplateName.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.TemplateId.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.TemplateName.
- Update API ModifyScheduledTask: add request parameters TemplateId.


2026-07-28 Version: 3.6.1
- Update API DescribeInstanceEndpoints: add response parameters Body.InstanceEndpoints.$.Domain.
- Update API DescribeInstanceSSL: add response parameters Body.SSLExpiredTime.
- Update API ModifyInstanceSSL: add response parameters Body.SSLExpiredTime.
- Update API ModifyInstancesSSL: add response parameters Body.SSLExpiredTime.


2026-07-27 Version: 3.6.0
- Support API CreateMOUsageDetailExport.
- Support API DescribeMOUsageDetailExport.
- Support API ResetInstanceKeys.
- Update API DeleteAppInstance: add request parameters DeleteDBInstance.
- Update API DescribeAppInstanceAttribute: add request parameters BranchName.
- Update API DescribeAppInstanceAttribute: add response parameters Body.BranchName.
- Update API DescribeAppInstanceAttribute: add response parameters Body.BranchingEnabled.
- Update API DescribeInstanceAuthInfo: add request parameters BranchName.
- Update API DescribeInstanceAuthInfo: add response parameters Body.BranchName.
- Update API DescribeInstanceEndpoints: add request parameters BranchName.
- Update API DescribeInstanceEndpoints: add response parameters Body.BranchName.
- Update API DescribeInstanceIpWhitelist: add request parameters BranchName.
- Update API DescribeInstanceIpWhitelist: add response parameters Body.BranchName.
- Update API DescribeInstanceIpWhitelist: add response parameters Body.DbIpWhiteListGroups.
- Update API DescribeInstanceRAGConfig: add request parameters BranchName.
- Update API DescribeInstanceRAGConfig: add response parameters Body.BranchName.
- Update API DescribeInstanceSSL: add request parameters BranchName.
- Update API DescribeInstanceSSL: add response parameters Body.BranchName.
- Update API DescribeInstanceStorageConfig: add request parameters BranchName.
- Update API DescribeInstanceStorageConfig: add response parameters Body.BranchName.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.Records.$.CacheTokens.
- Update API DescribeSandboxTemplates: add request parameters BranchName.
- Update API DisableAgentRuntime: add request parameters BranchName.
- Update API DisableAgentRuntime: add response parameters Body.BranchName.
- Update API EnableAgentRuntime: add request parameters BranchName.
- Update API EnableAgentRuntime: add response parameters Body.BranchName.
- Update API GetConversations: add response parameters Body.Data.$.IsRunning.
- Update API GetConversations: add response parameters Body.Data.$.UpdatedAt.
- Update API ModifyAppInstance: add request parameters BranchName.
- Update API ModifyAppInstance: add request parameters DBInstanceName.
- Update API ModifyAppInstance: add request parameters InstanceClass.
- Update API ModifyAppInstance: add response parameters Body.BranchName.
- Update API ModifyInstanceAuthConfig: add request parameters BranchName.
- Update API ModifyInstanceAuthConfig: add response parameters Body.BranchName.
- Update API ModifyInstanceConfig: add request parameters BranchName.
- Update API ModifyInstanceConfig: add response parameters Body.BranchName.
- Update API ModifyInstanceConfig: add response parameters Body.InstanceName.
- Update API ModifyInstanceIpWhitelist: add request parameters BranchName.
- Update API ModifyInstanceIpWhitelist: add response parameters Body.BranchName.
- Update API ModifyInstanceRAGConfig: add request parameters BranchName.
- Update API ModifyInstanceRAGConfig: add response parameters Body.BranchName.
- Update API ModifyInstanceSSL: add request parameters BranchName.
- Update API ModifyInstanceSSL: add response parameters Body.BranchName.
- Update API ModifyInstanceStorageConfig: add request parameters BranchName.
- Update API ModifyInstanceStorageConfig: add response parameters Body.BranchName.
- Update API ResetInstancePassword: add request parameters BranchName.
- Update API ResetInstancePassword: add response parameters Body.BranchName.
- Update API RestartInstance: add request parameters BranchName.
- Update API RestartInstance: add response parameters Body.BranchName.
- Update API StartInstance: add request parameters BranchName.
- Update API StartInstance: add response parameters Body.BranchName.
- Update API StopInstance: add request parameters BranchName.
- Update API StopInstance: add response parameters Body.BranchName.


2026-06-30 Version: 3.5.0
- Support API CreateSandboxTemplate.
- Support API DeleteSandboxTemplate.
- Support API DescribeCommonSandboxTemplates.
- Support API ModifySandboxTemplate.
- Update API ChatMessages: add request parameters Inputs.EnableThinking.
- Update API ChatMessages: add request parameters Inputs.ThinkEffort.
- Update API CreateApiKey: add request parameters DailyTokenQuota.
- Update API CreateApiKey: add response parameters Body.Data.CustomKeyList.$.DailyTokenQuota.
- Update API CreateAppInstance: add request parameters Database.
- Update API DescribeAppInstanceAttribute: add response parameters Body.LoginToken.
- Update API DescribeAppInstanceAttribute: add response parameters Body.RetentionHours.
- Update API DescribeAppInstanceAttribute: add response parameters Body.SqlExtendMoInstanceId.
- Update API DescribeAppInstanceAttribute: add response parameters Body.UploadKey.
- Update API DescribeAppInstanceAttribute: add response parameters Body.UploadKeyList.
- Update API DescribeInstanceAuthInfo: add response parameters Body.ApiKeys.E2bApiKey.
- Update API DescribeMOTokenUsageDetail: add request parameters UsageType.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.UsageType.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.Records.$.ExtraInfo.
- Update API DescribeModelOperator: add response parameters Body.Data.SessionIds.
- Update API DescribeSandboxTemplates: add response parameters Body.SandboxTemplates.$.CreatedBy.
- Update API ListApiKeys: add response parameters Body.Data.DailyTokenQuota.
- Update API ListApiKeys: add response parameters Body.Data.CustomKeyList.$.DailyTokenQuota.
- Update API UpdateApiKeyQuota: add request parameters Keys.$.DailyTokenQuota.
- Update API UpdateApiKeyQuota: add response parameters Body.Data.CustomKeyList.$.DailyTokenQuota.


2026-05-22 Version: 3.4.3
- Update API GetMessages: add response parameters Body.Data.$.GenerationFinishedAt.
- Update API GetMessages: add response parameters Body.Data.$.GenerationStartedAt.
- Update API GetMessages: add response parameters Body.Data.$.GenerationStatus.
- Update API GetMessages: add response parameters Body.Data.$.LastSentEntryId.
- Update API GetMessages: add response parameters Body.Data.$.StreamKey.


2026-05-19 Version: 3.4.2
- Update API DescribeMOTokenUsageDetail: add request parameters Cursor.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.NextCursor.
- Update API GetModelOperatorOrder: add response parameters Body.Data.InstanceList.$.ChargeType.


2026-05-19 Version: 3.4.2
- Update API DescribeMOTokenUsageDetail: add request parameters Cursor.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.NextCursor.
- Update API GetModelOperatorOrder: add response parameters Body.Data.InstanceList.$.ChargeType.


2026-05-12 Version: 3.4.1
- Update API DescribeMOTokenUsageDetail: add request parameters ApiKey.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.Records.$.InputTokens.
- Update API DescribeMOTokenUsageDetail: add response parameters Body.Records.$.OutputTokens.


2026-05-09 Version: 3.4.0
- Support API ModifyAppInstance.
- Update API DescribeSandboxTemplates: add response parameters Body.SandboxTemplates.$.Replicas.


2026-05-07 Version: 3.3.0
- Support API GetAvailableLLMModels.
- Support API ListLLMTokenUsage.


2026-04-29 Version: 3.2.0
- Support API UpdateMOQuotaAlertThreshold.
- Update API DescribeModelOperator: add response parameters Body.Data.PrefixCacheEnabled.


2026-04-28 Version: 3.1.0
- Support API DisableAgentRuntime.
- Update API ListApiKeys: add response parameters Body.Data.ThresholdPercent.
- Update API ListApiKeys: add response parameters Body.Data.CustomKeyList.$.ThresholdPercent.


2026-04-25 Version: 3.0.1
- Update API StopInstance: add request parameters Force.


2026-04-24 Version: 3.0.0
- Support API CreateApiKey.
- Support API DeleteApiKey.
- Support API DescribeMOTokenUsageDetail.
- Support API DescribeModelOperator.
- Support API DescribeMonitorData.
- Support API DescribeWhitelistIps.
- Support API EnableAgentRuntime.
- Support API GetModelOperatorOrder.
- Support API ListApiKeys.
- Support API ModifyWhitelistIps.
- Support API RenameApiKey.
- Support API ResetApiKey.
- Support API UpdateApiKeyQuota.
- Delete API CreateEdgeFunction.
- Delete API DeleteEdgeFunction.
- Delete API DescribeEdgeFunctions.
- Delete API UpdateEdgeFunction.
- Update API CreateScheduledTask: add request parameters InspectionItems.
- Update API GetScheduledReports: add response parameters Body.Reports.$.InspectionItems.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.InspectionItems.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.InspectionItems.
- Update API ModifyScheduledTask: add request parameters InspectionItems.


2026-04-10 Version: 2.5.0
- Support API DescribeSandboxTemplates.


2026-03-23 Version: 2.4.0
- Support API CreateEdgeFunction.
- Support API DeleteEdgeFunction.
- Support API DescribeEdgeFunctions.
- Support API UpdateEdgeFunction.
- Update API CreateInspectionTask: add request parameters RegionId.
- Update API CreateInspectionTask: add request parameters ReportType.
- Update API CreateScheduledTask: add request parameters RegionId.
- Update API CreateScheduledTask: add request parameters ReportType.
- Update API GetInspectionReport: add request parameters ReportType.
- Update API GetScheduledReports: add response parameters Body.Reports.$.RegionId.
- Update API GetScheduledReports: add response parameters Body.Reports.$.ReportType.
- Update API GetStandAloneReports: add request parameters ReportType.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.RegionId.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.ReportType.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.RegionId.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.ReportType.


2026-03-23 Version: 2.4.0
- Support API CreateEdgeFunction.
- Support API DeleteEdgeFunction.
- Support API DescribeEdgeFunctions.
- Support API UpdateEdgeFunction.
- Update API CreateInspectionTask: add request parameters RegionId.
- Update API CreateInspectionTask: add request parameters ReportType.
- Update API CreateScheduledTask: add request parameters RegionId.
- Update API CreateScheduledTask: add request parameters ReportType.
- Update API GetInspectionReport: add request parameters ReportType.
- Update API GetScheduledReports: add response parameters Body.Reports.$.RegionId.
- Update API GetScheduledReports: add response parameters Body.Reports.$.ReportType.
- Update API GetStandAloneReports: add request parameters ReportType.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.RegionId.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.ReportType.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.RegionId.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.ReportType.


2026-03-12 Version: 2.3.1
- Update API CreateInspectionTask: add request parameters ReportLanguage.
- Update API CreateScheduledTask: add request parameters ReportLanguage.
- Update API GetScheduledReports: add response parameters Body.Reports.$.ReportLanguage.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.ReportLanguage.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.ReportLanguage.
- Update API ModifyScheduledTask: add request parameters ReportLanguage.


2026-03-12 Version: 2.3.1
- Update API CreateInspectionTask: add request parameters ReportLanguage.
- Update API CreateScheduledTask: add request parameters ReportLanguage.
- Update API GetScheduledReports: add response parameters Body.Reports.$.ReportLanguage.
- Update API GetStandAloneReports: add response parameters Body.Reports.$.ReportLanguage.
- Update API ListScheduledTasks: add response parameters Body.Schedules.$.ReportLanguage.
- Update API ModifyScheduledTask: add request parameters ReportLanguage.


2026-02-27 Version: 2.3.0
- Support API CreateSkill.
- Support API DeleteSkill.
- Support API GetSkill.
- Support API ListSkill.
- Support API UpdateSkill.


2026-02-05 Version: 2.2.0
- Support API CreateInspectionTask.
- Support API CreateScheduledTask.
- Support API DeleteScheduledTask.
- Support API GetInspectionReport.
- Support API GetScheduledInstances.
- Support API GetScheduledReports.
- Support API GetStandAloneReports.
- Support API ListScheduledTasks.
- Support API ModifyScheduledTask.
- Update API DescribeAppInstanceAttribute: add response parameters Body.EipId.
- Update API DescribeAppInstanceAttribute: add response parameters Body.NatCreatedBy.
- Update API DescribeAppInstanceAttribute: add response parameters Body.NatGatewayId.


2026-02-02 Version: 2.1.1
- Update API CreateCustomAgent: add request parameters SkillIds.
- Update API CreateCustomAgent: add response parameters Body.Skills.
- Update API GetCustomAgent: add response parameters Body.Skills.
- Update API ListCustomAgent: add response parameters Body.Skills.
- Update API UpdateCustomAgent: add request parameters SkillIds.
- Update API UpdateCustomAgent: add response parameters Body.Skills.


2026-02-02 Version: 2.1.1
- Update API CreateCustomAgent: add request parameters SkillIds.
- Update API CreateCustomAgent: add response parameters Body.Skills.
- Update API GetCustomAgent: add response parameters Body.Skills.
- Update API ListCustomAgent: add response parameters Body.Skills.
- Update API UpdateCustomAgent: add request parameters SkillIds.
- Update API UpdateCustomAgent: add response parameters Body.Skills.


2026-01-25 Version: 2.1.0
- Support API ModifyInstancesSSL.
- Update API ChatMessages: add request parameters EventMode.
- Update API GetMessages: add request parameters EventMode.
- Update API GetMessages: add response parameters Body.Data.$.Events.


2026-01-12 Version: 2.0.4
- Update API DescribeInstanceIpWhitelist: add request parameters GroupName.


2025-12-23 Version: 2.0.3
- Update API DescribeEventsList: add response parameters Body.Events.$.RegionId.
- Update API DescribeInstanceEndpoints: add response parameters Body.DBInstanceEndpoints.


2025-12-23 Version: 2.0.3
- Update API DescribeEventsList: add response parameters Body.Events.$.RegionId.
- Update API DescribeInstanceEndpoints: add response parameters Body.DBInstanceEndpoints.


2025-12-19 Version: 2.0.2
- Update API CreateAppInstance: add request parameters InitializeWithExistingData.


2025-12-08 Version: 2.0.1
- Generated python 2025-05-07 for RdsAi.

2025-12-05 Version: 2.0.0
- Update API ChatMessages: delete request parameters ApiId.
- Update API ChatMessagesTaskStop: delete request parameters ApiId.
- Update API CreateCustomAgent: delete request parameters ApiId.
- Update API DeleteCustomAgent: delete request parameters ApiId.
- Update API GetConversations: delete request parameters ApiId.
- Update API GetCustomAgent: delete request parameters ApiId.
- Update API GetMessages: delete request parameters ApiId.
- Update API ListCustomAgent: delete request parameters ApiId.
- Update API ListCustomAgentTools: delete request parameters ApiId.
- Update API ModifyMessagesFeedbacks: delete request parameters ApiId.
- Update API UpdateCustomAgent: delete request parameters ApiId.


2025-12-03 Version: 1.5.0
- Support API ChatMessages.
- Support API ChatMessagesTaskStop.
- Support API CreateCustomAgent.
- Support API DeleteCustomAgent.
- Support API DescribeEventsList.
- Support API GetConversations.
- Support API GetCustomAgent.
- Support API GetMessages.
- Support API ListCustomAgent.
- Support API ListCustomAgentTools.
- Support API ModifyMessagesFeedbacks.
- Support API UpdateCustomAgent.


2025-11-25 Version: 1.4.1
- Update API CreateAppInstance: add request parameters PublicEndpointEnabled.
- Update API ResetInstancePassword: add request parameters DatabasePassword.


2025-11-18 Version: 1.4.0
- Support API ModifyInstanceConfig.
- Update API DescribeAppInstanceAttribute: add response parameters Body.EipStatus.
- Update API DescribeAppInstanceAttribute: add response parameters Body.NatStatus.


2025-09-25 Version: 1.3.0
- Support API DescribeInstanceRAGConfig.
- Support API DescribeInstanceSSL.
- Support API ModifyInstanceRAGConfig.
- Support API ModifyInstanceSSL.


2025-09-22 Version: 1.2.0
- Support API DescribeInstanceStorageConfig.
- Support API ModifyInstanceAuthConfig.
- Support API ModifyInstanceStorageConfig.
- Support API ResetInstancePassword.
- Support API RestartInstance.
- Support API StartInstance.
- Support API StopInstance.


2025-09-11 Version: 1.1.2
- Update API DescribeInstanceAuthInfo: add response parameters Body.ConfigList.
- Update API DescribeInstanceAuthInfo: add response parameters Body.InstanceName.


2025-09-10 Version: 1.1.1
- Update API CreateAppInstance: add request parameters DBInstanceConfig.
- Update API CreateAppInstance: add request parameters RAGEnabled.


2025-09-10 Version: 1.1.1
- Update API CreateAppInstance: add request parameters DBInstanceConfig.
- Update API CreateAppInstance: add request parameters RAGEnabled.


2025-08-28 Version: 1.1.0
- Support API DescribeInstanceAuthInfo.


2025-08-18 Version: 1.0.0
- Generated python 2025-05-07 for RdsAi.

