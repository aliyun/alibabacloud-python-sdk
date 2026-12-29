2026-12-29 Version: 9.8.6
- Update API DescribeCostRules: add request parameters ModelPrefix.


2026-12-25 Version: 9.8.5
- Update API CreateApplication: add response parameters Body.ModelSpaceName.


2026-12-25 Version: 9.8.4
- Update API CreateKnowledgeBase: add request parameters Administrators.
- Update API CreateKnowledgeBase: add request parameters EmbeddingDimension.
- Update API CreateKnowledgeBase: add request parameters EmbeddingModel.
- Update API CreateKnowledgeBase: add request parameters IndexMode.
- Update API CreateKnowledgeBase: add request parameters RerankModel.
- Update API CreateKnowledgeBase: add request parameters ShardingStrategyConfig.
- Update API CreateKnowledgeBase: add request parameters StagingEnabled.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.Administrators.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.EmbeddingDimension.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.EmbeddingModel.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.IndexMode.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.InheritSpaceStrategy.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.RerankModel.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.ShardingStrategyConfig.
- Update API DescribeKnowledgeBaseAttribute: add response parameters Body.StagingEnabled.
- Update API UpdateKnowledgeBase: add request parameters Administrators.
- Update API UpdateKnowledgeBase: add request parameters InheritSpaceStrategy.
- Update API UpdateKnowledgeBase: add request parameters ShardingStrategyConfig.
- Update API UpdateKnowledgeBase: add request parameters StagingEnabled.
- Update API UpdateKnowledgeSpace: add request parameters EmbeddingDimension.
- Update API UpdateKnowledgeSpace: add request parameters EmbeddingModel.


2026-12-22 Version: 9.8.3
- Update API DescribeApikeyAttribute: add response parameters Body.Items.$.Consumer.BudgetLimit.
- Update API DescribeApikeyAttribute: add response parameters Body.Items.$.Consumer.BudgetRemaining.
- Update API DescribeApikeyAttribute: add response parameters Body.Items.$.Consumer.BudgetUsed.
- Update API DescribeApikeyAttribute: add response parameters Body.Items.$.Consumer.ExpireTime.


2026-12-18 Version: 9.8.2
- Update API CreateNetworkChannel: add request parameters EndpointId.
- Update API CreateNetworkChannel: add request parameters RebuildIfExists.
- Update API DescribeNetworkChannel: add response parameters Body.ChannelInfos.$.ChannelStatus.
- Update API DescribeNetworkChannel: add response parameters Body.ChannelInfos.$.EndpointId.


2026-12-16 Version: 9.8.1
- Update API CreateBatchConsumer: add request parameters ExpireTime.
- Update API CreateBatchConsumer: add request parameters Points.


2026-12-15 Version: 9.8.0
- Support API DescribeDBClusterBranches.


2026-12-10 Version: 9.7.0
- Support API DescribeModelClassList.
- Update API CreateAIDBCluster: add request parameters ContainerEnv.
- Update API CreateAIDBCluster: add request parameters DeployForm.
- Update API CreateAIDBCluster: add request parameters DirectCommand.
- Update API CreateAIDBCluster: add request parameters DisplayModelName.
- Update API CreateApplication: add request parameters ShouldUseModelSpace.
- Update API CreateApplication: add response parameters Body.UseModelSpace.
- Update API DescribeAIDBClusterAttribute: add request parameters ModelSpaceName.
- Update API DescribeAIDBClusterAttribute: add request parameters PageNumber.
- Update API DescribeAIDBClusterAttribute: add request parameters PageSize.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.BaseModelName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ContainerEnv.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.CustomModelName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.CustomOssBucketName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.CustomOssBucketPath.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DeployForm.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DirectCommand.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DisplayModelName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.EngineMetricCollectEnabled.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.GpuMetricCollectEnabled.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ImageName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.Items.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ModelId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ModelParams.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.OssPath.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.PfsInstanceId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.PfsPath.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.PublicWeightId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.SecurityIPGroups.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.Source.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.SupportedApis.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ContainerEnv.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.CurrentCapacity.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.CustomModelName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DBInstanceClass.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DBInstanceStatus.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DBInstanceStatusDesc.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DedicatedHostModel.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DeployForm.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DirectCommand.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.DisplayModelName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ImageName.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ModelId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ModelParams.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ModelType.
- Update API DescribeAvailableModels: add request parameters DeployForm.
- Update API DescribeAvailableModels: add request parameters ModelName.
- Update API DescribeAvailableModels: add request parameters PricingOnly.
- Update API DescribeAvailableModels: add request parameters TuneArch.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.BaseModelName.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.CommandPreview.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.CustomOssBucketName.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.CustomOssBucketPath.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.DefaultModelInputRange.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ModelId.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ModelInputRanges.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ModelSpec.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.PfsInstanceId.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.PfsPath.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.PublicWeightId.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.RegionId.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.RegistrationVersion.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.Source.
- Update API ModifyAIDBClusterModel: add request parameters CustomOssBucketName.
- Update API ModifyAIDBClusterModel: add request parameters CustomOssBucketPath.
- Update API ModifyAIDBClusterModel: add request parameters DirectCommand.
- Update API ModifyAIDBClusterModel: add request parameters EnvironmentVariables.
- Update API ModifyAIDBClusterModel: add request parameters ExpectedRegistrationVersion.
- Update API ModifyAIDBClusterModel: add request parameters RegistryPassword.
- Update API ModifyAIDBClusterModel: add request parameters RegistryUsername.
- Update API ModifyAIDBClusterModel: add request parameters RemoveEnvironmentVariables.
- Update API ModifyAIDBClusterModel: add request parameters ResetInstanceOverride.
- Update API ModifyAIDBClusterModel: add request parameters Scope.
- Update API ModifyAIDBClusterModel: add request parameters UserImage.
- Update API ModifyAIDBClusterModel: add response parameters Body.EnvironmentVariableRemovals.
- Update API ModifyAIDBClusterModel: add response parameters Body.EnvironmentVariableUpserts.
- Update API ModifyAIDBClusterModel: add response parameters Body.HeadDiffs.
- Update API ModifyAIDBClusterModel: add response parameters Body.PreserveHeadPod.
- Update API ModifyAIDBClusterModel: add response parameters Body.PreviewSummary.
- Update API ModifyAIDBClusterModel: add response parameters Body.ServedModelNameChanged.
- Update API ModifyAIDBClusterModel: add response parameters Body.UpdateStrategy.
- Update API ModifyAIDBClusterModel: add response parameters Body.WorkerDiffs.
- Update API RegisterAIDBClusterCustomModel: add request parameters BaseModel.
- Update API RegisterAIDBClusterCustomModel: add request parameters PfsInstanceId.
- Update API RegisterAIDBClusterCustomModel: add request parameters PfsPath.
- Update API RegisterAIDBClusterCustomModel: add request parameters PublicWeightId.
- Update API RegisterAIDBClusterCustomModel: add request parameters Source.
- Update API RegisterAIDBClusterCustomModel: add response parameters Body.PfsInstanceId.
- Update API RegisterAIDBClusterCustomModel: add response parameters Body.PfsPath.
- Update API RegisterAIDBClusterCustomModel: add response parameters Body.PublicWeightId.
- Update API RegisterAIDBClusterCustomModel: add response parameters Body.Source.
- Update API ResizeAIDBClusterModel: add response parameters Body.PlannedCapacity.
- Update API ResizeAIDBClusterModel: add response parameters Body.PricingPreview.


2026-12-01 Version: 9.6.0
- Generated python 2017-08-01 for polardb.

2026-11-25 Version: 9.5.3
- Generated python 2017-08-01 for polardb.

