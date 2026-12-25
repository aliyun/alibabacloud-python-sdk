2026-12-25 Version: 10.4.2
- Update API GetAgentSessionArtifactMeta: add request parameters Params.IncludeContent.
- Update API GetAgentSessionArtifactMeta: add request parameters Params.IncludeDownloadUrl.
- Update API GetAgentSessionArtifactMeta: add response parameters Body.JsonRpcResponse.Result.ArtifactId.
- Update API GetAgentSessionArtifactMeta: add response parameters Body.JsonRpcResponse.Result.ArtifactType.
- Update API GetAgentSessionArtifactMeta: add response parameters Body.JsonRpcResponse.Result.DownloadUrl.
- Update API GetAgentSessionArtifactMeta: add response parameters Body.JsonRpcResponse.Result.DownloadUrlExpireTime.
- Update API GetAgentSessionArtifactMeta: add response parameters Body.JsonRpcResponse.Result.FileSize.
- Update API ListAgentSessionArtifacts: add response parameters Body.JsonRpcResponse.Result.Artifacts.$.ArtifactId.
- Update API ListAgentSessionArtifacts: add response parameters Body.JsonRpcResponse.Result.Artifacts.$.FileSize.
- Update API LoadAgentSession: add request parameters Params.Meta.IncludePendingInteractions.


2026-12-22 Version: 10.4.1
- Update API CreateAgent: add request parameters EnvVars.
- Update API GetAgent: add response parameters Body.Agent.EnvVars.
- Update API GetKnowledgePoint: add response parameters Body.Data.Graph.Nodes.$.SemanticContext.
- Update API RetrieveKnowledgePoints: add response parameters Body.Data.Results.$.SemanticContext.
- Update API UpdateAgent: add request parameters EnvVars.


2026-12-21 Version: 10.4.0
- Support API BatchGetDataSourceTables.
- Support API CreateDataSourceTable.
- Support API DisableProjectExtension.
- Support API EnableProjectExtension.
- Support API GetExtension.
- Support API ListDataSourceTables.
- Support API ListEnabledExtensionsForProject.
- Support API ListExtensions.
- Update API GetDIJob: add response parameters Body.PagingInfo.FileSpec.


2026-12-16 Version: 10.3.0
- Support API CreateCrossCloudExportPipelineRun.
- Support API CreateCrossCloudImportPipelineRun.
- Support API CreateGitMergeRequest.
- Support API CreateGitRepository.
- Support API CreateReferenceFile.
- Support API DeleteGitRepository.
- Support API DeleteReferenceFile.
- Support API DisableGitRepositoryCodeSync.
- Support API EnableGitRepositoryCodeSync.
- Support API ExecCrossCloudImportPipelineRun.
- Support API ExecGitMergeRequest.
- Support API GetAgentSessionConfig.
- Support API GetCrossCloudExportPipelineRun.
- Support API GetCrossCloudImportPipelineRun.
- Support API GetGitMergeRequest.
- Support API GetGitRepository.
- Support API GetGitRepositoryLog.
- Support API GetReferenceFile.
- Support API ListAgentModels.
- Support API ListCrossCloudDeploymentCandidates.
- Support API ListCrossCloudDeploymentEnvironments.
- Support API ListCrossCloudExportPipelineRunItems.
- Support API ListCrossCloudImportPipelineRunItems.
- Support API ListGitMergeRequestChanges.
- Support API ListGitMergeRequestFileDetails.
- Support API ListGitMergeRequestResults.
- Support API ListGitMergeRequests.
- Support API ListGitRepositories.
- Support API ListReferenceFiles.
- Support API SetAgentSessionConfig.
- Support API UpdateGitRepository.
- Support API UpdateReferenceFile.
- Update API CreateAgent: add request parameters InitialConfigOptions.
- Update API CreateAgent: add response parameters Body.Agent.InitialConfigOptions.
- Update API CreateSkill: add request parameters PublishImmediately.
- Update API CreateSkill: add response parameters Body.Skill.PublishedVersion.
- Update API CreateSkill: add response parameters Body.Skill.SkillId.
- Update API CreateSkill: add response parameters Body.Skill.SkillVersion.
- Update API CreateSkill: add response parameters Body.Skill.Status.
- Update API ExecPipelineRunStage: add request parameters Skip.
- Update API GetAgent: add response parameters Body.Agent.InitialConfigOptions.
- Update API GetKnowledgePoint: add response parameters Body.Data.Graph.Nodes.$.Expression.
- Update API GetKnowledgePoint: add response parameters Body.Data.Graph.Nodes.$.ExpressionDialect.
- Update API GetSkill: add response parameters Body.Skill.PublishedVersion.
- Update API GetSkill: add response parameters Body.Skill.SkillId.
- Update API GetSkill: add response parameters Body.Skill.SkillVersion.
- Update API GetSkill: add response parameters Body.Skill.Status.
- Update API ListNodes: add request parameters OrderBy.
- Update API ListNodes: add request parameters Path.
- Update API ListPipelineRuns: add request parameters ModifyTimeFrom.
- Update API ListPipelineRuns: add request parameters ModifyTimeTo.
- Update API ListSkills: add response parameters Body.PagingInfo.Skills.$.SkillId.
- Update API PromptAgentSession: add request parameters Params.Meta.EnableFollowupSuggestions.
- Update API PromptAgentSession: add request parameters Params.Meta.InitialConfigOptions.
- Update API RetrieveKnowledgePoints: add request parameters KnowledgePointTypes.
- Update API RetrieveKnowledgePoints: add response parameters Body.Data.Results.$.Definition.
- Update API RetrieveKnowledgePoints: add response parameters Body.Data.Results.$.Expression.
- Update API RetrieveKnowledgePoints: add response parameters Body.Data.Results.$.ExpressionDialect.
- Update API UpdateAgent: add request parameters InitialConfigOptions.
- Update API UpdateAgent: add response parameters Body.Agent.InitialConfigOptions.
- Update API UpdateSkill: add request parameters PublishImmediately.
- Update API UpdateSkill: add response parameters Body.Skill.PublishedVersion.
- Update API UpdateSkill: add response parameters Body.Skill.SkillId.
- Update API UpdateSkill: add response parameters Body.Skill.SkillVersion.
- Update API UpdateSkill: add response parameters Body.Skill.Status.


2026-11-18 Version: 10.2.1
- Generated python 2024-05-18 for dataworks-public.

2026-11-17 Version: 10.2.0
- Support API AddKnowledgeBaseAdministrator.
- Support API CreateKnowledgeBase.
- Support API CreateKnowledgeBaseBuildTask.
- Support API CreateKnowledgeBaseBuildTaskInstance.
- Support API CreateKnowledgeObject.
- Support API CreateKnowledgeObjectUpload.
- Support API CreateKnowledgeSource.
- Support API DeleteKnowledgeBase.
- Support API DeleteKnowledgeBaseBuildTask.
- Support API DeleteKnowledgeObject.
- Support API DeleteKnowledgeSource.
- Support API GetKnowledgeBaseBuildTask.
- Support API GetKnowledgeBaseBuildTaskInstance.
- Support API GetKnowledgeBaseBuildTaskResult.
- Support API GetKnowledgeObject.
- Support API GetKnowledgeSource.
- Support API GrantKnowledgeBaseRetrieval.
- Support API ListKnowledgeBaseAdministrators.
- Support API ListKnowledgeBaseBuildTaskInstances.
- Support API ListKnowledgeBaseBuildTasks.
- Support API ListKnowledgeBaseRetrievalGrants.
- Support API ListKnowledgeObjects.
- Support API ListKnowledgeSources.
- Support API RemoveKnowledgeBaseAdministrator.
- Support API RetryKnowledgeBaseBuildTaskInstance.
- Support API RevokeKnowledgeBaseRetrieval.
- Support API StopKnowledgeBaseBuildTaskInstance.
- Support API UpdateKnowledgeBase.
- Support API UpdateKnowledgeBaseBuildTask.
- Support API UpdateKnowledgeObject.
- Support API UpdateKnowledgeSource.


2026-11-13 Version: 10.1.0
- Support API GetKnowledgeBase.
- Support API GetKnowledgePoint.
- Support API ListKnowledgeBases.
- Support API ListKnowledgePoints.
- Support API RetrieveKnowledgePoints.
- Support API UploadAgentSessionFile.