2026-11-24 Version: 9.5.2
- Update API CreateCostRule: add request parameters BypassQuotaCheck.
- Update API CreateCostRule: add request parameters InputTokenTier.
- Update API CreateCostRule: add response parameters Body.AffectedModelApiIds.
- Update API CreateCostRule: add response parameters Body.CacheCostPointsPerMillion.
- Update API CreateCostRule: add response parameters Body.CacheCreationCostPointsPerMillion.
- Update API CreateCostRule: add response parameters Body.EffectiveEndTime.
- Update API CreateCostRule: add response parameters Body.EffectiveStartTime.
- Update API CreateCostRule: add response parameters Body.EffectiveTargetType.
- Update API CreateCostRule: add response parameters Body.EffectiveTargetValue.
- Update API CreateCostRule: add response parameters Body.ExplicitCacheCostPointsPerMillion.
- Update API CreateCostRule: add response parameters Body.GmtCreated.
- Update API CreateCostRule: add response parameters Body.GmtModified.
- Update API CreateCostRule: add response parameters Body.GwClusterId.
- Update API CreateCostRule: add response parameters Body.ImageCostPointsPerCount.
- Update API CreateCostRule: add response parameters Body.InputCostPointsPerMillion.
- Update API CreateCostRule: add response parameters Body.InputTokenTier.
- Update API CreateCostRule: add response parameters Body.InputTokenTiers.
- Update API CreateCostRule: add response parameters Body.ModelName.
- Update API CreateCostRule: add response parameters Body.ModelServiceId.
- Update API CreateCostRule: add response parameters Body.ModelServiceName.
- Update API CreateCostRule: add response parameters Body.OutputCostPointsPerMillion.
- Update API CreateCostRule: add response parameters Body.VideoCostPointsPerSecond.
- Update API CreateModelApi: add request parameters ModelMappings.
- Update API CreateModelApi: add request parameters ModelRouting.
- Update API CreateModelApi: add response parameters Body.Category.
- Update API CreateModelApi: add response parameters Body.GmtCreated.
- Update API CreateModelApi: add response parameters Body.GmtModified.
- Update API CreateModelApi: add response parameters Body.ModelMappings.
- Update API CreateModelApi: add response parameters Body.Name.
- Update API CreateModelApi: add response parameters Body.PathPrefix.
- Update API CreateModelApi: add response parameters Body.Protocol.
- Update API CreateModelApi: add response parameters Body.RouteRules.
- Update API DeleteCostRule: add response parameters Body.AffectedModelApiIds.
- Update API DeleteCostRule: add response parameters Body.Success.
- Update API DescribeCostRules: add response parameters Body.TotalPages.
- Update API DescribeGatewayAttribute: add response parameters Body.AutoExpireTime.
- Update API DescribeGatewayAttribute: add response parameters Body.SmartRoutingEnabled.
- Update API DescribeGatewayList: add response parameters Body.Items.$.AutoExpireTime.
- Update API DescribeGatewayList: add response parameters Body.Items.$.SmartRoutingEnabled.
- Update API DescribeModelApis: add response parameters Body.TotalPages.
- Update API DescribeModelApis: add response parameters Body.Items.$.CustinsName.
- Update API DescribeModelApis: add response parameters Body.Items.$.GmtModified.
- Update API DescribeModelApis: add response parameters Body.Items.$.ModelMappings.
- Update API DescribeModelApis: add response parameters Body.Items.$.ModelRouting.
- Update API ModifyCostRule: add request parameters BypassQuotaCheck.
- Update API ModifyCostRule: add response parameters Body.AffectedModelApiIds.
- Update API ModifyCostRule: add response parameters Body.CacheCostPointsPerMillion.
- Update API ModifyCostRule: add response parameters Body.CacheCreationCostPointsPerMillion.
- Update API ModifyCostRule: add response parameters Body.EffectiveEndTime.
- Update API ModifyCostRule: add response parameters Body.EffectiveStartTime.
- Update API ModifyCostRule: add response parameters Body.EffectiveTargetType.
- Update API ModifyCostRule: add response parameters Body.EffectiveTargetValue.
- Update API ModifyCostRule: add response parameters Body.ExplicitCacheCostPointsPerMillion.
- Update API ModifyCostRule: add response parameters Body.GmtCreated.
- Update API ModifyCostRule: add response parameters Body.GmtModified.
- Update API ModifyCostRule: add response parameters Body.GwClusterId.
- Update API ModifyCostRule: add response parameters Body.ImageCostPointsPerCount.
- Update API ModifyCostRule: add response parameters Body.InputCostPointsPerMillion.
- Update API ModifyCostRule: add response parameters Body.InputTokenTier.
- Update API ModifyCostRule: add response parameters Body.InputTokenTiers.
- Update API ModifyCostRule: add response parameters Body.ModelName.
- Update API ModifyCostRule: add response parameters Body.ModelServiceId.
- Update API ModifyCostRule: add response parameters Body.ModelServiceName.
- Update API ModifyCostRule: add response parameters Body.OutputCostPointsPerMillion.
- Update API ModifyCostRule: add response parameters Body.VideoCostPointsPerSecond.
- Update API ModifyModelApi: add request parameters ModelMappings.
- Update API ModifyModelApi: add request parameters ModelRouting.
- Update API ModifyModelApi: add request parameters Name.
- Update API ModifyModelApi: add response parameters Body.Category.
- Update API ModifyModelApi: add response parameters Body.GmtCreated.
- Update API ModifyModelApi: add response parameters Body.GmtModified.
- Update API ModifyModelApi: add response parameters Body.ModelMappings.
- Update API ModifyModelApi: add response parameters Body.ModelRouting.
- Update API ModifyModelApi: add response parameters Body.Name.
- Update API ModifyModelApi: add response parameters Body.PathPrefix.
- Update API ModifyModelApi: add response parameters Body.Protocol.
- Update API ModifyModelApi: add response parameters Body.RouteRules.
- Update API ModifyModelApi: add response parameters Body.Status.


2026-11-19 Version: 9.5.1
- Update API CreateKnowledgeSpace: add request parameters AutoCreateMcpInstance.
- Update API CreateKnowledgeSpace: add request parameters DryRun.


2026-11-18 Version: 9.5.0
- Support API DescribeAgenticDBPerformance.


2026-11-12 Version: 9.4.0
- Support API ModifyApplicationSSL.
- Update API CreateAgenticDBProject: add request parameters ZoneId.
- Update API DescribeDBClusterAccessWhitelist: add response parameters Body.ProjectItems.
- Update API ModifyDBClusterAccessWhitelist: add request parameters ProjectId.
- Update API SearchMemories: add request parameters MemoryId.
- Update API SearchMemories: add response parameters Body.Results.$.Event.
- Update API SearchMemories: add response parameters Body.Results.$.Input.
- Update API SearchMemories: add response parameters Body.Results.$.MemoryId.
- Update API SearchMemories: add response parameters Body.Results.$.NewMemory.
- Update API SearchMemories: add response parameters Body.Results.$.OldMemory.
- Update API SearchMemories: add response parameters Body.Results.$.UpdateCount.


2026-11-06 Version: 9.3.3
- Generated python 2017-08-01 for polardb.

2026-11-06 Version: 9.3.2
- Generated python 2017-08-01 for polardb.

2026-11-03 Version: 9.2.3
- Update API CreateAgenticDBTenantApiKey: add request parameters TenantId.
- Update API CreateBatchTask: add request parameters InstanceParams.
- Update API DescribeAgenticDBProjects: add response parameters Body.Items.$.BranchCount.
- Update API InstallPolarClawSkill: add request parameters AgentId.
- Update API InstallPolarClawSkill: add request parameters Scope.
- Update API InstallPolarClawSkill: add response parameters Body.Operation.
- Update API InstallPolarClawSkill: add response parameters Body.State.
- Update API InstallPolarClawSkill: add response parameters Body.TaskId.
- Update API SearchPolarClawSkills: add request parameters Exact.
- Update API SearchPolarClawSkills: add request parameters Source.


2026-11-03 Version: 9.2.3
- Update API CreateAgenticDBTenantApiKey: add request parameters TenantId.
- Update API CreateBatchTask: add request parameters InstanceParams.
- Update API DescribeAgenticDBProjects: add response parameters Body.Items.$.BranchCount.
- Update API InstallPolarClawSkill: add request parameters AgentId.
- Update API InstallPolarClawSkill: add request parameters Scope.
- Update API InstallPolarClawSkill: add response parameters Body.Operation.
- Update API InstallPolarClawSkill: add response parameters Body.State.
- Update API InstallPolarClawSkill: add response parameters Body.TaskId.
- Update API SearchPolarClawSkills: add request parameters Exact.
- Update API SearchPolarClawSkills: add request parameters Source.


2026-10-26 Version: 9.2.1
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.PolarAIEmbedderInstanceId.
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.PolarAILlmInstanceId.
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.PolarAIRerankerInstanceId.
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.PolarAIVlInstanceId.


2026-10-21 Version: 9.0.2
- Update API CreateApplication: add request parameters MemApplicationSpec.PolarAIEmbedderInstanceId.
- Update API CreateApplication: add request parameters MemApplicationSpec.PolarAIGraphLlmInstanceId.
- Update API CreateApplication: add request parameters MemApplicationSpec.PolarAILlmInstanceId.
- Update API CreateApplication: add request parameters MemApplicationSpec.PolarAIRerankerInstanceId.


2026-10-19 Version: 9.0.1
- Update API DescribeKnowledgeBaseAnswer: add response parameters Body.Sources.$.SourceUri.
- Update API DescribeKnowledgeBaseFileShards: add response parameters Body.Shards.$.SourceUri.
- Update API RetrievalKnowledgeBase: add response parameters Body.Results.$.SourceUri.


2026-10-19 Version: 9.0.0
- Support API ResizeAIDBClusterModel.
- Update API CreateAIDBCluster: add request parameters Capacity.
- Update API CreateApplication: add request parameters MemApplicationSpec.MemoryType.
- Update API CreateApplication: add request parameters MemApplicationSpec.VisualEmbedderModel.
- Update API CreateApplication: add request parameters MemApplicationSpec.VisualEmbedderModelDimension.
- Update API CreateApplication: add request parameters MemApplicationSpec.VisualLlmModalities.
- Update API CreateApplication: add request parameters MemApplicationSpec.VisualLlmModel.
- Update API DeleteAIDBClusterCustomModel: delete request parameters DBClusterId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.Command.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.CurrentCapacity.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.Command.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.LogIndex.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ModelSpaceName.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.MemoryType.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.MultimodalEnabled.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.VisualEmbedderDimensions.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.VisualEmbedderModelName.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.VisualLlmModalities.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.VisualLlmModelName.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ContainerEnv.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.CustomImageSource.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.DBInstanceClass.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.DirectCommand.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ImageImportStatus.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ImageName.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.InferenceEngine.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.ModelParams.
- Update API RegisterAIDBClusterCustomModel: add request parameters ContainerEnv.
- Update API RegisterAIDBClusterCustomModel: add request parameters DBInstanceClass.
- Update API RegisterAIDBClusterCustomModel: add request parameters DirectCommand.
- Update API RegisterAIDBClusterCustomModel: add request parameters ImageName.
- Update API RegisterAIDBClusterCustomModel: add request parameters InferenceEngine.
- Update API RegisterAIDBClusterCustomModel: add request parameters ModelParams.
- Update API RegisterAIDBClusterCustomModel: add request parameters RegistryPassword.
- Update API RegisterAIDBClusterCustomModel: add request parameters RegistryUsername.
- Update API RegisterAIDBClusterCustomModel: add response parameters Body.ImageImportStatus.
- Update API RegisterAIDBClusterCustomModel: delete request parameters DBClusterId.


2026-10-14 Version: 8.5.0
- Support API DescribeKBSyncLinkAttribute.
- Update API CreateCostRule: add request parameters CacheCreationCostPointsPerMillion.
- Update API CreateCostRule: add request parameters EffectiveStartTime.
- Update API CreateCostRule: add request parameters ExplicitCacheCostPointsPerMillion.
- Update API CreateCostRule: add request parameters ImageCostPointsPerCount.
- Update API CreateCostRule: add request parameters InputTokenTiers.
- Update API CreateCostRule: add request parameters VideoCostPointsPerSecond.
- Update API CreateKBSyncLink: add request parameters FeishuChatMemberStaleTtlSeconds.
- Update API CreateKBSyncLink: add request parameters UserRefreshToken.
- Update API DescribeApplicationAttribute: add response parameters Body.PolarClawApplicationAttribute.
- Update API DescribeCostRules: add request parameters CostRuleId.
- Update API DescribeCostRules: add request parameters InputTokenTier.
- Update API DescribeCostRules: add response parameters Body.Items.$.CacheCreationCostPointsPerMillion.
- Update API DescribeCostRules: add response parameters Body.Items.$.EffectiveEndTime.
- Update API DescribeCostRules: add response parameters Body.Items.$.EffectiveStartTime.
- Update API DescribeCostRules: add response parameters Body.Items.$.ExplicitCacheCostPointsPerMillion.
- Update API DescribeCostRules: add response parameters Body.Items.$.ImageCostPointsPerCount.
- Update API DescribeCostRules: add response parameters Body.Items.$.InputTokenTier.
- Update API DescribeCostRules: add response parameters Body.Items.$.InputTokenTiers.
- Update API DescribeCostRules: add response parameters Body.Items.$.ModelServiceName.
- Update API DescribeCostRules: add response parameters Body.Items.$.VideoCostPointsPerSecond.
- Update API ModifyCostRule: add request parameters CacheCreationCostPointsPerMillion.
- Update API ModifyCostRule: add request parameters ExplicitCacheCostPointsPerMillion.
- Update API ModifyCostRule: add request parameters ImageCostPointsPerCount.
- Update API ModifyCostRule: add request parameters InputTokenTiers.
- Update API ModifyCostRule: add request parameters VideoCostPointsPerSecond.
- Update API UpdateKBSyncLink: add request parameters FeishuChatMemberStaleTtlSeconds.
- Update API UpdateKBSyncLink: add request parameters UserRefreshToken.


2026-09-23 Version: 8.4.3
- Update API CreateNetworkChannel: add request parameters SecurityGroupId.
- Update API DescribeNetworkChannel: add response parameters Body.ChannelInfos.$.EniId.


2026-09-21 Version: 8.4.2
- Update API CreateApplication: add request parameters AgenticDBClusterId.


2026-09-16 Version: 8.4.0
- Support API DeleteAIDBClusterCustomModel.
- Support API ModifyAIDBClusterModel.
- Support API RegisterAIDBClusterCustomModel.


2026-09-11 Version: 8.3.1
- Update API DescribeApplications: add response parameters Body.Items.$.BranchId.


2026-09-01 Version: 8.2.1
- Update API CreateKBSyncLink: add request parameters McpEndpoint.
- Update API CreateKBSyncLink: add request parameters SheetMcpEndpoint.
- Update API CreateKBSyncLink: add request parameters UserId.
- Update API UpdateKBSyncLink: add request parameters ClientId.
- Update API UpdateKBSyncLink: add request parameters ClientSecret.
- Update API UpdateKBSyncLink: add request parameters McpEndpoint.
- Update API UpdateKBSyncLink: add request parameters SheetMcpEndpoint.
- Update API UpdateKBSyncLink: add request parameters SyncEnabled.
- Update API UpdateKBSyncLink: add request parameters UserId.


2026-09-01 Version: 8.2.0
- Support API AnswerKnowledgeBase.
- Support API CreateKBSyncLink.
- Support API DeleteKBSyncLink.
- Support API DeleteKnowledgeBaseFile.
- Support API DescribeKBSyncLinks.
- Support API DescribeKnowledgeBaseAnswer.
- Support API DescribeKnowledgeBaseFileShards.
- Support API DescribeKnowledgeBaseFiles.
- Support API DescribeKnowledgeSpaceAttribute.
- Support API RetrievalKnowledgeBase.
- Support API RetryKnowledgeBaseFiles.
- Support API TriggerKnowledgeBaseSync.
- Support API UpdateKBSyncLink.
- Support API UpdateKnowledgeBase.
- Support API UpdateKnowledgeBaseFileShardingStrategy.
- Support API UpdateKnowledgeSpace.


2026-08-28 Version: 8.1.1
- Update API DescribeKnowledgeBases: add response parameters Body.Items.$.KnowledgeBaseType.


2026-08-26 Version: 8.0.0
- Support API CreateKnowledgeBase.
- Support API CreateKnowledgeSpace.
- Support API DeleteKnowledgeBase.
- Support API DescribeKnowledgeBaseAttribute.
- Support API DescribeKnowledgeBases.
- Update API CreateModelApi: add request parameters Config.
- Update API DeleteAgenticDBComputeCluster: add request parameters BranchId.
- Update API DeleteAgenticDBComputeCluster: add request parameters ProjectId.
- Update API DeleteAgenticDBComputeCluster: add request parameters TenantId.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DedicatedHostModel.
- Update API DescribeAgenticDBBranchEndpoints: add response parameters Body.Items.$.AddressItems.
- Update API DescribeApplicationPerformance: add request parameters Filter.
- Update API DescribeApplicationPerformance: delete request parameters filter.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.DedicatedHostModel.
- Update API DescribeModelApis: add response parameters Body.Items.$.Config.
- Update API ModifyModelApi: add request parameters Config.


2026-08-07 Version: 7.13.0
- Support API AddPolarOSSAuthorizedAccount.
- Support API DeletePolarOSSAuthorizedAccount.


2026-08-05 Version: 7.12.0
- Support API CreateLakebaseS3Account.
- Support API CreatePolarFs.
- Support API DeleteLakebaseS3Account.
- Support API DeletePolarFs.
- Support API DescribeLakebaseS3Account.
- Support API DescribePolarFsMapping.
- Support API ListLakebaseS3Accounts.
- Support API ModifyPolarFsMappingAuth.


2026-08-05 Version: 7.11.3
- Generated python 2017-08-01 for polardb.

2026-08-04 Version: 7.11.2
- Generated python 2017-08-01 for polardb.

2026-07-28 Version: 7.10.0
- Support API BindResourceControl.
- Support API CreateResourceControl.
- Support API DeleteResourceControl.
- Support API DescribeApplicationUsage.
- Support API ModifyApplicationEndpointAddress.
- Support API ModifyResourceControl.
- Support API UnbindResourceControl.
- Support API UpgradeApplicationVersion.


2026-07-27 Version: 7.9.0
- Support API CreateApplicationAgentRelation.
- Support API GetLakebaseTenantToken.
- Support API RestartAIDBCluster.


2026-07-27 Version: 7.9.0
- Support API CreateApplicationAgentRelation.
- Support API GetLakebaseTenantToken.
- Support API RestartAIDBCluster.


2026-07-27 Version: 7.8.0
- Support API CreateGwConsumerOrder.
- Update API AddPolarFsPathMapping: add request parameters CustomBucketPathList.$.BucketAccessKeyId.
- Update API AddPolarFsPathMapping: add request parameters CustomBucketPathList.$.BucketAccessKeySecret.
- Update API CreateBatchConsumer: add request parameters CreditToken.
- Update API CreateBatchConsumer: add request parameters Description.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.Active.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.ApiKeyMd5.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.ApiKeyStatus.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.BudgetLimit.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.BudgetPolicyId.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.BudgetUsed.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.Description.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.ExpireTime.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.Expired.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.GmtCreated.
- Update API CreateBatchConsumer: add response parameters Body.Items.$.GmtModified.
- Update API ModifyDBClusterSSL: add request parameters CertValidDays.


2026-07-17 Version: 7.7.0
- Support API RestartPolarClawGateway.
- Update API DescribeApplicationAttribute: add response parameters Body.Endpoints.$.Domain.


2026-07-15 Version: 7.6.0
- Support API DescribeApplicationSessionIds.
- Update API DescribeApplicationLogs: add response parameters Body.Items.$.InsName.
- Update API DescribeApplicationLogs: add response parameters Body.Items.$.Timestamp.
- Update API DescribeApplicationPerformance: add request parameters Downsample.
- Update API DescribeApplicationPerformance: add request parameters EndStep.
- Update API DescribeApplicationPerformance: add request parameters MaxPoints.
- Update API DescribeApplicationPerformance: add request parameters StartStep.
- Update API DescribeApplicationPerformance: add response parameters Body.Interval.
- Update API DescribeApplicationPerformance: add response parameters Body.PerformanceKeys.$.Points.$.Step.
- Update API DescribeDBClusterAttribute: add response parameters Body.StorageAutoScale.
- Update API DescribeDBClusterAttribute: add response parameters Body.StorageUpperBound.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryMax.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryMin.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryRecommended.


2026-07-15 Version: 7.6.0
- Support API DescribeApplicationSessionIds.
- Update API DescribeApplicationLogs: add response parameters Body.Items.$.InsName.
- Update API DescribeApplicationLogs: add response parameters Body.Items.$.Timestamp.
- Update API DescribeApplicationPerformance: add request parameters Downsample.
- Update API DescribeApplicationPerformance: add request parameters EndStep.
- Update API DescribeApplicationPerformance: add request parameters MaxPoints.
- Update API DescribeApplicationPerformance: add request parameters StartStep.
- Update API DescribeApplicationPerformance: add response parameters Body.Interval.
- Update API DescribeApplicationPerformance: add response parameters Body.PerformanceKeys.$.Points.$.Step.
- Update API DescribeDBClusterAttribute: add response parameters Body.StorageAutoScale.
- Update API DescribeDBClusterAttribute: add response parameters Body.StorageUpperBound.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryMax.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryMin.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.RemoteMemoryRecommended.