2026-11-06 Version: 10.0.0
- Support API ArchiveAgentSession.
- Support API CreateCodeReview.
- Support API DeleteAgentSession.
- Support API GetAgentSessionEvents.
- Support API GetCodeReview.
- Support API ListCodeReviews.
- Support API PreviewTaskParameters.
- Support API UpdateAgent.
- Support API UpdateCodeReview.
- Update API CreateAgent: add request parameters Tools.$.BuiltinName.
- Update API CreateAgent: add request parameters Tools.$.Kind.
- Update API CreateAgent: add request parameters Tools.$.McpItems.
- Update API CreateAgent: add request parameters Tools.$.McpServerName.
- Update API CreateAgent: update response parameters Body.Agent.GmtCreateTime' type has changed.
- Update API CreateAgent: update response parameters Body.Agent.GmtCreateTime' format has changed.
- Update API CreateAgent: update response parameters Body.Agent.GmtModifiedTime' type has changed.
- Update API CreateAgent: update response parameters Body.Agent.GmtModifiedTime' format has changed.
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.Cu.
- Update API GetAgent: update response parameters Body.Agent.GmtCreateTime' type has changed.
- Update API GetAgent: update response parameters Body.Agent.GmtCreateTime' format has changed.
- Update API GetAgent: update response parameters Body.Agent.GmtModifiedTime' type has changed.
- Update API GetAgent: update response parameters Body.Agent.GmtModifiedTime' format has changed.
- Update API ListCustomAgents: update response parameters Body.PagingInfo.Agents.$.GmtCreateTime' type has changed.
- Update API ListCustomAgents: update response parameters Body.PagingInfo.Agents.$.GmtCreateTime' format has changed.
- Update API ListCustomAgents: update response parameters Body.PagingInfo.Agents.$.GmtModifiedTime' type has changed.
- Update API ListCustomAgents: update response parameters Body.PagingInfo.Agents.$.GmtModifiedTime' format has changed.


2026-11-03 Version: 9.11.1
- Update API CreateAgent: add request parameters ExpertSuites.$.VersionSelector.
- Update API CreateAgent: add request parameters Skills.$.VersionSelector.
- Update API CreateAgent: add response parameters Body.Agent.ExpertSuites.$.VersionSelector.
- Update API CreateAgent: add response parameters Body.Agent.Skills.$.VersionSelector.
- Update API GetAgent: add response parameters Body.Agent.ExpertSuites.$.VersionSelector.
- Update API GetAgent: add response parameters Body.Agent.Skills.$.VersionSelector.
- Update API PromptAgentSession: add response parameters Body.Meta.


2026-10-26 Version: 9.11.0
- Support API UpdateAgentSessionTitle.
- Update API CreateAgent: add request parameters ExpertSuites.
- Update API CreateAgent: add request parameters PublishImmediately.
- Update API CreateAgent: add request parameters Skills.$.SkillId.
- Update API CreateAgent: add request parameters Skills.$.Source.
- Update API CreateAgent: add request parameters Skills.$.Version.
- Update API CreateAgent: add response parameters Body.Agent.ExpertSuites.
- Update API CreateAgent: add response parameters Body.Agent.Skills.
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.Model.
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.ReasoningEffort.
- Update API CreateAgentSession: add response parameters Body.JsonRpcResponse.Error.
- Update API CreateAgentSession: add response parameters Body.JsonRpcResponse.Timestamp.
- Update API GetAgent: add request parameters AgentVersion.
- Update API GetAgent: add response parameters Body.Agent.AgentVersion.
- Update API GetAgent: add response parameters Body.Agent.ExpertSuites.
- Update API GetAgent: add response parameters Body.Agent.Skills.$.PackageVersion.
- Update API GetAgent: add response parameters Body.Agent.Skills.$.SkillId.
- Update API GetAgent: add response parameters Body.Agent.Skills.$.Source.
- Update API ListAgentSessions: add request parameters Params.Archived.
- Update API ListAgentSessions: add response parameters Body.JsonRpcResponse.Error.
- Update API ListAgentSessions: add response parameters Body.JsonRpcResponse.Result.AgentSessions.$.Meta.Archived.


2026-10-23 Version: 9.10.3
- Generated python 2024-05-18 for dataworks-public.

2026-10-22 Version: 9.10.2
- Generated python 2024-05-18 for dataworks-public.

2026-10-20 Version: 9.10.1
- Generated python 2024-05-18 for dataworks-public.

2026-10-20 Version: 9.10.0
- Support API CreateCalendar.
- Support API DeleteCalendar.
- Support API GetCalendar.
- Support API ListCalendarVersions.
- Support API ListCalendars.
- Support API UpdateCalendar.
- Update API CreateWorkflowInstances: add request parameters DefaultRunProperties.DataSourceNameMappings.


2026-10-12 Version: 9.9.3
- Generated python 2024-05-18 for dataworks-public.

2026-10-08 Version: 9.9.2
- Update API ListTaskOperationLogs: add response parameters Body.PagingInfo.OperationLogs.$.ObjectType.
- Update API ListTaskOperationLogs: add response parameters Body.PagingInfo.OperationLogs.$.TaskInstanceId.


2026-09-21 Version: 9.9.1
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.ProjectId.


2026-09-17 Version: 9.9.0
- Support API ReplyAgentSession.


2026-09-14 Version: 9.8.0
- Support API GetComputeResourceAuthUserMappings.
- Support API UpdateComputeResourceAuthUserMappings.


2026-09-02 Version: 9.6.0
- Support API GetBatchChangeTableOwnerStatus.
- Support API SubmitBatchChangeTableOwner.


2026-08-26 Version: 9.5.0
- Support API DeleteImage.


2026-08-26 Version: 9.4.0
- Support API CreateServerIdeInstance.
- Support API UpdateServerIdeInstance.


2026-08-25 Version: 9.3.0
- Support API BuildImage.
- Support API CancelImageTest.
- Support API CreateImage.
- Support API DeleteServerIdeInstance.
- Support API DisableImage.
- Support API EnableImage.
- Support API GetImageTestResult.
- Support API GetServerIdeInstance.
- Support API ListImageTestResults.
- Support API ListServerIdeEcsSpecs.
- Support API ListServerIdeImages.
- Support API ListServerIdeInstances.
- Support API PublishImage.
- Support API RollbackImage.
- Support API RunImageTest.
- Support API StartServerIdeInstance.
- Support API StopServerIdeInstance.
- Support API UpdateImage.


2026-08-07 Version: 9.1.1
- Update API ListLineages: add request parameters RecentDays.


2026-08-06 Version: 9.1.0
- Support API CreateCrawler.
- Support API DeleteCrawler.
- Support API GetCrawler.
- Support API GetCrawlerTypeCapabilities.
- Support API ListCrawlerRuns.
- Support API ListCrawlers.
- Support API RunCrawler.
- Support API StopCrawler.
- Support API UpdateCrawler.


2026-07-31 Version: 9.0.0
- Support API CreateSemanticJob.
- Support API DeleteSemanticJob.
- Support API DownloadSemanticResults.
- Support API GetSemanticJobDetail.
- Support API GetSemanticJobLog.
- Support API KillSemanticJob.
- Support API ListSemanticJobRuns.
- Support API ListSemanticJobs.
- Support API RunSemanticJob.
- Support API UpdateSkill.
- Support API UploadSemanticFile.
- Update API CreateAgent: update request parameters CallableAgents.$' type has changed.
- Update API CreateAgent: update request parameters Skills.$' type has changed.
- Update API CreateAgent: update request parameters Tools.$' type has changed.
- Update API CreateFile: add request parameters OutputList.


2026-07-10 Version: 8.8.5
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.ResourceGroupId.
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.Skills.
- Update API ListDataAssets: add request parameters AssetDomainId.
- Update API ListDataAssets: add request parameters CategoryUuid.
- Update API ListDataAssets: add request parameters Name.
- Update API ListDataAssets: add response parameters Body.PagingInfo.DataAssets.$.AssetCategories.


2026-07-06 Version: 8.8.4
- Update API CreatePipelineRun: add request parameters AutoRunUntilStage.
- Update API CreatePipelineRun: add request parameters RunMode.
- Update API GetTable: add request parameters IncludeExtendedProperties.
- Update API ImportWorkflowDefinition: add request parameters DryRun.
- Update API ListColumns: add request parameters IncludeExtendedProperties.
- Update API ListTables: add request parameters IncludeExtendedProperties.


2026-06-26 Version: 8.8.3
- Update API RerunTaskInstances: add request parameters UseLatestConfig.


2026-06-23 Version: 8.8.2
- Update API ApproveProcessInstance: add request parameters NewExpiration.
- Update API CreateAgentSession: add request parameters Params.Meta.InitialConfigOptions.


2026-06-09 Version: 8.8.1
- Generated python 2024-05-18 for dataworks-public.

2026-06-08 Version: 8.8.0
- Support API ApplyResourceAccessPermission.
- Support API ApproveProcessInstance.
- Support API CreateProcessDefinition.
- Support API CreateSecurityStrategy.
- Support API DeleteProcessDefinition.
- Support API DeleteSecurityStrategy.
- Support API DisableProcessDefinition.
- Support API EnableProcessDefinition.
- Support API FindBestMatchSecurityStrategy.
- Support API GetApplicationContents.
- Support API GetProcessDefinition.
- Support API GetProcessInstance.
- Support API GetSecurityStrategy.
- Support API ListMyApplications.
- Support API ListMyRelatedApprovals.
- Support API ListPendingApprovals.
- Support API ListProcessDefinitions.
- Support API ListSecurityStrategies.
- Support API StopProcessInstance.
- Support API UpdateProcessDefinition.
- Support API UpdateSecurityStrategy.