2026-07-10 Version: 7.5.0
- Support API DescribeDBClusterPrice.
- Update API CreateAIDBClusterTask: add request parameters TuneArch.
- Update API CreateBackup: add request parameters Comment.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.TimeSlicesInfo.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.TimeSlicesType.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.VnodeKubernetesConfig.
- Update API DescribeAIDBClusterTaskAttribute: add response parameters Body.TuneArch.
- Update API DescribeAIDBClusterTasks: add response parameters Body.Items.$.TuneArch.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.TuneArch.
- Update API DescribeBackups: add response parameters Body.Items.$.Comment.
- Update API DescribeBudgetPolicies: add request parameters ScopeRefName.
- Update API DescribeConsumers: add request parameters ConsumerName.
- Update API DescribeConsumers: add request parameters ConsumerNameList.
- Update API DescribeDBClusterAccessWhitelist: add request parameters PfsInstanceId.
- Update API DescribeDBClusterSSL: add request parameters PfsInstanceId.
- Update API DescribePolarFsAttribute: add response parameters Body.DBEndpointId.
- Update API DescribePolarFsAttribute: add response parameters Body.EndpointItems.
- Update API DescribePolarFsAttribute: add response parameters Body.MaxscaleEndpointId.
- Update API DescribePolarFsAttribute: add response parameters Body.MetaConnString.
- Update API DescribePolarFsAttribute: add response parameters Body.MetaMxsConnString.
- Update API DescribePolarFsAttribute: add response parameters Body.UserDefaultAccName.
- Update API DescribePolarFsAttribute: add response parameters Body.UserDefaultAccSk.
- Update API ModifyDBClusterAccessWhitelist: add request parameters PfsInstanceId.
- Update API ModifyDBClusterSSL: add request parameters ConnectionString.
- Update API ModifyDBClusterSSL: add request parameters PfsInstanceId.


2026-07-10 Version: 7.5.0
- Support API DescribeDBClusterPrice.
- Update API CreateAIDBClusterTask: add request parameters TuneArch.
- Update API CreateBackup: add request parameters Comment.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.TimeSlicesInfo.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.TimeSlicesType.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.VnodeKubernetesConfig.
- Update API DescribeAIDBClusterTaskAttribute: add response parameters Body.TuneArch.
- Update API DescribeAIDBClusterTasks: add response parameters Body.Items.$.TuneArch.
- Update API DescribeAvailableModels: add response parameters Body.Items.$.TuneArch.
- Update API DescribeBackups: add response parameters Body.Items.$.Comment.
- Update API DescribeBudgetPolicies: add request parameters ScopeRefName.
- Update API DescribeConsumers: add request parameters ConsumerName.
- Update API DescribeConsumers: add request parameters ConsumerNameList.
- Update API DescribeDBClusterAccessWhitelist: add request parameters PfsInstanceId.
- Update API DescribeDBClusterSSL: add request parameters PfsInstanceId.
- Update API DescribePolarFsAttribute: add response parameters Body.DBEndpointId.
- Update API DescribePolarFsAttribute: add response parameters Body.EndpointItems.
- Update API DescribePolarFsAttribute: add response parameters Body.MaxscaleEndpointId.
- Update API DescribePolarFsAttribute: add response parameters Body.MetaConnString.
- Update API DescribePolarFsAttribute: add response parameters Body.MetaMxsConnString.
- Update API DescribePolarFsAttribute: add response parameters Body.UserDefaultAccName.
- Update API DescribePolarFsAttribute: add response parameters Body.UserDefaultAccSk.
- Update API ModifyDBClusterAccessWhitelist: add request parameters PfsInstanceId.
- Update API ModifyDBClusterSSL: add request parameters ConnectionString.
- Update API ModifyDBClusterSSL: add request parameters PfsInstanceId.


2026-07-02 Version: 7.4.0
- Support API DescribePolarFs.


2026-07-01 Version: 7.3.0
- Support API CreateAgenticDBBranch.
- Support API CreateAgenticDBProject.
- Support API CreateAgenticDBTenantApiKey.
- Support API DeleteAgenticDBBranch.
- Support API DeleteAgenticDBComputeCluster.
- Support API DeleteAgenticDBProject.
- Support API DeleteAgenticDBTenantApiKey.
- Support API DescribeAgenticDBBranch.
- Support API DescribeAgenticDBBranchEndpoints.
- Support API DescribeAgenticDBBranchLineage.
- Support API DescribeAgenticDBBranches.
- Support API DescribeAgenticDBClusters.
- Support API DescribeAgenticDBComputeClusters.
- Support API DescribeAgenticDBProject.
- Support API DescribeAgenticDBProjects.
- Support API DescribeAgenticDBTenantApiKeys.
- Support API ResetAgenticDBTenantApiKey.
- Support API VerifyAgenticDBTenantApiKey.
- Update API CreateDBCluster: add request parameters AgenticDbClusterDescription.
- Update API CreateDBCluster: add request parameters AgenticDbClusterId.
- Update API CreateDBCluster: add request parameters AgenticDbType.
- Update API CreateDBCluster: add response parameters Body.AgenticDbClusterDescription.
- Update API CreateDBCluster: add response parameters Body.AgenticDbClusterId.
- Update API DescribeDBClusterAttribute: add response parameters Body.ConnectionResourceQuota.
- Update API DescribeDBClusterAttribute: add response parameters Body.ConnectionResourceUsed.
- Update API DescribeDBClusters: add response parameters Body.Items.$.ConnectionResourceQuota.
- Update API DescribeDBClusters: add response parameters Body.Items.$.ConnectionResourceUsed.
- Update API ModifyDBCluster: add request parameters ConnectionResourceQuota.


2026-06-30 Version: 7.2.0
- Support API DescribePolarClawAgentFile.
- Support API DescribePolarClawAgentTools.
- Support API DescribePolarClawSkillDetail.
- Support API InstallPolarClawSkill.
- Support API SearchPolarClawSkills.
- Support API UpdatePolarClawAgentSkills.
- Support API UpdatePolarClawAgentTools.
- Support API UpdatePolarClawSkill.


2026-06-26 Version: 7.1.0
- Support API CreateBatchConsumer.
- Support API DescribeApikeyAttribute.
- Support API DescribeGatewayApikeyList.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.GatewayId.
- Update API DescribePolarClawAgents: add response parameters Body.Agents.$.Default.
- Update API DescribePolarClawAgents: add response parameters Body.Agents.$.Files.
- Update API DescribePolarClawAgents: add response parameters Body.Agents.$.Model.
- Update API DescribePolarClawAgents: add response parameters Body.Agents.$.Skills.
- Update API DescribePolarClawAgents: add response parameters Body.Agents.$.Workspace.
- Update API DescribePolarFsAttribute: add response parameters Body.MetaInstanceName.
- Update API UpdatePolarClawAgent: add request parameters IsDefault.
- Update API UpdatePolarClawAgent: add request parameters KeepWorkspaceFiles.


2026-06-17 Version: 7.0.0
- Support API OperateApplication.
- Update API CreateAIDBCluster: add request parameters ModelName.
- Update API CreateAIDBCluster: delete request parameters ModeName.
- Update API CreateBatchTask: add request parameters ApplicationType.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.GraphLlmModelName.
- Update API DescribeBackups: add response parameters Body.Items.$.TableRestoreMetaStatus.
- Update API DescribeBatchTask: add response parameters Body.ApplicationType.
- Update API DescribeDBClusterVersion: add response parameters Body.DBLatestStableVersion.
- Update API DescribeDBClusterVersion: add response parameters Body.IsLatestStableVersion.
- Update API DisableDBClusterServerless: add request parameters FromTimeService.
- Update API DisableDBClusterServerless: add request parameters PlannedEndTime.
- Update API DisableDBClusterServerless: add request parameters PlannedStartTime.
- Update API EnableDBClusterServerless: add request parameters FromTimeService.
- Update API EnableDBClusterServerless: add request parameters PlannedEndTime.
- Update API EnableDBClusterServerless: add request parameters PlannedStartTime.


2026-05-20 Version: 6.20.0
- Support API DescribeSharedBackups.


2026-05-19 Version: 6.19.1
- Update API DescribeApplicationAttribute: add response parameters Body.CanDisableSnat.
- Update API DescribeApplicationAttribute: add response parameters Body.NatGatewayId.
- Update API DescribeApplicationAttribute: add response parameters Body.SnatStatus.
- Update API DescribePolarFsQuotaList: add request parameters PageNumber.
- Update API DescribePolarFsQuotaList: add request parameters PageSize.


2026-05-19 Version: 6.19.1
- Update API DescribeApplicationAttribute: add response parameters Body.CanDisableSnat.
- Update API DescribeApplicationAttribute: add response parameters Body.NatGatewayId.
- Update API DescribeApplicationAttribute: add response parameters Body.SnatStatus.
- Update API DescribePolarFsQuotaList: add request parameters PageNumber.
- Update API DescribePolarFsQuotaList: add request parameters PageSize.


2026-05-18 Version: 6.19.0
- Support API DescribePolarFsQuotaList.


2026-05-09 Version: 6.18.0
- Support API CreateBatchTask.
- Support API DescribeBatchTask.
- Support API DescribeBatchTasks.


2026-05-08 Version: 6.17.1
- Update API CreateAIDBCluster: add request parameters ClientToken.
- Update API DescribeGatewayAttribute: add response parameters Body.CurrentVersion.
- Update API DescribeGatewayAttribute: add response parameters Body.LatestVersion.
- Update API DescribeGatewayAttribute: add response parameters Body.RunningVersion.


2026-04-30 Version: 6.17.0
- Support API CreateAIDBCluster.


2026-04-29 Version: 6.16.0
- Support API AddPolarClawMCPServer.
- Support API BindPolarClawAgent.
- Support API CreatePolarClawAgent.
- Support API CreatePolarClawChannel.
- Support API CreatePolarClawCronJob.
- Support API DeletePolarClawAgent.
- Support API DeletePolarClawChannel.
- Support API DeletePolarClawCronJob.
- Support API DescribePolarClawAgents.
- Support API DescribePolarClawChannels.
- Support API DescribePolarClawCronJobs.
- Support API DescribePolarClawMCPServers.
- Support API DescribePolarClawPlugins.
- Support API DisablePolarClawChannel.
- Support API DisablePolarClawCronJob.
- Support API DisablePolarClawPlugin.
- Support API EnablePolarClawChannel.
- Support API EnablePolarClawCronJob.
- Support API EnablePolarClawPlugin.
- Support API GetPolarClawConfig.
- Support API InstallPolarClawPlugin.
- Support API ListPolarClawBindings.
- Support API PatchPolarClawConfig.
- Support API RemoveApplicationEnvironmentVariables.
- Support API RemovePolarClawMCPServer.
- Support API RunPolarClawCronJob.
- Support API UnbindPolarClawAgent.
- Support API UninstallPolarClawPlugin.
- Support API UpdateApplicationEnvironmentVariables.
- Support API UpdatePolarClawAgent.
- Support API UpdatePolarClawCronJob.
- Support API UpgradePolarClawChannel.
- Support API UpgradePolarClawPlugin.


2026-04-29 Version: 6.16.0
- Support API AddPolarClawMCPServer.
- Support API BindPolarClawAgent.
- Support API CreatePolarClawAgent.
- Support API CreatePolarClawChannel.
- Support API CreatePolarClawCronJob.
- Support API DeletePolarClawAgent.
- Support API DeletePolarClawChannel.
- Support API DeletePolarClawCronJob.
- Support API DescribePolarClawAgents.
- Support API DescribePolarClawChannels.
- Support API DescribePolarClawCronJobs.
- Support API DescribePolarClawMCPServers.
- Support API DescribePolarClawPlugins.
- Support API DisablePolarClawChannel.
- Support API DisablePolarClawCronJob.
- Support API DisablePolarClawPlugin.
- Support API EnablePolarClawChannel.
- Support API EnablePolarClawCronJob.
- Support API EnablePolarClawPlugin.
- Support API GetPolarClawConfig.
- Support API InstallPolarClawPlugin.
- Support API ListPolarClawBindings.
- Support API PatchPolarClawConfig.
- Support API RemoveApplicationEnvironmentVariables.
- Support API RemovePolarClawMCPServer.
- Support API RunPolarClawCronJob.
- Support API UnbindPolarClawAgent.
- Support API UninstallPolarClawPlugin.
- Support API UpdateApplicationEnvironmentVariables.
- Support API UpdatePolarClawAgent.
- Support API UpdatePolarClawCronJob.
- Support API UpgradePolarClawChannel.
- Support API UpgradePolarClawPlugin.


2026-04-28 Version: 6.15.0
- Support API CreateBudgetPolicy.
- Support API CreateConsumer.
- Support API CreateConsumerGroup.
- Support API CreateCostRule.
- Support API CreateGateway.
- Support API CreateModelApi.
- Support API CreateModelService.
- Support API CreateRateLimitPolicy.
- Support API DeleteBudgetPolicy.
- Support API DeleteConsumer.
- Support API DeleteConsumerGroup.
- Support API DeleteCostRule.
- Support API DeleteGateway.
- Support API DeleteModelApi.
- Support API DeleteModelService.
- Support API DeleteRateLimitPolicy.
- Support API DescribeBudgetPolicies.
- Support API DescribeConsumerGroups.
- Support API DescribeConsumers.
- Support API DescribeCostRules.
- Support API DescribeGatewayAttribute.
- Support API DescribeGatewayList.
- Support API DescribeModelApis.
- Support API DescribeModelServices.
- Support API DescribeRateLimitPolicy.
- Support API ModifyBudgetPolicy.
- Support API ModifyConsumer.
- Support API ModifyConsumerGroup.
- Support API ModifyCostRule.
- Support API ModifyModelApi.
- Support API ModifyModelService.
- Support API ModifyRateLimitPolicy.
- Support API ResetConsumerApiKey.


2026-04-28 Version: 6.15.0
- Support API CreateBudgetPolicy.
- Support API CreateConsumer.
- Support API CreateConsumerGroup.
- Support API CreateCostRule.
- Support API CreateGateway.
- Support API CreateModelApi.
- Support API CreateModelService.
- Support API CreateRateLimitPolicy.
- Support API DeleteBudgetPolicy.
- Support API DeleteConsumer.
- Support API DeleteConsumerGroup.
- Support API DeleteCostRule.
- Support API DeleteGateway.
- Support API DeleteModelApi.
- Support API DeleteModelService.
- Support API DeleteRateLimitPolicy.
- Support API DescribeBudgetPolicies.
- Support API DescribeConsumerGroups.
- Support API DescribeConsumers.
- Support API DescribeCostRules.
- Support API DescribeGatewayAttribute.
- Support API DescribeGatewayList.
- Support API DescribeModelApis.
- Support API DescribeModelServices.
- Support API DescribeRateLimitPolicy.
- Support API ModifyBudgetPolicy.
- Support API ModifyConsumer.
- Support API ModifyConsumerGroup.
- Support API ModifyCostRule.
- Support API ModifyModelApi.
- Support API ModifyModelService.
- Support API ModifyRateLimitPolicy.
- Support API ResetConsumerApiKey.


2026-04-28 Version: 6.15.0
- Support API CreateBudgetPolicy.
- Support API CreateConsumer.
- Support API CreateConsumerGroup.
- Support API CreateCostRule.
- Support API CreateGateway.
- Support API CreateModelApi.
- Support API CreateModelService.
- Support API CreateRateLimitPolicy.
- Support API DeleteBudgetPolicy.
- Support API DeleteConsumer.
- Support API DeleteConsumerGroup.
- Support API DeleteCostRule.
- Support API DeleteGateway.
- Support API DeleteModelApi.
- Support API DeleteModelService.
- Support API DeleteRateLimitPolicy.
- Support API DescribeBudgetPolicies.
- Support API DescribeConsumerGroups.
- Support API DescribeConsumers.
- Support API DescribeCostRules.
- Support API DescribeGatewayAttribute.
- Support API DescribeGatewayList.
- Support API DescribeModelApis.
- Support API DescribeModelServices.
- Support API DescribeRateLimitPolicy.
- Support API ModifyBudgetPolicy.
- Support API ModifyConsumer.
- Support API ModifyConsumerGroup.
- Support API ModifyCostRule.
- Support API ModifyModelApi.
- Support API ModifyModelService.
- Support API ModifyRateLimitPolicy.
- Support API ResetConsumerApiKey.


2026-04-24 Version: 6.14.0
- Support API AddPolarFsPathMapping.
- Support API DeletePolarFsPathMapping.
- Update API DescribePolarFsQuota: add request parameters Path.
- Update API DescribePolarFsQuota: add request parameters QuotaType.
- Update API DescribePolarFsQuota: add response parameters Body.Path.
- Update API DescribePolarFsQuota: add response parameters Body.QuotaItems.
- Update API SetPolarFsFileQuota: add request parameters FilePathQuotas.$.Capacity.
- Update API SetPolarFsFileQuota: add request parameters FilePathQuotas.$.Inodes.


2026-04-23 Version: 6.13.1
- Update API CreateDBClusterEndpoint: add request parameters VPCId.
- Update API CreateDBClusterEndpoint: add request parameters VSwitchId.


2026-04-23 Version: 6.13.1
- Update API CreateDBClusterEndpoint: add request parameters VPCId.
- Update API CreateDBClusterEndpoint: add request parameters VSwitchId.


2026-04-22 Version: 6.13.0
- Support API DescribeApplicationLogs.


2026-04-20 Version: 6.12.0
- Support API CreateAIDBClusterDataset.
- Support API CreateAIDBClusterTask.
- Support API DeleteAIDBClusterDataset.
- Support API DeleteAIDBClusterTask.
- Support API DescribeAIDBClusterDatasets.
- Support API DescribeAIDBClusterTaskAttribute.
- Support API DescribeAIDBClusterTasks.


2026-04-16 Version: 6.11.2
- Update API DescribeDBClusterAttribute: add response parameters Body.ColumnTable.


2026-04-16 Version: 6.11.1
- Generated python 2017-08-01 for polardb.

2026-04-15 Version: 6.11.0
- Support API DescribeAvailableModels.


2026-04-14 Version: 6.10.2
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.


2026-04-14 Version: 6.10.2
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.


2026-04-14 Version: 6.10.2
- Update API CreateApplication: add request parameters KnowledgeApplicationSpec.


2026-04-13 Version: 6.10.1
- Update API DescribeApplicationAttribute: add response parameters Body.PolarClawSaaSApplicationAttribute.AuthProviders.


2026-04-10 Version: 6.10.0
- Support API SearchMemories.
- Update API DescribeDBClusterAttribute: add response parameters Body.Branch.


2026-04-08 Version: 6.9.6
- Update API CreateApplication: add request parameters Parameters.


2026-04-08 Version: 6.9.6
- Update API CreateApplication: add request parameters Parameters.


2026-04-08 Version: 6.9.5
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.ConnectionString.
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.NetType.
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.Port.
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.Protocol.
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.VPCId.


2026-03-30 Version: 6.9.3
- Update API CreateApplication: add request parameters AuthProvider.
- Update API CreateApplication: add request parameters AuthProviderConfig.
- Update API DescribeApplicationAttribute: add response parameters Body.PolarClawSaaSApplicationAttribute.


2026-03-27 Version: 6.9.2
- Update API CreateApplication: add request parameters SecurityIPArrayName.
- Update API CreateApplication: add request parameters SecurityIPList.
- Update API CreateApplication: add request parameters SecurityIPType.
- Update API DescribeApplicationAttribute: add response parameters Body.Storages.
- Update API DescribePolarFsAttribute: add response parameters Body.AccelerateType.
- Update API DescribePolarFsAttribute: add response parameters Body.CustomBucketPathList.


2026-03-24 Version: 6.9.0
- Support API DeletePolarFsObjects.
- Update API CreateApplication: add request parameters Tag.
- Update API CreateApplication: add request parameters TargetVersion.


2026-03-23 Version: 6.8.0
- Support API ApplyApplicationPrompts.
- Support API CreateApplicationPrompt.
- Support API DeleteApplicationPrompt.
- Support API DescribeApplicationPrompts.
- Support API ModifyApplicationPrompt.


2026-03-22 Version: 6.7.4
- Update API CreateApplication: add request parameters AutoAllocatePublicEip.