2026-06-08 Version: 8.8.0
- Support API ApplyResourceAccessPermission.
- Support API ApproveProcessInstance.
- Support API CreateProcessDefinition.
- Support API CreateSecurityStrategy.
- Support API DeleteProcessDefinition.
- Support API DeleteSecurityStrategy.
- Support API DisableProcessDefinition.
- Support API EnableProcessDefinition.
- Support API FindBestMatchSecurityStrategy.
- Support API GetApplicationContents.
- Support API GetProcessDefinition.
- Support API GetProcessInstance.
- Support API GetSecurityStrategy.
- Support API ListMyApplications.
- Support API ListMyRelatedApprovals.
- Support API ListPendingApprovals.
- Support API ListProcessDefinitions.
- Support API ListSecurityStrategies.
- Support API StopProcessInstance.
- Support API UpdateProcessDefinition.
- Support API UpdateSecurityStrategy.


2026-06-07 Version: 8.7.0
- Support API CreateMcpServer.
- Support API CreateSkill.
- Support API GetMcpServer.
- Support API GetSkill.
- Support API ListCustomAgents.
- Support API ListMcpServers.
- Support API ListSkills.
- Support API UpdateMcpServer.


2026-06-05 Version: 8.6.0
- Support API CreateAgent.
- Support API DeleteAgent.
- Support API DeleteMcpServer.
- Support API DeleteSkill.
- Support API GetAgent.


2026-06-05 Version: 8.6.0
- Support API CreateAgent.
- Support API DeleteAgent.
- Support API DeleteMcpServer.
- Support API DeleteSkill.
- Support API GetAgent.


2026-06-04 Version: 8.5.0
- Support API BatchCreateMetaEntities.
- Support API BatchDeleteMetaEntities.
- Support API CreateCustomAttribute.
- Support API CreateMetaEntityDef.
- Support API DeleteCustomAttribute.
- Support API DeleteMetaEntityDef.
- Support API GetCustomAttribute.
- Support API GetMetaEntity.
- Support API GetMetaEntityDef.
- Support API ListCustomAttributes.
- Support API ListMetaEntities.
- Support API ListMetaEntityDefs.
- Support API UpdateCustomAttribute.
- Support API UpdateMetaEntity.
- Support API UpdateMetaEntityDef.
- Update API UpdateColumnBusinessMetadata: add request parameters CustomAttributes.
- Update API UpdateTableBusinessMetadata: add request parameters CustomAttributes.


2026-05-21 Version: 8.4.1
- Update API ListWorkflowInstances: add request parameters EnvType.


2026-05-15 Version: 8.4.0
- Support API CreateProjectRole.
- Support API DeleteProjectRole.
- Support API UpdateProjectRole.


2026-05-15 Version: 8.4.0
- Support API CreateProjectRole.
- Support API DeleteProjectRole.
- Support API UpdateProjectRole.


2026-04-24 Version: 8.3.0
- Support API AssociateProjectToImage.
- Support API DissociateProjectFromImage.
- Support API GetImage.
- Support API ListImageAssociatedProjects.
- Support API ListImageVersions.
- Support API ListImages.
- Update API ListNodeDependencies: add response parameters Body.PagingInfo.Nodes.$.Inputs.NodeOutputs.$.RefTableName.
- Update API ListNodeDependencies: add response parameters Body.PagingInfo.Nodes.$.Outputs.NodeOutputs.$.RefTableName.
- Update API ListNodes: add response parameters Body.PagingInfo.Nodes.$.Inputs.NodeOutputs.$.RefTableName.
- Update API ListNodes: add response parameters Body.PagingInfo.Nodes.$.Outputs.NodeOutputs.$.RefTableName.


2026-04-22 Version: 8.2.0
- Support API CancelAgentSession.
- Support API CreateAgentSession.
- Support API GetAgentSessionArtifactMeta.
- Support API GetAgentSessionTokenUsage.
- Support API ListAgentSessionArtifacts.
- Support API ListAgentSessions.
- Support API ListAgents.
- Support API LoadAgentSession.
- Support API PromptAgentSession.


2026-04-22 Version: 8.2.0
- Support API CancelAgentSession.
- Support API CreateAgentSession.
- Support API GetAgentSessionArtifactMeta.
- Support API GetAgentSessionTokenUsage.
- Support API ListAgentSessionArtifacts.
- Support API ListAgentSessions.
- Support API ListAgents.
- Support API LoadAgentSession.
- Support API PromptAgentSession.


2026-04-09 Version: 8.1.0
- Support API CreateParameter.
- Support API DeleteParameter.
- Support API GetParameter.
- Support API ListParameterVersions.
- Support API ListParameters.
- Support API RollbackParameter.
- Support API UpdateParameter.


2026-04-02 Version: 8.0.6
- Update API CreateDIJob: add request parameters DestinationDataSourceSettings.$.DataSourceProperties.
- Update API CreateDIJob: add request parameters SourceDataSourceSettings.$.DataSourceProperties.ConnectionProperties.


2026-03-27 Version: 8.0.5
- Update API CreateDIJob: add request parameters FileSpec.
- Update API UpdateDIJob: add request parameters FileSpec.


2026-01-15 Version: 8.0.3
- Generated python 2024-05-18 for dataworks-public.

2026-01-15 Version: 8.0.3
- Generated python 2024-05-18 for dataworks-public.

2026-01-07 Version: 8.0.2
- Update API ListDIJobs: add request parameters SpecType.


2026-01-06 Version: 8.0.1
- Update API GetPipelineRun: add response parameters Body.Pipeline.Description.
- Update API ListPipelineRuns: add request parameters ObjectId.
- Update API ListPipelineRuns: add response parameters Body.PagingInfo.PipelineRuns.$.Description.