2026-03-21 Version: 6.7.3
- Update API DescribeApplicationAttribute: add response parameters Body.IsLatestVersion.
- Update API DescribeApplicationAttribute: add response parameters Body.LatestVersion.
- Update API DescribeApplicationAttribute: add response parameters Body.MinorVersion.


2026-03-17 Version: 6.7.2
- Update API CreateApplication: add request parameters AIDBClusterId.
- Update API CreateApplication: add request parameters ModelApi.
- Update API CreateApplication: add request parameters ModelApiKey.
- Update API CreateApplication: add request parameters ModelBaseUrl.
- Update API CreateApplication: add request parameters ModelFrom.
- Update API CreateApplication: add request parameters ModelName.


2026-03-13 Version: 6.7.1
- Update API CreateApplication: add request parameters MemApplicationSpec.EmbedderModelDimension.
- Update API CreateApplication: add request parameters MemApplicationSpec.GraphLlmModel.
- Update API CreateApplication: add request parameters MemApplicationSpec.Shard.


2026-02-26 Version: 6.7.0
- Support API DisableDBClusterDynamoDB.
- Support API EnableDBClusterDynamoDB.


2026-02-05 Version: 6.6.6
- Update API DescribeDBClusterEndpoints: add response parameters Body.Items.$.ServiceName.


2026-02-03 Version: 6.6.5
- Update API DescribeSlowLogRecords: add response parameters Body.Items.$.LockTimeMS.


2026-01-28 Version: 6.6.3
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ApiKey.


2026-01-27 Version: 6.6.2
- Update API CreateApplication: add request parameters MemApplicationSpec.
- Update API CreateApplication: add request parameters SecurityGroupId.
- Update API DescribeApplicationAttribute: add response parameters Body.MemApplicationAttribute.
- Update API DescribeApplications: add request parameters ApplicationTypes.


2026-01-23 Version: 6.6.1
- Update API ModifyDBClusterAndNodesParameters: add request parameters ClearBinlog.
- Update API ModifyDBClusterParameters: add request parameters ClearBinlog.


2026-01-22 Version: 6.6.0
- Support API DescribePolarAgentChatRecords.
- Support API DescribePolarAgentSessionStatus.
- Support API DescribePolarAgentUserSessions.
- Support API GetPolarAgent.


2026-01-19 Version: 6.5.0
- Support API DescribeAIDBClusterTaskLogFiles.
- Support API DescribeAIDBClusterTaskMetrics.


2026-01-15 Version: 6.4.1
- Update API DescribeUserEncryptionKeyList: add request parameters PageNumber.
- Update API DescribeUserEncryptionKeyList: add request parameters PageSize.
- Update API DescribeUserEncryptionKeyList: add response parameters Body.PageNumber.
- Update API DescribeUserEncryptionKeyList: add response parameters Body.PageRecordCount.
- Update API DescribeUserEncryptionKeyList: add response parameters Body.PageSize.
- Update API DescribeUserEncryptionKeyList: add response parameters Body.TotalRecordCount.


2026-01-06 Version: 6.4.0
- Support API DescribeHistoryEvents.


2026-01-05 Version: 6.3.0
- Support API ClonePolarFsBasicSnapshot.


2026-01-05 Version: 6.2.2
- Update API CreateApplication: add request parameters AutoCreatePolarFs.


2025-12-11 Version: 6.2.1
- Update API DeleteDBCluster: add request parameters CloudProvider.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.ModelType.
- Update API DescribeAIDBClusters: add response parameters Body.Items.$.ModelType.
- Update API RemoveDBClusterFromGDN: add request parameters TargetDBClusterId.


2025-12-10 Version: 6.2.0
- Support API CreateAINodes.
- Support API DeleteAINodes.


2025-12-09 Version: 6.1.10
- Update API CreateApplication: add request parameters AutoUseCoupon.
- Update API CreateApplication: add request parameters PromotionCode.
- Update API CreateDBCluster: add request parameters AutoUseCoupon.
- Update API CreateDBCluster: add request parameters PromotionCode.
- Update API CreateDBNodes: add request parameters AutoUseCoupon.
- Update API CreateDBNodes: add request parameters PromotionCode.
- Update API CreateStoragePlan: add request parameters AutoUseCoupon.
- Update API CreateStoragePlan: add request parameters PromotionCode.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.EcsSecurityGroupId.
- Update API DescribePolarFsAttribute: add response parameters Body.CustomBucketPath.
- Update API ModifyDBClusterArch: add request parameters AutoUseCoupon.
- Update API ModifyDBClusterArch: add request parameters PromotionCode.
- Update API ModifyDBClusterStoragePerformance: add request parameters AutoUseCoupon.
- Update API ModifyDBClusterStoragePerformance: add request parameters PromotionCode.
- Update API ModifyDBClusterStorageSpace: add request parameters AutoUseCoupon.
- Update API ModifyDBClusterStorageSpace: add request parameters PromotionCode.
- Update API ModifyDBNodeClass: add request parameters AutoUseCoupon.
- Update API ModifyDBNodeClass: add request parameters PromotionCode.
- Update API ModifyDBNodesClass: add request parameters AutoUseCoupon.
- Update API ModifyDBNodesClass: add request parameters PromotionCode.
- Update API TempModifyDBNode: add request parameters AutoUseCoupon.
- Update API TempModifyDBNode: add request parameters PromotionCode.
- Update API TransformDBClusterPayType: add request parameters AutoUseCoupon.
- Update API TransformDBClusterPayType: add request parameters PromotionCode.


2025-11-28 Version: 6.1.9
- Generated python 2017-08-01 for polardb.

2025-11-27 Version: 6.1.8
- Update API DescribeApplications: add response parameters Body.Items.$.DBClusterId.


2025-11-26 Version: 6.1.7
- Update API DescribeExtensions: add request parameters ExtensionName.


2025-11-25 Version: 6.1.6
- Update API DescribeAIDBClusterAttribute: add response parameters Body.KVCacheInstanceId.
- Update API DescribePolarFsAttribute: add response parameters Body.BucketId.
- Update API DescribePolarFsAttribute: add response parameters Body.FileSystemId.
- Update API DescribePolarFsAttribute: add response parameters Body.RelativePfsClusterId.


2025-11-14 Version: 6.1.5
- Update API DescribeApplicationAttribute: add response parameters Body.Endpoints.$.PortDescription.


2025-11-06 Version: 6.1.4
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.CreationTime.


2025-11-06 Version: 6.1.4
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.CreationTime.


2025-11-04 Version: 6.1.3
- Update API DescribeSlowLogs: add response parameters Body.Items.$.MaxExecutionTimeMs.


2025-10-30 Version: 6.1.2
- Update API DescribeMetaList: add response parameters Body.Items.$.Size.
- Update API ModifyLogBackupPolicy: add request parameters AdvancedLogPolicies.


2025-10-29 Version: 6.1.1
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.PublicIp.


2025-10-29 Version: 6.1.0
- Support API AddPolarFsQuota.
- Support API CancelPolarFsFileQuota.
- Support API DeletePolarFsQuota.
- Support API DescribePolarFsAttribute.
- Support API DescribePolarFsQuota.
- Support API SetPolarFsFileQuota.


2025-10-24 Version: 6.0.1
- Update API DescribeDBClusterAttribute: add response parameters Body.SearchClusterStatus.


2025-10-17 Version: 6.0.0
- Support API CheckAccountNameZonal.
- Support API CheckDBNameZonal.
- Support API CreateAccountZonal.
- Support API CreateDBClusterEndpointZonal.
- Support API CreateDatabaseZonal.
- Support API DeleteAccountZonal.
- Support API DeleteDBClusterEndpointZonal.
- Support API DeleteDatabaseZonal.
- Support API DescribeAccountsZonal.
- Support API DescribeApplicationServerlessConf.
- Support API DescribeDBClusterEndpointsZonal.
- Support API DescribeDBClusterVersionZonal.
- Support API DescribeDBClustersZonal.
- Support API DescribeDatabasesZonal.
- Support API DescribeDbClusterAttributeZonal.
- Support API FailoverDBClusterZonal.
- Support API GrantAccountPrivilegeZonal.
- Support API ModifyAccountDescriptionZonal.
- Support API ModifyAccountPasswordZonal.
- Support API ModifyApplicationServerlessConf.
- Support API ModifyDBClusterDescriptionZonal.
- Support API ModifyDBClusterEndpointZonal.
- Support API ModifyDBDescriptionZonal.
- Support API ResetAccountZonal.
- Support API RestartDBNodeZonal.
- Support API RevokeAccountPrivilegeZonal.
- Support API UpgradeDBClusterVersionZonal.
- Update API CreateApplication: add request parameters VpcId.
- Update API CreateApplication: add request parameters Components.$.ScaleMax.
- Update API CreateApplication: add request parameters Components.$.ScaleMin.
- Update API CreateDBCluster: add request parameters CloudProvider.
- Update API CreateDBCluster: add request parameters EnsRegionId.
- Update API CreateDBClusterEndpoint: add request parameters PolarFsInstanceId.
- Update API CreateDBNodes: add request parameters CloudProvider.
- Update API DeleteDBClusterEndpoint: add request parameters PolarFsInstanceId.
- Update API DeleteDBNodes: add request parameters CloudProvider.
- Update API DescribeAIDBClusterAttribute: add response parameters Body.DBNodes.$.ChildVolumes.
- Update API DescribeAIDBClusterAttribute: delete response parameters Body.DBNodes.$.Volumes.
- Update API DescribeAIDBClusters: add response parameters Body.Items.$.RelativeDBClusterId.
- Update API DescribeApplicationAttribute: add response parameters Body.ServerlessType.
- Update API DescribeAutoRenewAttribute: add request parameters CloudProvider.
- Update API DescribeDBClusterAttribute: add response parameters Body.SearchCompressStorageUsed.
- Update API DescribeDBClusterAttribute: add response parameters Body.SearchStorageUsed.
- Update API DescribeDBClusterEndpoints: add request parameters PolarFsInstanceId.
- Update API DescribeDBClusters: add response parameters Body.Items.$.SearchStorageUsed.
- Update API ModifyAutoRenewAttribute: add request parameters CloudProvider.
- Update API ModifyDBClusterStorageSpace: add request parameters CloudProvider.
- Update API ModifyDBNodeClass: add request parameters CloudProvider.
- Update API ModifyDBNodesClass: add request parameters CloudProvider.


2025-10-11 Version: 5.13.0
- Generated python 2017-08-01 for polardb.

2025-09-24 Version: 5.11.0
- Support API AbortDBClusterMigration.
- Support API AddEncryptionDBRolePrivilege.
- Support API AddFirewallRules.
- Support API AddSQLRateLimitingRules.
- Support API CancelCronJobPolicyServerless.
- Support API CheckConnectionString.
- Support API ContinueDBClusterMigration.
- Support API CreateCronJobPolicyServerless.
- Support API CreateExtensions.
- Support API CreateNetworkChannel.
- Support API DeleteEncryptionDBRolePrivilege.
- Support API DeleteExtensions.
- Support API DeleteFirewallRules.
- Support API DeleteNetworkChannel.
- Support API DeleteSQLRateLimitingRules.
- Support API DescribeAIDBClusterAttribute.
- Support API DescribeAIDBClusters.
- Support API DescribeActiveOperationMaintainConf.
- Support API DescribeAvailableCrossRegions.
- Support API DescribeColdStorageInstance.
- Support API DescribeCronJobPolicyServerless.
- Support API DescribeCrossCloudLevels.
- Support API DescribeCrossCloudRegion.
- Support API DescribeCrossCloudRegionMappingToAliyun.
- Support API DescribeDBClusterEncryptionKey.
- Support API DescribeDBClusterNetInfo.
- Support API DescribeDBClusterProxy.
- Support API DescribeDBInstancePerformance.
- Support API DescribeDBLogFiles.
- Support API DescribeDBMiniEngineVersions.
- Support API DescribeEncryptionDBRolePrivilege.
- Support API DescribeEncryptionDBSecret.
- Support API DescribeExtensions.
- Support API DescribeFirewallRules.
- Support API DescribeHistoryTasksStat.
- Support API DescribeLocalAvailableRecoveryTime.
- Support API DescribeModifyParameterLog.
- Support API DescribeNetworkChannel.
- Support API DescribeRdsVSwitchs.
- Support API DescribeRdsVpcs.
- Support API DescribeResourcePackages.
- Support API DescribeSQLRateLimitingRules.
- Support API DescribeUpgradeReport.
- Support API DescribeVSwitchList.
- Support API DescribeVpcs.
- Support API DescribeZones.
- Support API DisableDBClusterOrca.
- Support API EnableDBClusterOrca.
- Support API EnableSQLRateLimitingRules.
- Support API ExecuteCrossCloudOpenAPI.
- Support API GenerateUpgradeReportForSyncClone.
- Support API ListOrders.
- Support API ListTagResourcesForRegion.
- Support API ModifyAIDBClusterDescription.
- Support API ModifyAccountLockState.
- Support API ModifyActiveOperationMaintainConf.
- Support API ModifyCronJobPolicyServerless.
- Support API ModifyDBClusterMigrationEndpoint.
- Support API ModifyDBClusterVpc.
- Support API ModifyDBNodeConfig.
- Support API ModifyDBNodeSccMode.
- Support API ModifyEncryptionDBRolePrivilege.
- Support API ModifyEncryptionDBSecret.
- Support API ModifyFirewallRules.
- Support API ModifyResourcePackage.
- Support API ModifySQLRateLimitingRules.
- Support API ModifyScheduleTask.
- Support API ResetAccountPassword.
- Support API UpdateExtensions.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.DBNodeCXLRemoteMemory.
- Update API RestartDBNode: add request parameters FromTimeService.
- Update API RestartDBNode: add request parameters PlannedEndTime.
- Update API RestartDBNode: add request parameters PlannedStartTime.
- Update API RestartDBNode: add request parameters RegionId.


2025-09-09 Version: 5.10.0
- Support API ModifyDBNodeDescription.
- Update API DescribeDBClusterPerformance: add request parameters SubGroupName.


2025-08-14 Version: 5.9.1
- Update API DescribeBackupPolicy: add response parameters Body.AdvancedDataPolicies.
- Update API DescribeBackupPolicy: add response parameters Body.AdvancedPolicyOption.
- Update API DescribeBackupPolicy: add response parameters Body.BackupPolicyLevel.
- Update API DescribeLogBackupPolicy: add response parameters Body.AdvancedLogPolicies.
- Update API ModifyBackupPolicy: add request parameters AdvancedDataPolicies.
- Update API ModifyBackupPolicy: add request parameters BackupPolicyLevel.


2025-08-07 Version: 5.9.0
- Support API DeleteApplication.
- Support API DescribeAIDBClusterPerformance.
- Update API DescribeParameterGroup: add request parameters DBType.


2025-06-13 Version: 5.8.0
- Support API DescribeHALogs.
- Support API ReactivateDBClusterBackup.


2025-05-14 Version: 5.7.0
- Support API CreateGlobalDataNetwork.
- Support API DeleteGlobalDataNetwork.
- Support API DescribeGlobalDataNetworkList.
- Update API CreateGlobalDatabaseNetwork: add request parameters GDNVersion.
- Update API DescribeGlobalDatabaseNetwork: add response parameters Body.Labels.
- Update API DescribeGlobalDatabaseNetworks: add response parameters Body.Items.$.Labels.
- Update API RemoveDBClusterFromGDN: add request parameters Force.


2025-05-14 Version: 5.7.0
- Support API CreateGlobalDataNetwork.
- Support API DeleteGlobalDataNetwork.
- Support API DescribeGlobalDataNetworkList.
- Update API CreateGlobalDatabaseNetwork: add request parameters GDNVersion.
- Update API DescribeGlobalDatabaseNetwork: add response parameters Body.Labels.
- Update API DescribeGlobalDatabaseNetworks: add response parameters Body.Items.$.Labels.
- Update API RemoveDBClusterFromGDN: add request parameters Force.


2025-05-06 Version: 5.6.1
- Update API ModifyMaskingRules: add request parameters DefaultAlgo.
- Update API ModifyMaskingRules: add request parameters MaskingAlgo.


2025-03-25 Version: 5.6.0
- Support API DescribeHistoryTasks.
- Update API DescribeDBClusterAttribute: add response parameters Body.DBNodes.$.SubGroupDescription.


2025-03-20 Version: 5.5.3
- Update API DescribeDBClusterAttribute: update response param.


2025-03-15 Version: 5.5.2
- Generated python 2017-08-01 for polardb.

2025-03-14 Version: 5.5.1
- Generated python 2017-08-01 for polardb.

2025-03-14 Version: 5.5.0
- Support API ModifyDBClusterArch.
- Update API CreateAccount: add param NodeType.
- Update API CreateDBCluster: update param DBNodeClass.
- Update API CreateDBCluster: update param StorageSpace.
- Update API DeleteMaskingRules: add param InterfaceVersion.
- Update API DescribeAccounts: add param NodeType.
- Update API DescribeAccounts: update response param.
- Update API DescribeDBClusterEndpoints: update response param.
- Update API DescribeMaskingRules: add param InterfaceVersion.
- Update API ModifyDBCluster: update param FaultInjectionType.
- Update API ModifyDBCluster: update param FaultSimulateMode.
- Update API ModifyMaskingRules: add param InterfaceVersion.
- Update API ModifyMaskingRules: update param RuleConfig.
- Update API ModifyMaskingRules: update param RuleName.


2025-02-06 Version: 5.4.1
- Update API DescribeActivationCodes: add param MacAddress.
- Update API DescribeActivationCodes: add param SystemIdentifier.


2025-01-20 Version: 5.4.0
- Support API ModifyDBClusterStoragePerformance.
- Update API DescribeDBClusterAttribute: update response param.
- Update API ModifyDBCluster: add param ModifyRowCompression.
- Update API ModifyDBCluster: add param TableMeta.


2024-12-31 Version: 5.3.2
- Update API CreateDBCluster: add param StorageEncryption.
- Update API CreateDBCluster: add param StorageEncryptionKey.
- Update API DescribeDBClusterTDE: update response param.
- Update API DescribeUserEncryptionKeyList: update param AccessKeyId.
- Update API DescribeUserEncryptionKeyList: update param DBClusterId.
- Update API DescribeUserEncryptionKeyList: update param TDERegion.


2024-12-26 Version: 5.3.1
- Update API CreateDBCluster: add param StorageEncryption.
- Update API CreateDBCluster: add param StorageEncryptionKey.
- Update API DescribeDBClusterTDE: update response param.
- Update API DescribeUserEncryptionKeyList: update param AccessKeyId.
- Update API DescribeUserEncryptionKeyList: update param DBClusterId.
- Update API DescribeUserEncryptionKeyList: update param TDERegion.


2024-12-19 Version: 5.3.0
- Support API CancelActiveOperationTasks.
- Support API DescribeActiveOperationTasks.
- Support API ModifyActiveOperationTasks.
- Update API CreateAccount: update param AccessKeyId.
- Update API CreateAccount: update param AccountPassword.
- Update API CreateBackup: update param AccessKeyId.
- Update API CreateDBCluster: update param HotStandbyCluster.
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterSSL: update param AccessKeyId.
- Update API DescribeDBClusterSSL: update response param.
- Update API ModifyDBClusterAndNodesParameters: add param StandbyClusterIdListNeedToSync.
- Update API ModifyDBClusterAndNodesParameters: update param AccessKeyId.
- Update API RestoreTable: update param AccessKeyId.
- Update API RestoreTable: update param SecurityToken.


2024-12-02 Version: 5.2.3
- Update API CreateDBCluster: add param TargetMinorVersion.


2024-11-15 Version: 5.2.2
- Update API CreateDBCluster: add param BurstingEnabled.
- Update API CreateDBCluster: update param DBNodeNum.
- Update API DescribeBackups: update param AccessKeyId.
- Update API DescribeBackups: update response param.
- Update API DescribeClassList: update param AccessKeyId.
- Update API DescribeClassList: update response param.
- Update API DescribeDBClusterAttribute: update response param.
- Update API ModifyDBNodeHotReplicaMode: update param AccessKeyId.