2026-01-05 Version: 8.0.0
- Update API CreateFunction: update response parameters Body.Id' type has changed.
- Update API CreateFunction: update response parameters Body.Id' format has changed.
- Update API CreateNode: update request parameters ContainerId' type has changed.
- Update API CreateNode: update request parameters ContainerId' format has changed.
- Update API CreateNode: update response parameters Body.Id' type has changed.
- Update API CreateNode: update response parameters Body.Id' format has changed.
- Update API CreateResource: update response parameters Body.Id' type has changed.
- Update API CreateResource: update response parameters Body.Id' format has changed.
- Update API CreateWorkflowDefinition: update response parameters Body.Id' type has changed.
- Update API CreateWorkflowDefinition: update response parameters Body.Id' format has changed.
- Update API DeleteFunction: update request parameters Id' type has changed.
- Update API DeleteFunction: update request parameters Id' format has changed.
- Update API DeleteNode: update request parameters Id' type has changed.
- Update API DeleteNode: update request parameters Id' format has changed.
- Update API DeleteResource: update request parameters Id' type has changed.
- Update API DeleteResource: update request parameters Id' format has changed.
- Update API DeleteWorkflowDefinition: update request parameters Id' type has changed.
- Update API DeleteWorkflowDefinition: update request parameters Id' format has changed.
- Update API GetFunction: update request parameters Id' type has changed.
- Update API GetFunction: update request parameters Id' format has changed.
- Update API GetFunction: update response parameters Body.Function.Id' type has changed.
- Update API GetFunction: update response parameters Body.Function.Id' format has changed.
- Update API GetNode: update request parameters Id' type has changed.
- Update API GetNode: update request parameters Id' format has changed.
- Update API GetNode: update response parameters Body.Node.Id' type has changed.
- Update API GetNode: update response parameters Body.Node.Id' format has changed.
- Update API GetResource: update request parameters Id' type has changed.
- Update API GetResource: update request parameters Id' format has changed.
- Update API GetResource: update response parameters Body.Resource.Id' type has changed.
- Update API GetResource: update response parameters Body.Resource.Id' format has changed.
- Update API GetWorkflowDefinition: update request parameters Id' type has changed.
- Update API GetWorkflowDefinition: update request parameters Id' format has changed.
- Update API GetWorkflowDefinition: update response parameters Body.WorkflowDefinition.Id' type has changed.
- Update API GetWorkflowDefinition: update response parameters Body.WorkflowDefinition.Id' format has changed.
- Update API ListFunctions: update response parameters Body.PagingInfo.Functions.$.Id' type has changed.
- Update API ListFunctions: update response parameters Body.PagingInfo.Functions.$.Id' format has changed.
- Update API ListFunctions: update response parameters Body.PagingInfo.Functions.$.Script.Id' type has changed.
- Update API ListFunctions: update response parameters Body.PagingInfo.Functions.$.Script.Id' format has changed.
- Update API ListNodeDependencies: update request parameters Id' type has changed.
- Update API ListNodeDependencies: update request parameters Id' format has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Id' type has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Id' format has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Inputs.Variables.$.Id' type has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Inputs.Variables.$.Id' format has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Outputs.Variables.$.Id' type has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Outputs.Variables.$.Id' format has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Script.Id' type has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Script.Id' format has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Trigger.Id' type has changed.
- Update API ListNodeDependencies: update response parameters Body.PagingInfo.Nodes.$.Trigger.Id' format has changed.
- Update API ListNodes: update request parameters ContainerId' type has changed.
- Update API ListNodes: update request parameters ContainerId' format has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Id' type has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Id' format has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Inputs.Variables.$.Id' type has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Inputs.Variables.$.Id' format has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Outputs.Variables.$.Id' type has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Outputs.Variables.$.Id' format has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Script.Id' type has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Script.Id' format has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Trigger.Id' type has changed.
- Update API ListNodes: update response parameters Body.PagingInfo.Nodes.$.Trigger.Id' format has changed.
- Update API ListPipelineRunItems: update response parameters Body.PagingInfo.PipelineRunItems.$.Id' type has changed.
- Update API ListPipelineRunItems: update response parameters Body.PagingInfo.PipelineRunItems.$.Id' format has changed.
- Update API ListResources: update response parameters Body.PagingInfo.Resources.$.Id' type has changed.
- Update API ListResources: update response parameters Body.PagingInfo.Resources.$.Id' format has changed.
- Update API ListResources: update response parameters Body.PagingInfo.Resources.$.Script.Id' type has changed.
- Update API ListResources: update response parameters Body.PagingInfo.Resources.$.Script.Id' format has changed.
- Update API ListWorkflowDefinitions: update response parameters Body.PagingInfo.WorkflowDefinitions.$.Id' type has changed.
- Update API ListWorkflowDefinitions: update response parameters Body.PagingInfo.WorkflowDefinitions.$.Id' format has changed.
- Update API ListWorkflowDefinitions: update response parameters Body.PagingInfo.WorkflowDefinitions.$.Script.Id' type has changed.
- Update API ListWorkflowDefinitions: update response parameters Body.PagingInfo.WorkflowDefinitions.$.Script.Id' format has changed.
- Update API MoveFunction: update request parameters Id' type has changed.
- Update API MoveFunction: update request parameters Id' format has changed.
- Update API MoveNode: update request parameters Id' type has changed.
- Update API MoveNode: update request parameters Id' format has changed.
- Update API MoveResource: update request parameters Id' type has changed.
- Update API MoveResource: update request parameters Id' format has changed.
- Update API MoveWorkflowDefinition: update request parameters Id' type has changed.
- Update API MoveWorkflowDefinition: update request parameters Id' format has changed.
- Update API RenameFunction: update request parameters Id' type has changed.
- Update API RenameFunction: update request parameters Id' format has changed.
- Update API RenameNode: update request parameters Id' type has changed.
- Update API RenameNode: update request parameters Id' format has changed.
- Update API RenameResource: update request parameters Id' type has changed.
- Update API RenameResource: update request parameters Id' format has changed.
- Update API RenameWorkflowDefinition: update request parameters Id' type has changed.
- Update API RenameWorkflowDefinition: update request parameters Id' format has changed.
- Update API UpdateFunction: update request parameters Id' type has changed.
- Update API UpdateFunction: update request parameters Id' format has changed.
- Update API UpdateNode: update request parameters Id' type has changed.
- Update API UpdateNode: update request parameters Id' format has changed.
- Update API UpdateResource: update request parameters Id' type has changed.
- Update API UpdateResource: update request parameters Id' format has changed.
- Update API UpdateWorkflowDefinition: update request parameters Id' type has changed.
- Update API UpdateWorkflowDefinition: update request parameters Id' format has changed.


2025-12-05 Version: 7.8.1
- Generated python 2024-05-18 for dataworks-public.

2025-12-05 Version: 7.8.0
- Support API CreateDataset.
- Support API CreateDatasetVersion.
- Support API DeleteDataset.
- Support API DeleteDatasetVersion.
- Support API GetDataset.
- Support API GetDatasetVersion.
- Support API ListDatasetVersions.
- Support API ListDatasets.
- Support API PreviewDatasetVersion.
- Support API UpdateDataset.
- Support API UpdateDatasetVersion.


2025-12-02 Version: 7.7.1
- Update API ListDataQualityScanRuns: add request parameters Filter.


2025-11-26 Version: 7.7.0
- Support API CreateIdentifyCredential.


2025-11-26 Version: 7.6.2
- Generated python 2024-05-18 for dataworks-public.

2025-11-25 Version: 7.6.1
- Update API GetCreateWorkflowInstancesResult: add response parameters Body.Result.UnifiedWorkflowInstanceIds.
- Update API GetTaskInstance: add response parameters Body.TaskInstance.UnifiedWorkflowInstanceId.
- Update API GetWorkflowInstance: add response parameters Body.WorkflowInstance.UnifiedWorkflowInstanceId.
- Update API ListTaskInstances: add request parameters Filter.
- Update API ListTaskInstances: add request parameters UnifiedWorkflowInstanceId.
- Update API ListTaskInstances: add response parameters Body.PagingInfo.TaskInstances.$.UnifiedWorkflowInstanceId.
- Update API ListWorkflowInstances: add request parameters Filter.
- Update API ListWorkflowInstances: add request parameters Tags.
- Update API ListWorkflowInstances: add request parameters UnifiedWorkflowInstanceId.
- Update API ListWorkflowInstances: add response parameters Body.PagingInfo.WorkflowInstances.$.UnifiedWorkflowInstanceId.
- Update API ListWorkflows: add request parameters Tags.


2025-11-25 Version: 7.6.0
- Support API CreateComputeResource.
- Support API DeleteComputeResource.
- Support API GetComputeResource.
- Support API ListComputeResources.
- Support API UpdateComputeResource.


2025-11-05 Version: 7.5.0
- Support API ListResourceGroupAssociateProjects.
- Support API ListResourceGroupMetricData.
- Update API GetCreateWorkflowInstancesResult: add response parameters Body.Result.WorkflowTaskInstanceIds.
- Update API GetWorkflowInstance: add response parameters Body.WorkflowInstance.Owner.
- Update API GetWorkflowInstance: add response parameters Body.WorkflowInstance.WorkflowTaskInstanceId.
- Update API ListWorkflowInstances: add response parameters Body.PagingInfo.WorkflowInstances.$.Owner.
- Update API ListWorkflowInstances: add response parameters Body.PagingInfo.WorkflowInstances.$.WorkflowTaskInstanceId.


2025-10-09 Version: 7.4.0
- Support API CreateComponent.
- Support API DeleteComponent.
- Support API GetComponent.
- Support API ListComponents.
- Support API UpdateComponent.
- Update API GetWorkflowInstance: add response parameters Body.WorkflowInstance.Tags.
- Update API ListWorkflowInstances: add response parameters Body.PagingInfo.WorkflowInstances.$.Tags.
- Update API ListWorkflows: add response parameters Body.PagingInfo.Workflows.$.Tags.
- Update API UpdateTask: add request parameters Trigger.CycleType.


2025-07-31 Version: 7.3.0
- Support API CreateDataQualityAlertRule.
- Support API CreateDataQualityScan.
- Support API CreateDataQualityScanRun.
- Support API CreateDataQualityTemplate.
- Support API DeleteDataQualityAlertRule.
- Support API DeleteDataQualityScan.
- Support API DeleteDataQualityTemplate.
- Support API GetDataQualityAlertRule.
- Support API GetDataQualityScan.
- Support API GetDataQualityScanRun.
- Support API GetDataQualityScanRunLog.
- Support API GetDataQualityTemplate.
- Support API ListDataQualityAlertRules.
- Support API ListDataQualityScanRuns.
- Support API ListDataQualityScans.
- Support API ListDataQualityTemplates.
- Support API UpdateDataQualityAlertRule.
- Support API UpdateDataQualityScan.
- Support API UpdateDataQualityTemplate.


2025-07-30 Version: 7.2.7
- Update API CreateWorkflowInstances: add request parameters TagCreationPolicy.
- Update API CreateWorkflowInstances: add request parameters Tags.


2025-07-17 Version: 7.2.6
- Update API GetProjectMember: add response parameters Body.ProjectMember.UserName.
- Update API ListProjectMembers: add response parameters Body.PagingInfo.ProjectMembers.$.UserName.


2025-07-07 Version: 7.2.5
- Generated python 2024-05-18 for dataworks-public.

2025-07-01 Version: 7.2.3
- Update API GetWorkflowInstance: add response parameters Body.WorkflowInstance.WorkflowParameters.
- Update API ListWorkflowInstances: add response parameters Body.PagingInfo.WorkflowInstances.$.WorkflowParameters.


2025-06-30 Version: 7.2.2
- Generated python 2024-05-18 for dataworks-public.

2025-06-27 Version: 7.2.1
- Update API CreateWorkflowInstances: add request parameters DefaultRunProperties.PriorityWeightStrategy.


2025-06-19 Version: 7.2.0
- Support API GetRerunWorkflowInstancesResult.
- Support API RerunWorkflowInstances.
- Update API GetTaskInstance: add response parameters Body.TaskInstance.WaitingResourceTime.
- Update API GetTaskInstance: add response parameters Body.TaskInstance.WaitingTriggerTime.
- Update API ListTaskInstances: add response parameters Body.PagingInfo.TaskInstances.$.ScriptParameters.
- Update API ListTaskInstances: add response parameters Body.PagingInfo.TaskInstances.$.WaitingResourceTime.
- Update API ListTaskInstances: add response parameters Body.PagingInfo.TaskInstances.$.WaitingTriggerTime.


2025-06-09 Version: 7.1.3
- Update API CreateWorkflowInstances: add request parameters DefaultRunProperties.Priority.


2025-06-05 Version: 7.1.2
- Update API ListFunctions: add request parameters Name.
- Update API ListNodes: add request parameters Name.
- Update API ListResources: add request parameters Name.
- Update API ListWorkflowDefinitions: add request parameters Name.


2025-06-03 Version: 7.1.1
- Generated python 2024-05-18 for dataworks-public.

2025-05-23 Version: 7.1.0
- Support API CreateBusiness.
- Support API CreateFile.
- Support API CreateFolder.
- Support API CreateResourceFile.
- Support API CreateUdfFile.
- Support API DeleteBusiness.
- Support API DeleteFile.
- Support API DeleteFolder.
- Support API DeployFile.
- Support API EstablishRelationTableToBusiness.
- Support API GetBusiness.
- Support API GetDeploymentPackage.
- Support API GetFile.
- Support API GetFileVersion.
- Support API GetFolder.
- Support API GetIDEEventDetail.
- Support API ListBusiness.
- Support API ListDeploymentPackageFiles.
- Support API ListDeploymentPackages.
- Support API ListFileVersions.
- Support API ListFiles.
- Support API ListFolders.
- Support API ListPipelineRunItems.
- Support API SubmitFile.
- Support API UpdateBusiness.
- Support API UpdateFile.
- Support API UpdateFolder.
- Support API UpdateIDEEventResult.
- Support API UpdateUdfFile.
- Update API ListTaskInstances: add request parameters Status.


2025-05-15 Version: 7.0.1
- Update API UpdateWorkflow: add request parameters InstanceMode.


2025-05-15 Version: 7.0.1
- Update API UpdateWorkflow: add request parameters InstanceMode.


2025-05-15 Version: 7.0.1
- Update API UpdateWorkflow: add request parameters InstanceMode.


2025-05-15 Version: 7.0.1
- Update API UpdateWorkflow: add request parameters InstanceMode.


2025-05-09 Version: 7.0.0
- Support API AbolishPipelineRun.
- Support API CreatePipelineRun.
- Support API ExecPipelineRunStage.
- Support API GetPipelineRun.
- Support API ListPipelineRuns.
- Delete API AbolishDeployment.
- Delete API CreateDeployment.
- Delete API ExecDeploymentStage.
- Delete API GetDeployment.
- Delete API ListDeployments.
- Update API CreateResource: add request parameters ResourceFile.
- Update API UpdateResource: add request parameters ResourceFile.


2025-04-14 Version: 6.2.0
- Support API AddEntityIntoMetaCollection.
- Support API CreateLineageRelationship.
- Support API CreateMetaCollection.
- Support API DeleteLineageRelationship.
- Support API DeleteMetaCollection.
- Support API GetCatalog.
- Support API GetColumn.
- Support API GetDatabase.
- Support API GetLineageRelationship.
- Support API GetMetaCollection.
- Support API GetPartition.
- Support API GetSchema.
- Support API GetTable.
- Support API ListCatalogs.
- Support API ListColumns.
- Support API ListCrawlerTypes.
- Support API ListDatabases.
- Support API ListEntitiesInMetaCollection.
- Support API ListLineageRelationships.
- Support API ListLineages.
- Support API ListMetaCollections.
- Support API ListPartitions.
- Support API ListSchemas.
- Support API ListTables.
- Support API RemoveEntityFromMetaCollection.
- Support API UpdateColumnBusinessMetadata.
- Support API UpdateMetaCollection.
- Support API UpdateTableBusinessMetadata.


2025-04-02 Version: 6.1.3
- Update API ListNodes: add response parameters Body.PagingInfo.Nodes.$.RuntimeResource.ResourceGroup.


2025-03-31 Version: 6.1.2
- Update API GetDataQualityEvaluationTaskInstance: add response parameters Body.DataQualityEvaluationTaskInstance.Results.
- Update API ListDataQualityEvaluationTasks: add response parameters Body.PagingInfo.DataQualityEvaluationTasks.$.DataSourceId.


2025-03-27 Version: 6.1.1
- Update API CreateDIJob: add request parameters JobType.
- Update API GetDIJob: add response parameters Body.PagingInfo.JobType.


2025-03-27 Version: 6.1.1
- Update API CreateDIJob: add request parameters JobType.
- Update API GetDIJob: add response parameters Body.PagingInfo.JobType.


2025-03-20 Version: 6.1.0
- Support API DeleteCertificate.
- Support API GetCertificate.
- Support API ImportCertificate.
- Support API ListCertificates.
- Support API TestDataSourceConnectivity.
- Update API CreateRoute: add param ResourceGroupId.
- Update API CreateWorkflowInstances: update param DefaultRunProperties.
- Update API CreateWorkflowInstances: update param Type.
- Update API ExecuteAdhocWorkflowInstance: update param BizDate.
- Update API ListResourceGroups: update response param.


2025-02-18 Version: 6.0.2
- Update API ExecuteAdhocWorkflowInstance: update param EnvType.
- Update API GetDIJobLog: add param NodeType.
- Update API GetDIJobLog: add param PageNumber.
- Update API GetNode: update response param.
- Update API GetWorkflowDefinition: add param IncludeScriptContent.
- Update API GetWorkflowDefinition: update response param.
- Update API ImportWorkflowDefinition: update param RegionId.
- Update API ListResourceGroups: update param Statuses.
- Update API ListResourceGroups: update response param.


2025-01-23 Version: 6.0.1
- Update API ListRoutes: add param ResourceGroupId.
- Update API ListRoutes: update param NetworkId.