2024-10-29 Version: 5.2.1
- Update API DescribeAITaskStatus: update param AccessKeyId.
- Update API DescribeAITaskStatus: update response param.
- Update API DescribeCharacterSetName: update param AccessKeyId.
- Update API DescribeDBClusterAvailableResources: update param AccessKeyId.
- Update API EvaluateRegionResource: update param AccessKeyId.


2024-10-25 Version: 5.2.0
- Support API CreateActivationCode.
- Support API CreateOrGetVirtualLicenseOrder.
- Support API DescribeActivationCodeDetails.
- Support API DescribeActivationCodes.
- Support API DescribeLicenseOrderDetails.
- Support API DescribeLicenseOrders.
- Update API CreateDBCluster: update param AccessKeyId.
- Update API DescribeAutoRenewAttribute: update param AccessKeyId.
- Update API DescribeDBClusterAccessWhitelist: update param AccessKeyId.
- Update API DescribeDBClusterAttribute: update param AccessKeyId.
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterMigration: update param AccessKeyId.
- Update API DescribeDBClusterTDE: update param AccessKeyId.
- Update API DescribeDBClusterTDE: update response param.
- Update API DescribeDBClusters: update param AccessKeyId.
- Update API DescribeRegions: update param AccessKeyId.
- Update API DescribeScheduleTasks: update param AccessKeyId.
- Update API DescribeScheduleTasks: update response param.
- Update API ModifyDBCluster: add param ImciAutoIndex.
- Update API ModifyDBCluster: update param AccessKeyId.
- Update API ModifyDBClusterServerlessConf: add param CrontabJobId.
- Update API ModifyDBClusterServerlessConf: add param TaskId.
- Update API ModifyDBClusterServerlessConf: update param AccessKeyId.
- Update API ModifyDBClusterTDE: add param EnableAutomaticRotation.
- Update API ModifyDBClusterTDE: update param AccessKeyId.
- Update API RefreshDBClusterStorageUsage: update param AccessKeyId.
- Update API TempModifyDBNode: update param AccessKeyId.


2024-09-25 Version: 5.1.13
- Update API DeleteDBCluster: update param AccessKeyId.
- Update API DeleteDBCluster: update param BackupRetentionPolicyOnClusterDeletion.
- Update API DescribeSlowLogRecords: update param AccessKeyId.
- Update API DescribeSlowLogRecords: update response param.


2024-08-29 Version: 5.1.12
- Update API CreateGlobalDatabaseNetwork: add param EnableGlobalDomainName.
- Update API DescribeGlobalDatabaseNetwork: update response param.
- Update API DescribeScheduleTasks: update response param.
- Update API ModifyDBNodeClass: add param PlannedFlashingOffTime.
- Update API ModifyDBNodesClass: add param PlannedFlashingOffTime.
- Update API ModifyGlobalDatabaseNetwork: add param EnableGlobalDomainName.
- Update API ModifyGlobalDatabaseNetwork: update param GDNDescription.


2024-08-27 Version: 5.1.11
- Update API DescribeDBProxyPerformance: add param DBNodeId.


2024-08-20 Version: 5.1.10
- Update API DescribeDBClusterAttribute: update response param.
- Update API FailoverDBCluster: add param TargetZoneType.


2024-08-08 Version: 5.1.9
- Update API FailoverDBCluster: add param TargetZoneType.


2024-07-30 Version: 5.1.8
- Update API CreateDBClusterEndpoint: add param PolarSccTimeoutAction.
- Update API CreateDBClusterEndpoint: add param PolarSccWaitTimeout.
- Update API CreateDBClusterEndpoint: add param SccMode.
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterEndpoints: update response param.
- Update API DescribeDBClusterServerlessConf: update response param.
- Update API DescribeGlobalDatabaseNetworks: update response param.
- Update API ModifyDBClusterEndpoint: add param PolarSccTimeoutAction.
- Update API ModifyDBClusterEndpoint: add param PolarSccWaitTimeout.
- Update API ModifyDBClusterEndpoint: add param SccMode.


2024-07-24 Version: 5.1.7
- Update API DescribeDBClusters: update response param.


2024-07-11 Version: 5.1.6
- Update API DescribeAccounts: update response param.
- Update API DescribeDBClusterPerformance: add param Type.
- Update API DescribeDBClusters: update response param.


2024-06-28 Version: 5.1.5
- Generated python 2017-08-01 for polardb.

2024-06-25 Version: 5.1.4
- Update API DescribeDBClusters: update response param.
- Update API DescribeSlowLogRecords: add param NodeId.


2024-06-06 Version: 5.1.3
- Update API DescribeDBClusterAttribute: update response param.
- Update API ModifyDBCluster: add param DBNodeCrashList.
- Update API ModifyDBCluster: add param FaultInjectionType.


2024-06-06 Version: 5.1.3
- Update API DescribeDBClusterAttribute: update response param.
- Update API ModifyDBCluster: add param DBNodeCrashList.
- Update API ModifyDBCluster: add param FaultInjectionType.


2024-05-28 Version: 5.1.2
- Update API DescribeDBClusterAvailableResources: update response param.
- Update API DescribeDBClusterVersion: update response param.
- Update API UpgradeDBClusterVersion: add param TargetProxyRevisionVersionCode.


2024-05-17 Version: 5.1.1
- Update API DescribeDBClusterServerlessConf: update response param.
- Update API DescribeDBClusters: update response param.
- Update API ModifyDBClusterServerlessConf: add param ServerlessRuleCpuEnlargeThreshold.
- Update API ModifyDBClusterServerlessConf: add param ServerlessRuleCpuShrinkThreshold.
- Update API ModifyDBClusterServerlessConf: add param ServerlessRuleMode.


2024-04-24 Version: 5.1.0
- Support API RestartDBLink.


2024-04-18 Version: 5.0.8
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusters: update response param.


2024-04-09 Version: 5.0.7
- Update API DescribeDBClusters: update response param.


2024-03-14 Version: 5.0.6
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterParameters: update response param.
- Update API DescribeDBClusterPerformance: add param Interval.
- Update API DescribeDBClusterVersion: update response param.
- Update API DescribeDBNodePerformance: add param Interval.
- Update API DescribeDBNodePerformance: add param Type.
- Update API DescribeDBProxyPerformance: add param Interval.
- Update API DescribeDBProxyPerformance: add param Type.
- Update API ModifyAccountPassword: add param PasswordType.
- Update API ModifyDBClusterPrimaryZone: add param ZoneType.


2024-03-13 Version: 5.0.5
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterParameters: update response param.
- Update API DescribeDBClusterPerformance: add param Interval.
- Update API DescribeDBClusterVersion: update response param.
- Update API DescribeDBNodePerformance: add param Interval.
- Update API DescribeDBProxyPerformance: add param Interval.
- Update API ModifyAccountPassword: add param PasswordType.
- Update API ModifyDBClusterPrimaryZone: add param ZoneType.


2024-02-29 Version: 5.0.4
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterParameters: update response param.
- Update API DescribeDBClusterPerformance: add param Interval.
- Update API DescribeDBClusterVersion: update response param.
- Update API ModifyDBClusterPrimaryZone: add param ZoneType.


2024-02-27 Version: 5.0.3
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterVersion: update response param.
- Update API ModifyDBClusterPrimaryZone: add param ZoneType.


2024-02-22 Version: 5.0.2
- Update API DescribeDBClusterAttribute: update response param.
- Update API DescribeDBClusterVersion: update response param.


2024-02-21 Version: 5.0.1
- Generated python 2017-08-01 for polardb.

2024-02-04 Version: 5.0.0
- Delete API UpgradeDBClusterMinorVersion.
- Update API DescribeDBProxyPerformanceadd DBEndpointId param.


2024-01-24 Version: 4.1.3
- Generated python 2017-08-01 for polardb.

2024-01-05 Version: 4.1.2
- Generated python 2017-08-01 for polardb.

2024-01-05 Version: 4.1.1
- Generated python 2017-08-01 for polardb.

2023-12-27 Version: 4.1.0
- Generated python 2017-08-01 for polardb.

2023-11-16 Version: 4.0.1
- Generated python 2017-08-01 for polardb.

2023-11-07 Version: 4.0.0
- Generated python 2017-08-01 for polardb.

2023-10-30 Version: 3.2.1
- Generated python 2017-08-01 for polardb.

2023-10-12 Version: 3.2.0
- Generated python 2017-08-01 for polardb.

2023-10-12 Version: 3.2.0
- Generated python 2017-08-01 for polardb.

2023-09-25 Version: 3.1.0
- Generated python 2017-08-01 for polardb.

2023-09-22 Version: 3.0.3
- Generated python 2017-08-01 for polardb.

2023-09-18 Version: 3.0.2
- Generated python 2017-08-01 for polardb.

2023-09-12 Version: 3.0.1
- Generated python 2017-08-01 for polardb.

2023-09-07 Version: 3.0.0
- Generated python 2017-08-01 for polardb.

2022-12-05 Version: 2.0.11
- Support GDN feature.

2022-10-10 Version: 2.0.10
- Support serverless feature.

2022-09-09 Version: 2.0.9
- Support new feature.

2022-08-04 Version: 2.0.8
- Support new feature.

2022-08-01 Version: 2.0.7
- Support new feature.

2022-04-24 Version: 2.0.6
- Support new feature.

2022-02-22 Version: 2.0.5
 - Support RefreshProxyLevel.

2022-02-09 Version: 2.0.4
- Supported the latested feature.

2021-07-07 Version: 2.0.3
- Generated python 2017-08-01 for polardb.

2021-03-31 Version: 2.0.2
- Generated python 2017-08-01 for polardb.

2021-02-16 Version: 2.0.1
- AMP Version Change.

2020-12-30 Version: 2.0.0
- AMP Version Change.

2020-12-30 Version: 2.0.0
- AMP Version Change.