2025-01-22 Version: 6.0.0
- Support API BatchUpdateTasks.
- Support API CreateDataAssetTag.
- Support API CreateWorkflowInstances.
- Support API DeleteDataAssetTag.
- Support API DeleteWorkflow.
- Support API ExecuteAdhocWorkflowInstance.
- Support API GetCreateWorkflowInstancesResult.
- Support API GetWorkflow.
- Support API GetWorkflowInstance.
- Support API ListDataAssetTags.
- Support API ListDataAssets.
- Support API ListDataQualityRuleTemplates.
- Support API ListWorkflowInstances.
- Support API ListWorkflows.
- Support API StartWorkflowInstances.
- Support API StopWorkflowInstances.
- Support API TagDataAssets.
- Support API UnTagDataAssets.
- Support API UpdateDataAssetTag.
- Support API UpdateTask.
- Support API UpdateWorkflow.
- Delete API ListDataQualityRuleTemplate.
- Update API AbolishDeployment: update param ProjectId.
- Update API AttachDataQualityRulesToEvaluationTask: update param DataQualityRuleIds.
- Update API CloneDataSource: update param CloneDataSourceName.
- Update API CloneDataSource: update param Id.
- Update API CreateAlertRule: update param TriggerCondition.
- Update API CreateDIAlarmRule: update param NotificationSettings.
- Update API CreateDIAlarmRule: update param TriggerConditions.
- Update API CreateDIAlarmRule: update response param.
- Update API CreateDIJob: add param Name.
- Update API CreateDIJob: update param JobName.
- Update API CreateDIJob: update response param.
- Update API CreateDataQualityEvaluationTask: update param DataQualityRules.
- Update API CreateDataQualityEvaluationTask: update param Description.
- Update API CreateDataQualityEvaluationTask: update param Name.
- Update API CreateDataQualityEvaluationTask: update param Notifications.
- Update API CreateDataQualityEvaluationTask: update param ProjectId.
- Update API CreateDataQualityEvaluationTask: update param Target.
- Update API CreateDataQualityRule: update param Description.
- Update API CreateDataQualityRule: update param Enabled.
- Update API CreateDataQualityRule: update param Name.
- Update API CreateDataQualityRule: update param ProjectId.
- Update API CreateDataQualityRule: update param SamplingConfig.
- Update API CreateDataQualityRule: update param Severity.
- Update API CreateDataQualityRule: update param TemplateCode.
- Update API CreateDataQualityRuleTemplate: update param Name.
- Update API CreateDataQualityRuleTemplate: update param ProjectId.
- Update API CreateDataQualityRuleTemplate: update param SamplingConfig.
- Update API CreateDataQualityRuleTemplate: update param VisibleScope.
- Update API CreateDeployment: update param ProjectId.
- Update API CreateFunction: update param ProjectId.
- Update API CreateFunction: update response param.
- Update API CreateNetwork: update response param.
- Update API CreateNode: update param ContainerId.
- Update API CreateNode: update param ProjectId.
- Update API CreateNode: update response param.
- Update API CreateProject: update response param.
- Update API CreateResource: update param ProjectId.
- Update API CreateResource: update response param.
- Update API CreateResourceGroup: add param AliyunResourceGroupId.
- Update API CreateResourceGroup: add param AliyunResourceTags.
- Update API CreateResourceGroup: add param AutoRenewEnabled.
- Update API CreateResourceGroup: delete param AutoRenew.
- Update API CreateRoute: update response param.
- Update API CreateWorkflowDefinition: update param ProjectId.
- Update API CreateWorkflowDefinition: update response param.
- Update API DeleteDIAlarmRule: add param Id.
- Update API DeleteDIAlarmRule: update param DIAlarmRuleId.
- Update API DeleteDIAlarmRule: update param DIJobId.
- Update API DeleteDIJob: add param Id.
- Update API DeleteDIJob: update param DIJobId.
- Update API DeleteDataQualityEvaluationTask: update param Id.
- Update API DeleteDataQualityEvaluationTask: update param ProjectId.
- Update API DeleteDataQualityRule: update param Id.
- Update API DeleteDataQualityRule: update param ProjectId.
- Update API DeleteDataQualityRuleTemplate: update param Code.
- Update API DeleteDataQualityRuleTemplate: update param ProjectId.
- Update API DeleteDataSource: update param Id.
- Update API DeleteFunction: update param Id.
- Update API DeleteFunction: update param ProjectId.
- Update API DeleteNode: update param Id.
- Update API DeleteNode: update param ProjectId.
- Update API DeleteResource: update param Id.
- Update API DeleteResource: update param ProjectId.
- Update API DeleteWorkflowDefinition: update param Id.
- Update API DeleteWorkflowDefinition: update param ProjectId.
- Update API DetachDataQualityRulesFromEvaluationTask: update param DataQualityRuleIds.
- Update API ExecDeploymentStage: update param ProjectId.
- Update API GetAlertRule: update response param.
- Update API GetDIJob: add param Id.
- Update API GetDIJob: update param DIJobId.
- Update API GetDIJob: update response param.
- Update API GetDIJobLog: add param Id.
- Update API GetDIJobLog: update param DIJobId.
- Update API GetDataQualityEvaluationTask: update param Id.
- Update API GetDataQualityEvaluationTask: update response param.
- Update API GetDataQualityEvaluationTaskInstance: update param Id.
- Update API GetDataQualityRule: update param Id.
- Update API GetDataQualityRule: update response param.
- Update API GetDataQualityRuleTemplate: update param Code.
- Update API GetDataQualityRuleTemplate: update response param.
- Update API GetDeployment: update param ProjectId.
- Update API GetDeployment: update response param.
- Update API GetFunction: update param Id.
- Update API GetFunction: update param ProjectId.
- Update API GetFunction: update response param.
- Update API GetNode: update param Id.
- Update API GetNode: update param ProjectId.
- Update API GetNode: update response param.
- Update API GetResource: update param Id.
- Update API GetResource: update param ProjectId.
- Update API GetResource: update response param.
- Update API GetResourceGroup: update response param.
- Update API GetTask: update response param.
- Update API GetTaskInstance: update response param.
- Update API GetWorkflowDefinition: update param Id.
- Update API GetWorkflowDefinition: update param ProjectId.
- Update API GetWorkflowDefinition: update response param.
- Update API ImportWorkflowDefinition: update param RegionId.
- Update API ImportWorkflowDefinition: update param ProjectId.
- Update API ImportWorkflowDefinition: update param Spec.
- Update API ListAlertRules: update response param.
- Update API ListDIAlarmRules: update response param.
- Update API ListDIJobs: update response param.
- Update API ListDataQualityEvaluationTaskInstances: update param ProjectId.
- Update API ListDataQualityEvaluationTaskInstances: update response param.
- Update API ListDataQualityEvaluationTasks: update param ProjectId.
- Update API ListDataQualityEvaluationTasks: update response param.
- Update API ListDataQualityResults: update param ProjectId.
- Update API ListDataQualityResults: update response param.
- Update API ListDataQualityRules: update param ProjectId.
- Update API ListDataQualityRules: update response param.
- Update API ListDataSourceSharedRules: update response param.
- Update API ListDataSources: update response param.
- Update API ListDeployments: update param ProjectId.
- Update API ListDeployments: update response param.
- Update API ListDownstreamTaskInstances: update response param.
- Update API ListDownstreamTasks: update response param.
- Update API ListFunctions: update param ProjectId.
- Update API ListFunctions: update response param.
- Update API ListNetworks: add param PageNumber.
- Update API ListNetworks: add param PageSize.
- Update API ListNetworks: add param SortBy.
- Update API ListNetworks: update response param.
- Update API ListNodeDependencies: update param Id.
- Update API ListNodeDependencies: update param ProjectId.
- Update API ListNodeDependencies: update response param.
- Update API ListNodes: update param ContainerId.
- Update API ListNodes: update param ProjectId.
- Update API ListNodes: update response param.
- Update API ListResourceGroups: add param AliyunResourceGroupId.
- Update API ListResourceGroups: add param AliyunResourceTags.
- Update API ListResourceGroups: add param PageNumber.
- Update API ListResourceGroups: add param PageSize.
- Update API ListResourceGroups: add param SortBy.
- Update API ListResourceGroups: update param Statuses.
- Update API ListResourceGroups: update response param.
- Update API ListResources: update param ProjectId.
- Update API ListResources: update response param.
- Update API ListRoutes: add param PageNumber.
- Update API ListRoutes: add param PageSize.
- Update API ListRoutes: add param SortBy.
- Update API ListRoutes: update response param.
- Update API ListTaskInstances: update response param.
- Update API ListTasks: add param Ids.
- Update API ListTasks: update response param.
- Update API ListUpstreamTaskInstances: update response param.
- Update API ListUpstreamTasks: update param ProjectEnv.
- Update API ListUpstreamTasks: update response param.
- Update API ListWorkflowDefinitions: update param ProjectId.
- Update API ListWorkflowDefinitions: update response param.
- Update API MoveFunction: update param Id.
- Update API MoveFunction: update param ProjectId.
- Update API MoveNode: update param Id.
- Update API MoveNode: update param ProjectId.
- Update API MoveResource: update param Id.
- Update API MoveResource: update param ProjectId.
- Update API MoveWorkflowDefinition: update param Id.
- Update API MoveWorkflowDefinition: update param ProjectId.
- Update API RenameFunction: update param Id.
- Update API RenameFunction: update param ProjectId.
- Update API RenameNode: update param Id.
- Update API RenameNode: update param ProjectId.
- Update API RenameResource: update param Id.
- Update API RenameResource: update param ProjectId.
- Update API RenameWorkflowDefinition: update param Id.
- Update API RenameWorkflowDefinition: update param ProjectId.
- Update API StartDIJob: add param Id.
- Update API StartDIJob: update param DIJobId.
- Update API StartDIJob: update param RealtimeStartSettings.
- Update API StopDIJob: add param Id.
- Update API StopDIJob: update param DIJobId.
- Update API TriggerSchedulerTaskInstance: add param EnvType.
- Update API UpdateAlertRule: update param TriggerCondition.
- Update API UpdateDIAlarmRule: add param Id.
- Update API UpdateDIAlarmRule: update param DIAlarmRuleId.
- Update API UpdateDIAlarmRule: update param DIJobId.
- Update API UpdateDIAlarmRule: update param NotificationSettings.
- Update API UpdateDIAlarmRule: update param TriggerConditions.
- Update API UpdateDIJob: add param Id.
- Update API UpdateDIJob: update param DIJobId.
- Update API UpdateDIJob: update param ResourceSettings.
- Update API UpdateDataQualityEvaluationTask: update param DataQualityRules.
- Update API UpdateDataQualityEvaluationTask: update param Description.
- Update API UpdateDataQualityEvaluationTask: update param Name.
- Update API UpdateDataQualityEvaluationTask: update param Notifications.
- Update API UpdateDataQualityEvaluationTask: update param Target.
- Update API UpdateDataQualityRule: delete param Target.
- Update API UpdateDataQualityRule: update param CheckingConfig.
- Update API UpdateDataQualityRule: update param Description.
- Update API UpdateDataQualityRule: update param Enabled.
- Update API UpdateDataQualityRule: update param Id.
- Update API UpdateDataQualityRule: update param Name.
- Update API UpdateDataQualityRule: update param ProjectId.
- Update API UpdateDataQualityRule: update param SamplingConfig.
- Update API UpdateDataQualityRule: update param Severity.
- Update API UpdateDataQualityRuleTemplate: update param Code.
- Update API UpdateDataQualityRuleTemplate: update param Name.
- Update API UpdateDataQualityRuleTemplate: update param SamplingConfig.
- Update API UpdateFunction: update param Id.
- Update API UpdateFunction: update param ProjectId.
- Update API UpdateNode: update param Id.
- Update API UpdateNode: update param ProjectId.
- Update API UpdateResource: update param Id.
- Update API UpdateResource: update param ProjectId.
- Update API UpdateResourceGroup: add param AliyunResourceGroupId.
- Update API UpdateTaskInstances: update param RegionId.
- Update API UpdateWorkflowDefinition: update param Id.
- Update API UpdateWorkflowDefinition: update param ProjectId.


2025-01-14 Version: 5.0.0
- Support API CreateDataAssetTag.
- Support API DeleteDataAssetTag.
- Support API ListDataAssetTags.
- Support API ListDataAssets.
- Support API ListDataQualityRuleTemplates.
- Support API TagDataAssets.
- Support API UnTagDataAssets.
- Support API UpdateDataAssetTag.
- Delete API ListDataQualityRuleTemplate.
- Update API AbolishDeployment: update param ProjectId.
- Update API AttachDataQualityRulesToEvaluationTask: update param DataQualityRuleIds.
- Update API CloneDataSource: update param CloneDataSourceName.
- Update API CloneDataSource: update param Id.
- Update API CreateAlertRule: update param TriggerCondition.
- Update API CreateDIAlarmRule: update param NotificationSettings.
- Update API CreateDIAlarmRule: update param TriggerConditions.
- Update API CreateDIAlarmRule: update response param.
- Update API CreateDIJob: add param Name.
- Update API CreateDIJob: update param JobName.
- Update API CreateDIJob: update response param.
- Update API CreateDataQualityEvaluationTask: update param DataQualityRules.
- Update API CreateDataQualityEvaluationTask: update param Description.
- Update API CreateDataQualityEvaluationTask: update param Name.
- Update API CreateDataQualityEvaluationTask: update param Notifications.
- Update API CreateDataQualityEvaluationTask: update param ProjectId.
- Update API CreateDataQualityEvaluationTask: update param Target.
- Update API CreateDataQualityRule: update param Description.
- Update API CreateDataQualityRule: update param Enabled.
- Update API CreateDataQualityRule: update param Name.
- Update API CreateDataQualityRule: update param ProjectId.
- Update API CreateDataQualityRule: update param SamplingConfig.
- Update API CreateDataQualityRule: update param Severity.
- Update API CreateDataQualityRule: update param TemplateCode.
- Update API CreateDataQualityRuleTemplate: update param Name.
- Update API CreateDataQualityRuleTemplate: update param ProjectId.
- Update API CreateDataQualityRuleTemplate: update param SamplingConfig.
- Update API CreateDataQualityRuleTemplate: update param VisibleScope.
- Update API CreateDeployment: update param ProjectId.
- Update API CreateFunction: update param ProjectId.
- Update API CreateFunction: update response param.
- Update API CreateNetwork: update response param.
- Update API CreateNode: update param ContainerId.
- Update API CreateNode: update param ProjectId.
- Update API CreateNode: update response param.
- Update API CreateProject: update response param.
- Update API CreateResource: update param ProjectId.
- Update API CreateResource: update response param.
- Update API CreateResourceGroup: add param AliyunResourceGroupId.
- Update API CreateResourceGroup: add param AliyunResourceTags.
- Update API CreateResourceGroup: add param AutoRenewEnabled.
- Update API CreateResourceGroup: delete param AutoRenew.
- Update API CreateRoute: update response param.
- Update API CreateWorkflowDefinition: update param ProjectId.
- Update API CreateWorkflowDefinition: update response param.
- Update API DeleteDIAlarmRule: add param Id.
- Update API DeleteDIAlarmRule: update param DIAlarmRuleId.
- Update API DeleteDIAlarmRule: update param DIJobId.
- Update API DeleteDIJob: add param Id.
- Update API DeleteDIJob: update param DIJobId.
- Update API DeleteDataQualityEvaluationTask: update param Id.
- Update API DeleteDataQualityEvaluationTask: update param ProjectId.
- Update API DeleteDataQualityRule: update param Id.
- Update API DeleteDataQualityRule: update param ProjectId.
- Update API DeleteDataQualityRuleTemplate: update param Code.
- Update API DeleteDataQualityRuleTemplate: update param ProjectId.
- Update API DeleteDataSource: update param Id.
- Update API DeleteFunction: update param Id.
- Update API DeleteFunction: update param ProjectId.
- Update API DeleteNode: update param Id.
- Update API DeleteNode: update param ProjectId.
- Update API DeleteResource: update param Id.
- Update API DeleteResource: update param ProjectId.
- Update API DeleteWorkflowDefinition: update param Id.
- Update API DeleteWorkflowDefinition: update param ProjectId.
- Update API DetachDataQualityRulesFromEvaluationTask: update param DataQualityRuleIds.
- Update API ExecDeploymentStage: update param ProjectId.
- Update API GetAlertRule: update response param.
- Update API GetDIJob: add param Id.
- Update API GetDIJob: update param DIJobId.
- Update API GetDIJob: update response param.
- Update API GetDIJobLog: add param Id.
- Update API GetDIJobLog: update param DIJobId.
- Update API GetDataQualityEvaluationTask: update param Id.
- Update API GetDataQualityEvaluationTaskInstance: update param Id.
- Update API GetDataQualityRule: update param Id.
- Update API GetDataQualityRule: update response param.
- Update API GetDataQualityRuleTemplate: update param Code.
- Update API GetDataQualityRuleTemplate: update response param.
- Update API GetDeployment: update param ProjectId.
- Update API GetDeployment: update response param.
- Update API GetFunction: update param Id.
- Update API GetFunction: update param ProjectId.
- Update API GetFunction: update response param.
- Update API GetNode: update param Id.
- Update API GetNode: update param ProjectId.
- Update API GetNode: update response param.
- Update API GetResource: update param Id.
- Update API GetResource: update param ProjectId.
- Update API GetResource: update response param.
- Update API GetResourceGroup: update response param.
- Update API GetTask: update response param.
- Update API GetWorkflowDefinition: update param Id.
- Update API GetWorkflowDefinition: update param ProjectId.
- Update API GetWorkflowDefinition: update response param.
- Update API ImportWorkflowDefinition: update param RegionId.
- Update API ImportWorkflowDefinition: update param ProjectId.
- Update API ImportWorkflowDefinition: update param Spec.
- Update API ListAlertRules: update response param.
- Update API ListDIAlarmRules: update response param.
- Update API ListDIJobs: update response param.
- Update API ListDataQualityEvaluationTaskInstances: update param ProjectId.
- Update API ListDataQualityEvaluationTaskInstances: update response param.
- Update API ListDataQualityEvaluationTasks: update param ProjectId.
- Update API ListDataQualityEvaluationTasks: update response param.
- Update API ListDataQualityResults: update param ProjectId.
- Update API ListDataQualityResults: update response param.
- Update API ListDataQualityRules: update param ProjectId.
- Update API ListDataQualityRules: update response param.
- Update API ListDataSourceSharedRules: update response param.
- Update API ListDataSources: update response param.
- Update API ListDeployments: update param ProjectId.
- Update API ListDeployments: update response param.
- Update API ListDownstreamTaskInstances: update response param.
- Update API ListDownstreamTasks: update response param.
- Update API ListFunctions: update param ProjectId.
- Update API ListFunctions: update response param.
- Update API ListNetworks: add param PageNumber.
- Update API ListNetworks: add param PageSize.
- Update API ListNetworks: add param SortBy.
- Update API ListNetworks: update response param.
- Update API ListNodeDependencies: update param Id.
- Update API ListNodeDependencies: update param ProjectId.
- Update API ListNodeDependencies: update response param.
- Update API ListNodes: update param ContainerId.
- Update API ListNodes: update param ProjectId.
- Update API ListNodes: update response param.
- Update API ListResourceGroups: add param AliyunResourceGroupId.
- Update API ListResourceGroups: add param AliyunResourceTags.
- Update API ListResourceGroups: add param PageNumber.
- Update API ListResourceGroups: add param PageSize.
- Update API ListResourceGroups: add param SortBy.
- Update API ListResourceGroups: update param Statuses.
- Update API ListResourceGroups: update response param.
- Update API ListResources: update param ProjectId.
- Update API ListResources: update response param.
- Update API ListRoutes: add param PageNumber.
- Update API ListRoutes: add param PageSize.
- Update API ListRoutes: add param SortBy.
- Update API ListRoutes: update response param.
- Update API ListTasks: update response param.
- Update API ListUpstreamTaskInstances: update response param.
- Update API ListUpstreamTasks: update param ProjectEnv.
- Update API ListUpstreamTasks: update response param.
- Update API ListWorkflowDefinitions: update param ProjectId.
- Update API ListWorkflowDefinitions: update response param.
- Update API MoveFunction: update param Id.
- Update API MoveFunction: update param ProjectId.
- Update API MoveNode: update param Id.
- Update API MoveNode: update param ProjectId.
- Update API MoveResource: update param Id.
- Update API MoveResource: update param ProjectId.
- Update API MoveWorkflowDefinition: update param Id.
- Update API MoveWorkflowDefinition: update param ProjectId.
- Update API RenameFunction: update param Id.
- Update API RenameFunction: update param ProjectId.
- Update API RenameNode: update param Id.
- Update API RenameNode: update param ProjectId.
- Update API RenameResource: update param Id.
- Update API RenameResource: update param ProjectId.
- Update API RenameWorkflowDefinition: update param Id.
- Update API RenameWorkflowDefinition: update param ProjectId.
- Update API StartDIJob: add param Id.
- Update API StartDIJob: update param DIJobId.
- Update API StartDIJob: update param RealtimeStartSettings.
- Update API StopDIJob: add param Id.
- Update API StopDIJob: update param DIJobId.
- Update API TriggerSchedulerTaskInstance: add param EnvType.
- Update API UpdateAlertRule: update param TriggerCondition.
- Update API UpdateDIAlarmRule: add param Id.
- Update API UpdateDIAlarmRule: update param DIAlarmRuleId.
- Update API UpdateDIAlarmRule: update param DIJobId.
- Update API UpdateDIAlarmRule: update param NotificationSettings.
- Update API UpdateDIAlarmRule: update param TriggerConditions.
- Update API UpdateDIJob: add param Id.
- Update API UpdateDIJob: update param DIJobId.
- Update API UpdateDIJob: update param ResourceSettings.
- Update API UpdateDataQualityEvaluationTask: update param DataQualityRules.
- Update API UpdateDataQualityEvaluationTask: update param Description.
- Update API UpdateDataQualityEvaluationTask: update param Name.
- Update API UpdateDataQualityEvaluationTask: update param Notifications.
- Update API UpdateDataQualityEvaluationTask: update param Target.
- Update API UpdateDataQualityRule: update param CheckingConfig.
- Update API UpdateDataQualityRule: update param Description.
- Update API UpdateDataQualityRule: update param Enabled.
- Update API UpdateDataQualityRule: update param Id.
- Update API UpdateDataQualityRule: update param Name.
- Update API UpdateDataQualityRule: update param ProjectId.
- Update API UpdateDataQualityRule: update param SamplingConfig.
- Update API UpdateDataQualityRule: update param Severity.
- Update API UpdateDataQualityRule: update param Target.
- Update API UpdateDataQualityRuleTemplate: update param Code.
- Update API UpdateDataQualityRuleTemplate: update param Name.
- Update API UpdateDataQualityRuleTemplate: update param SamplingConfig.
- Update API UpdateFunction: update param Id.
- Update API UpdateFunction: update param ProjectId.
- Update API UpdateNode: update param Id.
- Update API UpdateNode: update param ProjectId.
- Update API UpdateResource: update param Id.
- Update API UpdateResource: update param ProjectId.
- Update API UpdateResourceGroup: add param AliyunResourceGroupId.
- Update API UpdateWorkflowDefinition: update param Id.
- Update API UpdateWorkflowDefinition: update param ProjectId.


2024-12-12 Version: 4.0.0
- Update API UpdateDIJob: update param ResourceSettings.


2024-12-04 Version: 3.1.0
- Support API AttachDataQualityRulesToEvaluationTask.
- Support API CreateDataQualityEvaluationTask.
- Support API CreateDataQualityEvaluationTaskInstance.
- Support API CreateDataQualityRule.
- Support API CreateDataQualityRuleTemplate.
- Support API DeleteDataQualityEvaluationTask.
- Support API DeleteDataQualityRule.
- Support API DeleteDataQualityRuleTemplate.
- Support API DetachDataQualityRulesFromEvaluationTask.
- Support API GetDataQualityEvaluationTask.
- Support API GetDataQualityEvaluationTaskInstance.
- Support API GetDataQualityRule.
- Support API GetDataQualityRuleTemplate.
- Support API ListDataQualityRuleTemplate.
- Support API UpdateDataQualityEvaluationTask.
- Support API UpdateDataQualityRule.
- Support API UpdateDataQualityRuleTemplate.
- Update API ListDataQualityRules: update response param.


2024-11-21 Version: 3.0.0
- Support API CreateAlertRule.
- Support API DeleteAlertRule.
- Support API GetAlertRule.
- Support API ListAlertRules.
- Support API UpdateAlertRule.
- Update API GetTask: update response param.
- Update API GetTaskInstance: update response param.
- Update API ListDataQualityEvaluationTaskInstances: update response param.
- Update API ListDataQualityEvaluationTasks: update response param.
- Update API ListDataQualityResults: update response param.
- Update API ListDataQualityRules: update response param.
- Update API ListDownstreamTaskInstances: update response param.
- Update API ListDownstreamTasks: update response param.
- Update API ListTaskInstances: add param TriggerRecurrence.
- Update API ListTaskInstances: add param TriggerType.
- Update API ListTaskInstances: update param TaskType.
- Update API ListTaskInstances: update response param.
- Update API ListTasks: update response param.
- Update API ListUpstreamTaskInstances: update response param.
- Update API ListUpstreamTasks: update response param.


2024-10-30 Version: 2.1.1
- Generated python 2024-05-18 for dataworks-public.

2024-10-28 Version: 2.1.0
- Support API CreateProjectMember.
- Support API DeleteProjectMember.
- Support API DeleteTask.
- Support API GetProjectMember.
- Support API GetTask.
- Support API GetTaskInstance.
- Support API GetTaskInstanceLog.
- Support API GrantMemberProjectRoles.
- Support API ListDataQualityEvaluationTaskInstances.
- Support API ListDataQualityEvaluationTasks.
- Support API ListDataQualityResults.
- Support API ListDataQualityRules.
- Support API ListDownstreamTaskInstances.
- Support API ListDownstreamTasks.
- Support API ListProjectMembers.
- Support API ListTaskInstanceOperationLogs.
- Support API ListTaskInstances.
- Support API ListTaskOperationLogs.
- Support API ListTasks.
- Support API ListUpstreamTaskInstances.
- Support API ListUpstreamTasks.
- Support API RemoveTaskInstanceDependencies.
- Support API RerunTaskInstances.
- Support API ResumeTaskInstances.
- Support API RevokeMemberProjectRoles.
- Support API SetSuccessTaskInstances.
- Support API StopTaskInstances.
- Support API SuspendTaskInstances.
- Support API TriggerSchedulerTaskInstance.
- Support API UpdateTaskInstances.
- Update API ListDIJobs: update response param.


2024-10-18 Version: 2.0.0
- Support API AssociateProjectToResourceGroup.
- Support API CloneDataSource.
- Support API CreateDIAlarmRule.
- Support API CreateDIJob.
- Support API CreateDataSource.
- Support API CreateDataSourceSharedRule.
- Support API CreateNetwork.
- Support API CreateProject.
- Support API CreateResourceGroup.
- Support API CreateRoute.
- Support API DeleteDIAlarmRule.
- Support API DeleteDIJob.
- Support API DeleteDataSource.
- Support API DeleteDataSourceSharedRule.
- Support API DeleteNetwork.
- Support API DeleteProject.
- Support API DeleteResourceGroup.
- Support API DeleteRoute.
- Support API DissociateProjectFromResourceGroup.
- Support API GetDIJob.
- Support API GetDIJobLog.
- Support API GetDataSource.
- Support API GetJobStatus.
- Support API GetNetwork.
- Support API GetProject.
- Support API GetProjectRole.
- Support API GetResourceGroup.
- Support API GetRoute.
- Support API ImportWorkflowDefinition.
- Support API ListDIAlarmRules.
- Support API ListDIJobEvents.
- Support API ListDIJobMetrics.
- Support API ListDIJobRunDetails.
- Support API ListDIJobs.
- Support API ListDataSourceSharedRules.
- Support API ListDataSources.
- Support API ListNetworks.
- Support API ListProjectRoles.
- Support API ListProjects.
- Support API ListResourceGroups.
- Support API ListRoutes.
- Support API StartDIJob.
- Support API StopDIJob.
- Support API UpdateDIAlarmRule.
- Support API UpdateDIJob.
- Support API UpdateDataSource.
- Support API UpdateProject.
- Support API UpdateResourceGroup.
- Support API UpdateRoute.
- Update API ListNodes: add param Recurrence.
- Update API ListNodes: delete param Rerurrence.


2024-10-10 Version: 1.1.0
- Support API CloneDataSource.
- Support API CreateDIJob.
- Support API CreateDataSource.
- Support API CreateDataSourceSharedRule.
- Support API CreateProject.
- Support API DeleteDIJob.
- Support API DeleteDataSource.
- Support API DeleteDataSourceSharedRule.
- Support API DeleteProject.
- Support API GetDIJob.
- Support API GetDIJobLog.
- Support API GetDataSource.
- Support API GetProject.
- Support API ListDIJobEvents.
- Support API ListDIJobMetrics.
- Support API ListDIJobs.
- Support API ListDataSourceSharedRules.
- Support API ListDataSources.
- Support API ListProjects.
- Support API StartDIJob.
- Support API UpdateDIJob.
- Support API UpdateDataSource.
- Support API UpdateProject.


2024-09-19 Version: 1.0.0
- Generated python 2024-05-18 for dataworks-public.

