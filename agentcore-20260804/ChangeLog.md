2026-12-31 Version: 4.0.1
- Update API CreateAgentIMChannel: add request parameters body.channelConfig.groupSession.
- Update API CreateAgentIMChannel: add response parameters Body.data.webhookUrl.
- Update API CreateAgentIMChannel: add response parameters Body.data.channelConfig.groupSession.
- Update API GetAgentIMChannel: add response parameters Body.data.webhookUrl.
- Update API GetAgentIMChannel: add response parameters Body.data.channelConfig.groupSession.
- Update API ListAgentIMChannels: add request parameters serviceEndpointId.
- Update API ListAgentIMChannels: add response parameters Body.items.$.channelConfig.groupSession.
- Update API UpdateAgentIMChannel: add request parameters body.channelConfig.groupSession.
- Update API UpdateAgentIMChannel: add response parameters Body.data.webhookUrl.
- Update API UpdateAgentIMChannel: add response parameters Body.data.channelConfig.groupSession.


2026-12-29 Version: 4.0.0
- Update API BeginAssetUpload: delete request parameters body.tags.
- Update API CompleteAssetUpload: delete response parameters Body.data.tags.
- Update API CreateIdentityProvider: add response parameters Body.data.configuration.jitProvisionStatus.
- Update API CreateIdentityProvider: add response parameters Body.data.oidc.jitProvisionEnabled.
- Update API CreateIdentityProvider: add response parameters Body.data.saml.jitProvisionEnabled.
- Update API CreateKnowledgeBase: delete response parameters Body.data.assetTagsEnabled.
- Update API DeleteIdentityProvider: add response parameters Body.data.configuration.jitProvisionStatus.
- Update API DeleteIdentityProvider: add response parameters Body.data.oidc.jitProvisionEnabled.
- Update API DeleteIdentityProvider: add response parameters Body.data.saml.jitProvisionEnabled.
- Update API GetAsset: delete response parameters Body.data.tags.
- Update API GetIdentityProvider: add response parameters Body.data.configuration.jitProvisionStatus.
- Update API GetIdentityProvider: add response parameters Body.data.oidc.jitProvisionEnabled.
- Update API GetIdentityProvider: add response parameters Body.data.oidcConfiguration.jitProvisionStatus.
- Update API GetIdentityProvider: add response parameters Body.data.saml.jitProvisionEnabled.
- Update API GetKnowledgeBase: delete response parameters Body.data.assetTagsEnabled.
- Update API ListAssets: delete response parameters Body.items.$.tags.
- Update API ListIdentityProviders: add response parameters Body.items.$.configuration.jitProvisionStatus.
- Update API ListIdentityProviders: add response parameters Body.items.$.oidc.jitProvisionEnabled.
- Update API ListIdentityProviders: add response parameters Body.items.$.saml.jitProvisionEnabled.
- Update API ListKnowledgeBases: delete response parameters Body.items.$.assetTagsEnabled.
- Update API SearchKnowledgeBase: delete request parameters body.tags.
- Update API UpdateAsset: delete request parameters body.tags.
- Update API UpdateAsset: delete response parameters Body.data.tags.
- Update API UpdateIdentityProvider: add request parameters body.oidc.jitProvisionEnabled.
- Update API UpdateIdentityProvider: add request parameters body.saml.jitProvisionEnabled.
- Update API UpdateIdentityProvider: add response parameters Body.data.configuration.jitProvisionStatus.
- Update API UpdateIdentityProvider: add response parameters Body.data.oidc.jitProvisionEnabled.
- Update API UpdateIdentityProvider: add response parameters Body.data.saml.jitProvisionEnabled.
- Update API UpdateIdentityProviderSCIM: add request parameters body.clearSource.
- Update API UpdateIdentityProviderSCIM: add request parameters body.confirmation.
- Update API UpdateIdentityProviderSCIM: add response parameters Body.data.configuration.jitProvisionStatus.
- Update API UpdateIdentityProviderSCIM: add response parameters Body.data.oidc.jitProvisionEnabled.
- Update API UpdateIdentityProviderSCIM: add response parameters Body.data.saml.jitProvisionEnabled.
- Update API UpdateKnowledgeBase: delete response parameters Body.data.assetTagsEnabled.


2026-12-28 Version: 3.13.1
- Update API CreateKnowledgeBase: add request parameters body.multimodal.audio.
- Update API CreateKnowledgeBase: add request parameters body.multimodal.enabled.
- Update API CreateKnowledgeBase: add response parameters Body.data.multimodal.audio.
- Update API CreateKnowledgeBase: add response parameters Body.data.multimodal.enabled.
- Update API CreateMcp: add request parameters body.headerPassthrough.
- Update API CreateMcp: add request parameters body.auth.authenticationType.
- Update API CreateMcp: add request parameters body.auth.oauth2CredentialId.
- Update API CreateMcp: add response parameters Body.data.headerPassthrough.
- Update API CreateMcp: add response parameters Body.data.auth.authenticationType.
- Update API CreateMcp: add response parameters Body.data.auth.oauth2CredentialId.
- Update API DeleteCredential: add response parameters Body.data.createdAt.
- Update API DeleteCredential: add response parameters Body.data.credentialMetadata.
- Update API DeleteCredential: add response parameters Body.data.credentialType.
- Update API DeleteCredential: add response parameters Body.data.description.
- Update API DeleteCredential: add response parameters Body.data.regionId.
- Update API DeleteCredential: add response parameters Body.data.resourceRefs.
- Update API DeleteCredential: add response parameters Body.data.resourceScope.
- Update API DeleteCredential: add response parameters Body.data.updatedAt.
- Update API GetKnowledgeBase: add response parameters Body.data.multimodal.audio.
- Update API GetKnowledgeBase: add response parameters Body.data.multimodal.enabled.
- Update API GetMcp: add response parameters Body.data.headerPassthrough.
- Update API GetMcp: add response parameters Body.data.auth.authenticationType.
- Update API GetMcp: add response parameters Body.data.auth.oauth2CredentialId.
- Update API ListCredentials: add request parameters skip.
- Update API ListKnowledgeBases: add response parameters Body.items.$.multimodal.audio.
- Update API ListKnowledgeBases: add response parameters Body.items.$.multimodal.enabled.
- Update API ListMcps: add response parameters Body.items.$.headerPassthrough.
- Update API ListMcps: add response parameters Body.items.$.auth.authenticationType.
- Update API ListMcps: add response parameters Body.items.$.auth.oauth2CredentialId.
- Update API UpdateKnowledgeBase: add request parameters body.multimodal.audio.
- Update API UpdateKnowledgeBase: add response parameters Body.data.multimodal.audio.
- Update API UpdateKnowledgeBase: add response parameters Body.data.multimodal.enabled.
- Update API UpdateMcp: add request parameters body.headerPassthrough.
- Update API UpdateMcp: add request parameters body.auth.authenticationType.
- Update API UpdateMcp: add request parameters body.auth.oauth2CredentialId.


2026-12-25 Version: 3.13.0
- Support API GetChunkMediaUrl.
- Update API BeginAssetUpload: add request parameters body.tags.
- Update API CompleteAssetUpload: add response parameters Body.data.audioChunkCount.
- Update API CompleteAssetUpload: add response parameters Body.data.durationMs.
- Update API CompleteAssetUpload: add response parameters Body.data.imageChunkCount.
- Update API CompleteAssetUpload: add response parameters Body.data.tags.
- Update API CompleteAssetUpload: add response parameters Body.data.videoChunkCount.
- Update API CreateCustomAgent: add request parameters body.agenticFsMounts.$.accessPointId.
- Update API CreateCustomAgent: add request parameters body.agenticFsMounts.$.fileSystemId.
- Update API CreateCustomAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API CreateCustomAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.
- Update API CreateKnowledgeBase: add request parameters body.configurationMode.
- Update API CreateKnowledgeBase: add request parameters body.multimodal.
- Update API CreateKnowledgeBase: add response parameters Body.data.assetTagsEnabled.
- Update API CreateKnowledgeBase: add response parameters Body.data.configurationMode.
- Update API CreateKnowledgeBase: add response parameters Body.data.multimodal.
- Update API CreateManagedAgent: add request parameters body.agenticFsMounts.$.accessPointId.
- Update API CreateManagedAgent: add request parameters body.agenticFsMounts.$.fileSystemId.
- Update API CreateManagedAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API CreateManagedAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.
- Update API GetAsset: add response parameters Body.data.audioChunkCount.
- Update API GetAsset: add response parameters Body.data.durationMs.
- Update API GetAsset: add response parameters Body.data.imageChunkCount.
- Update API GetAsset: add response parameters Body.data.tags.
- Update API GetAsset: add response parameters Body.data.videoChunkCount.
- Update API GetChunk: add response parameters Body.data.chunkType.
- Update API GetChunk: add response parameters Body.data.contentSource.
- Update API GetChunk: add response parameters Body.data.location.
- Update API GetChunk: add response parameters Body.data.mediaToken.
- Update API GetCustomAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API GetCustomAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.
- Update API GetKnowledgeBase: add response parameters Body.data.assetTagsEnabled.
- Update API GetKnowledgeBase: add response parameters Body.data.configurationMode.
- Update API GetKnowledgeBase: add response parameters Body.data.multimodal.
- Update API GetManagedAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API GetManagedAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.
- Update API ListAssets: add response parameters Body.items.$.audioChunkCount.
- Update API ListAssets: add response parameters Body.items.$.durationMs.
- Update API ListAssets: add response parameters Body.items.$.imageChunkCount.
- Update API ListAssets: add response parameters Body.items.$.tags.
- Update API ListAssets: add response parameters Body.items.$.videoChunkCount.
- Update API ListChunks: add request parameters chunkType.
- Update API ListChunks: add response parameters Body.items.$.chunkType.
- Update API ListChunks: add response parameters Body.items.$.contentSource.
- Update API ListChunks: add response parameters Body.items.$.location.
- Update API ListChunks: add response parameters Body.items.$.mediaToken.
- Update API ListKnowledgeBases: add response parameters Body.items.$.assetTagsEnabled.
- Update API ListKnowledgeBases: add response parameters Body.items.$.configurationMode.
- Update API ListKnowledgeBases: add response parameters Body.items.$.multimodal.
- Update API SearchKnowledgeBase: add request parameters body.audios.
- Update API SearchKnowledgeBase: add request parameters body.images.
- Update API SearchKnowledgeBase: add request parameters body.mediaReturnMode.
- Update API SearchKnowledgeBase: add request parameters body.resultTypes.
- Update API SearchKnowledgeBase: add request parameters body.tags.
- Update API SearchKnowledgeBase: add request parameters body.videos.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.chunkType.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.contentSource.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.contentType.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.expiresAt.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.location.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.mediaToken.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.mediaUrl.
- Update API SearchKnowledgeBase: add response parameters Body.data.chunks.$.scores.visual.
- Update API UpdateAsset: add request parameters body.tags.
- Update API UpdateAsset: add response parameters Body.data.audioChunkCount.
- Update API UpdateAsset: add response parameters Body.data.durationMs.
- Update API UpdateAsset: add response parameters Body.data.imageChunkCount.
- Update API UpdateAsset: add response parameters Body.data.tags.
- Update API UpdateAsset: add response parameters Body.data.videoChunkCount.
- Update API UpdateCustomAgent: add request parameters body.agenticFsMounts.$.accessPointId.
- Update API UpdateCustomAgent: add request parameters body.agenticFsMounts.$.fileSystemId.
- Update API UpdateCustomAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API UpdateCustomAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.
- Update API UpdateKnowledgeBase: add request parameters body.multimodal.
- Update API UpdateKnowledgeBase: add response parameters Body.data.assetTagsEnabled.
- Update API UpdateKnowledgeBase: add response parameters Body.data.configurationMode.
- Update API UpdateKnowledgeBase: add response parameters Body.data.multimodal.
- Update API UpdateManagedAgent: add request parameters body.agenticFsMounts.$.accessPointId.
- Update API UpdateManagedAgent: add request parameters body.agenticFsMounts.$.fileSystemId.
- Update API UpdateManagedAgent: add response parameters Body.data.agenticFsMounts.$.accessPointId.
- Update API UpdateManagedAgent: add response parameters Body.data.agenticFsMounts.$.fileSystemId.


2026-12-23 Version: 3.12.0
- Support API UpdateSkillMeta.
- Update API ConvertMcpToFreeEdit: add response parameters Body.data.deploymentConfig.codeConfiguration.ossBucketName.
- Update API ConvertMcpToFreeEdit: add response parameters Body.data.deploymentConfig.codeConfiguration.ossObjectName.
- Update API CreateManagedAgent: add request parameters body.memory.
- Update API CreateManagedAgent: add response parameters Body.data.memory.
- Update API CreateMcp: add request parameters body.deploymentConfig.codeConfiguration.ossBucketName.
- Update API CreateMcp: add request parameters body.deploymentConfig.codeConfiguration.ossObjectName.
- Update API CreateMcp: add response parameters Body.data.deploymentConfig.codeConfiguration.ossBucketName.
- Update API CreateMcp: add response parameters Body.data.deploymentConfig.codeConfiguration.ossObjectName.
- Update API CreateSkillDraft: add request parameters body.displayName.
- Update API GetManagedAgent: add response parameters Body.data.memory.
- Update API GetMcp: add response parameters Body.data.deploymentConfig.codeConfiguration.ossBucketName.
- Update API GetMcp: add response parameters Body.data.deploymentConfig.codeConfiguration.ossObjectName.
- Update API GetSkillDetail: add response parameters Body.data.displayName.
- Update API InstallMcpMarketItem: add request parameters body.deploymentConfig.codeConfiguration.ossBucketName.
- Update API InstallMcpMarketItem: add request parameters body.deploymentConfig.codeConfiguration.ossObjectName.
- Update API InstallMcpMarketItem: add response parameters Body.data.deploymentConfig.codeConfiguration.ossBucketName.
- Update API InstallMcpMarketItem: add response parameters Body.data.deploymentConfig.codeConfiguration.ossObjectName.
- Update API ListMcps: add response parameters Body.items.$.deploymentConfig.codeConfiguration.ossBucketName.
- Update API ListMcps: add response parameters Body.items.$.deploymentConfig.codeConfiguration.ossObjectName.
- Update API ListSkills: add response parameters Body.data.pageItems.$.displayName.
- Update API UpdateManagedAgent: add request parameters body.memory.
- Update API UpdateManagedAgent: add response parameters Body.data.memory.
- Update API UpdateMcp: add request parameters body.deploymentConfig.codeConfiguration.ossBucketName.
- Update API UpdateMcp: add request parameters body.deploymentConfig.codeConfiguration.ossObjectName.
- Update API UpdateMcpTemplateConfig: add request parameters body.deploymentConfig.codeConfiguration.ossBucketName.
- Update API UpdateMcpTemplateConfig: add request parameters body.deploymentConfig.codeConfiguration.ossObjectName.
- Update API UpdateMcpTemplateConfig: add response parameters Body.data.deploymentConfig.codeConfiguration.ossBucketName.
- Update API UpdateMcpTemplateConfig: add response parameters Body.data.deploymentConfig.codeConfiguration.ossObjectName.
- Update API UploadSkillViaOss: add request parameters body.displayName.


2026-12-18 Version: 3.11.2
- Update API CreateIdentityProvider: add request parameters body.metadata.agentId.
- Update API CreateIdentityProvider: add request parameters body.metadata.callbackToken.
- Update API CreateIdentityProvider: add request parameters body.metadata.contactSyncSecret.
- Update API CreateIdentityProvider: add request parameters body.metadata.encodingAesKey.
- Update API CreateIdentityProvider: add request parameters body.metadata.proxyUrl.
- Update API CreateMemoryRule: add request parameters body.trigger.
- Update API CreateMemoryRule: add response parameters Body.data.trigger.
- Update API CreateMemoryStore: add request parameters body.source.
- Update API CreateMemoryStore: add response parameters Body.data.importProgress.
- Update API CreateMemoryStore: add response parameters Body.data.source.
- Update API DeleteMemoryStore: add response parameters Body.data.importProgress.
- Update API DeleteMemoryStore: add response parameters Body.data.source.
- Update API GetIdentityProvider: add response parameters Body.data.metadata.agentId.
- Update API GetIdentityProvider: add response parameters Body.data.metadata.proxyUrl.
- Update API GetMemoryRule: add response parameters Body.data.trigger.
- Update API GetMemoryStore: add response parameters Body.data.importProgress.
- Update API GetMemoryStore: add response parameters Body.data.source.
- Update API ListIdentityProviders: add response parameters Body.items.$.metadata.agentId.
- Update API ListIdentityProviders: add response parameters Body.items.$.metadata.proxyUrl.
- Update API ListMemoryRules: add response parameters Body.items.$.trigger.
- Update API ListMemoryStores: add response parameters Body.items.$.importProgress.
- Update API ListMemoryStores: add response parameters Body.items.$.source.
- Update API UpdateIdentityProvider: add request parameters body.metadata.agentId.
- Update API UpdateIdentityProvider: add request parameters body.metadata.callbackToken.
- Update API UpdateIdentityProvider: add request parameters body.metadata.contactSyncSecret.
- Update API UpdateIdentityProvider: add request parameters body.metadata.encodingAesKey.
- Update API UpdateIdentityProvider: add request parameters body.metadata.proxyUrl.
- Update API UpdateMemoryRule: add request parameters body.trigger.
- Update API UpdateMemoryRule: add response parameters Body.data.trigger.
- Update API UpdateMemoryStore: add response parameters Body.data.importProgress.
- Update API UpdateMemoryStore: add response parameters Body.data.source.


2026-12-16 Version: 3.11.1
- Update API CreateCustomAgent: add request parameters body.defaultEndpointElasticityPolicy.
- Update API CreateManagedAgent: add request parameters body.defaultEndpointElasticityPolicy.
- Update API CreateServiceEndpoint: add request parameters body.elasticityPolicy.minIdleSessions.
- Update API CreateServiceEndpoint: add request parameters body.elasticityPolicy.scalingMode.
- Update API CreateServiceEndpoint: add response parameters Body.data.elasticityPolicy.minIdleSessions.
- Update API CreateServiceEndpoint: add response parameters Body.data.elasticityPolicy.scalingMode.
- Update API CreateWorkspace: add request parameters body.networkConfiguration.vpc.egressSecurityGroupId.
- Update API CreateWorkspace: add request parameters body.networkConfiguration.vpc.ingressSecurityGroupId.
- Update API CreateWorkspace: add response parameters Body.data.networkConfiguration.vpc.egressSecurityGroupId.
- Update API CreateWorkspace: add response parameters Body.data.networkConfiguration.vpc.ingressSecurityGroupId.
- Update API GetServiceEndpoint: add response parameters Body.data.sessionCapacity.
- Update API GetServiceEndpoint: add response parameters Body.data.elasticityPolicy.minIdleSessions.
- Update API GetServiceEndpoint: add response parameters Body.data.elasticityPolicy.scalingMode.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.vpc.egressSecurityGroupId.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.vpc.ingressSecurityGroupId.
- Update API ListServiceEndpoints: add response parameters Body.items.$.elasticityPolicy.minIdleSessions.
- Update API ListServiceEndpoints: add response parameters Body.items.$.elasticityPolicy.scalingMode.
- Update API ListWorkspaces: add response parameters Body.items.$.networkConfiguration.vpc.egressSecurityGroupId.
- Update API ListWorkspaces: add response parameters Body.items.$.networkConfiguration.vpc.ingressSecurityGroupId.
- Update API UpdateServiceEndpoint: add request parameters body.elasticityPolicy.minIdleSessions.
- Update API UpdateServiceEndpoint: add request parameters body.elasticityPolicy.scalingMode.
- Update API UpdateServiceEndpoint: add response parameters Body.data.elasticityPolicy.minIdleSessions.
- Update API UpdateServiceEndpoint: add response parameters Body.data.elasticityPolicy.scalingMode.
- Update API UpdateWorkspace: add request parameters body.networkConfiguration.vpc.egressSecurityGroupId.
- Update API UpdateWorkspace: add request parameters body.networkConfiguration.vpc.ingressSecurityGroupId.
- Update API UpdateWorkspace: add response parameters Body.data.networkConfiguration.vpc.egressSecurityGroupId.
- Update API UpdateWorkspace: add response parameters Body.data.networkConfiguration.vpc.ingressSecurityGroupId.


2026-12-15 Version: 3.11.0
- Support API CompleteProtectedOriginalUpload.
- Support API DownloadProtectedOriginal.
- Support API DownloadProtectedOriginalPart.
- Support API ListProtectedKnowledgeBaseAssets.
- Support API ProcessProtectedOriginal.
- Support API UploadProtectedOriginal.
- Support API UploadProtectedOriginalPart.
- Update API CreateCustomAgent: add request parameters body.workspaceStorageMountEnabled.
- Update API CreateKnowledgeBase: add request parameters body.encryption.
- Update API CreateKnowledgeBase: add response parameters Body.data.encryption.
- Update API CreateMemoryStore: add request parameters body.encryption.
- Update API CreateMemoryStore: add response parameters Body.data.encryption.
- Update API DeleteKnowledgeBase: add response parameters Body.data.encryption.
- Update API DeleteMemoryStore: add response parameters Body.data.encryption.
- Update API GetKnowledgeBase: add response parameters Body.data.encryption.
- Update API GetMemoryStore: add response parameters Body.data.encryption.
- Update API GetMemoryTask: add response parameters Body.data.retryOf.
- Update API ListKnowledgeBases: add response parameters Body.items.$.encryption.
- Update API ListMemoryStores: add response parameters Body.customerManagedEncryptionAvailable.
- Update API ListMemoryStores: add response parameters Body.items.$.encryption.
- Update API ListMemoryTasks: add response parameters Body.items.$.retryOf.
- Update API RetryMemoryTask: add response parameters Body.data.retryOf.
- Update API UpdateAgentIMChannel: add request parameters body.protocolType.
- Update API UpdateKnowledgeBase: add response parameters Body.data.encryption.
- Update API UpdateMemoryStore: add response parameters Body.data.encryption.


2026-12-14 Version: 3.10.3
- Update API CreateWorkspace: add request parameters regionId.
- Update API CreateWorkspace: add request parameters resourceGroupId.
- Update API DeleteWorkspace: add request parameters RegionId.
- Update API GetWorkspace: add response parameters Body.data.resourceGroupId.
- Update API ListWorkspaces: add request parameters resourceGroupId.
- Update API ListWorkspaces: add response parameters Body.items.$.resourceGroupId.
- Update API UpdateWorkspace: add request parameters RegionId.


2026-12-10 Version: 3.10.2
- Update API CreateAgentIMChannel: add request parameters body.protocolType.
- Update API CreateAgentIMChannel: add response parameters Body.data.appliedProtocolType.
- Update API CreateManagedAgent: add request parameters body.hitl.
- Update API CreateManagedAgent: add response parameters Body.data.hitl.
- Update API CreateModelConnection: add request parameters body.governance.
- Update API GetAgentIMChannel: add response parameters Body.data.appliedProtocolType.
- Update API GetCustomAgent: add response parameters Body.data.workspaceStorageMountEnabled.
- Update API GetManagedAgent: add response parameters Body.data.hitl.
- Update API GetModelConnection: add response parameters Body.data.governance.
- Update API GetServiceEndpoint: add response parameters Body.data.supportedProtocols.
- Update API ListAgentIMChannels: add response parameters Body.items.$.appliedProtocolType.
- Update API UpdateAgentIMChannel: add response parameters Body.data.appliedProtocolType.
- Update API UpdateCustomAgent: add request parameters body.workspaceStorageMountEnabled.
- Update API UpdateManagedAgent: add request parameters body.hitl.
- Update API UpdateManagedAgent: add response parameters Body.data.hitl.
- Update API UpdateModelConnection: add request parameters body.governance.


2026-12-09 Version: 3.10.1
- Update API CreateExternalAgent: add request parameters body.adoptRuntime.
- Update API CreateExternalAgent: add request parameters body.adoptionMode.
- Update API CreateExternalAgent: add request parameters body.operatingSystem.
- Update API CreateExternalAgent: add response parameters Body.data.adoptRuntime.
- Update API CreateExternalAgent: add response parameters Body.data.adoptionMode.
- Update API CreateExternalAgent: add response parameters Body.data.operatingSystem.
- Update API GetExternalAgent: add response parameters Body.data.adoptRuntime.
- Update API GetExternalAgent: add response parameters Body.data.adoptionMode.
- Update API GetExternalAgent: add response parameters Body.data.operatingSystem.
- Update API GetExternalAgentBootstrapOptions: add response parameters Body.data.networkOptions.$.unavailableReasonCode.
- Update API ListExternalAgents: add response parameters Body.items.$.adoptRuntime.
- Update API ListExternalAgents: add response parameters Body.items.$.adoptionMode.
- Update API OfflineSkill: add request parameters body.force.
- Update API UpdateExternalAgent: add request parameters body.adoptRuntime.
- Update API UpdateExternalAgent: add request parameters body.operatingSystem.
- Update API UpdateExternalAgent: add response parameters Body.data.adoptRuntime.
- Update API UpdateExternalAgent: add response parameters Body.data.adoptionMode.
- Update API UpdateExternalAgent: add response parameters Body.data.operatingSystem.


2026-12-07 Version: 3.10.0
- Support API BatchDeleteAgentFiles.
- Support API CancelAgentFileUpload.
- Support API CommitAgentFileUpload.
- Support API CreateAgentDirectory.
- Support API CreateAgentFileDownload.
- Support API CreateAgentFileUpload.
- Support API DeleteAgentFiles.
- Support API GetAgentFilePreview.
- Support API GetAgentFileTask.
- Support API GetAgentFileUsage.
- Support API ListAgentFileEntries.
- Support API RefreshAgentFileUsage.
- Update API CreateWorkspace: add request parameters body.networkConfiguration.privateIngressEnabled.
- Update API CreateWorkspace: add response parameters Body.data.networkConfiguration.privateIngressEnabled.
- Update API ListWorkspaces: add response parameters Body.items.$.networkConfiguration.privateIngressEnabled.
- Update API UpdateWorkspace: add request parameters body.networkConfiguration.privateIngressEnabled.
- Update API UpdateWorkspace: add response parameters Body.data.networkConfiguration.privateIngressEnabled.


2026-11-24 Version: 3.8.0
- Generated python 2026-08-04 for AgentCore.

2026-11-19 Version: 3.6.1
- Update API CreateWorkspace: add request parameters body.scanPolicy.


2026-11-12 Version: 3.5.1
- Generated python 2026-08-04 for AgentCore.

2026-11-12 Version: 3.5.1
- Generated python 2026-08-04 for AgentCore.

2026-11-09 Version: 3.5.0
- Support API GetSandboxRebuildOperation.
- Support API RebuildSandbox.
- Update API CreateManagedAgent: add request parameters body.model.thinkingLevel.
- Update API CreateManagedAgent: add response parameters Body.data.harness.outdatedInstanceCount.
- Update API CreateManagedAgent: add response parameters Body.data.harness.version.
- Update API CreateManagedAgent: add response parameters Body.data.model.thinkingLevel.
- Update API GetManagedAgent: add response parameters Body.data.harness.outdatedInstanceCount.
- Update API GetManagedAgent: add response parameters Body.data.harness.version.
- Update API GetManagedAgent: add response parameters Body.data.model.thinkingLevel.
- Update API ListManagedAgents: add response parameters Body.items.$.harness.outdatedInstanceCount.
- Update API ListManagedAgents: add response parameters Body.items.$.harness.version.
- Update API ListSandboxes: add response parameters Body.items.$.harnessVersion.
- Update API ListSandboxes: add response parameters Body.items.$.lastRebuildOperationId.
- Update API ListSandboxes: add response parameters Body.items.$.updateAvailable.
- Update API ListSandboxes: add response parameters Body.items.$.updateFailed.
- Update API UpdateManagedAgent: add request parameters body.model.thinkingLevel.
- Update API UpdateManagedAgent: add response parameters Body.data.harness.outdatedInstanceCount.
- Update API UpdateManagedAgent: add response parameters Body.data.harness.version.
- Update API UpdateManagedAgent: add response parameters Body.data.model.thinkingLevel.


2026-11-06 Version: 3.4.0
- Support API CreateAgentVersion.
- Support API DeleteAgentVersion.
- Support API GetAgentVersion.
- Support API ListAgentVersions.
- Update API GetServiceEndpoint: add response parameters Body.data.effectivePublicAccessEnabled.
- Update API GetServiceEndpoint: add response parameters Body.data.elasticityPolicy.
- Update API GetServiceEndpoint: add response parameters Body.data.publicAccessEnabled.
- Update API ListSandboxSessions: add request parameters serviceEndpointId.
- Update API ListSandboxes: add request parameters serviceEndpointId.
- Update API ListServiceEndpoints: add response parameters Body.items.$.effectivePublicAccessEnabled.
- Update API ListServiceEndpoints: add response parameters Body.items.$.elasticityPolicy.
- Update API ListServiceEndpoints: add response parameters Body.items.$.publicAccessEnabled.


2026-11-06 Version: 3.3.0
- Generated python 2026-08-04 for AgentCore.

2026-11-01 Version: 3.2.0
- Support API CreatePermissionRules.
- Support API DeleteAccessApplication.
- Support API DeletePermissionRule.
- Support API GetAccessApplication.
- Support API ListPermissionRules.
- Support API UpdateAccessApplication.
- Update API CreateCustomAgent: add request parameters body.accessMode.
- Update API CreateCustomAgent: add request parameters body.accessScope.
- Update API CreateCustomAgent: add response parameters Body.data.accessMode.
- Update API CreateCustomAgent: add response parameters Body.data.accessScope.
- Update API CreateManagedAgent: add request parameters body.accessMode.
- Update API CreateManagedAgent: add request parameters body.accessScope.
- Update API CreateManagedAgent: add response parameters Body.data.accessMode.
- Update API CreateManagedAgent: add response parameters Body.data.accessScope.
- Update API CreateMcp: add request parameters body.permissionMode.
- Update API CreateMcp: add response parameters Body.data.permissionMode.
- Update API DeleteCustomAgent: add response parameters Body.data.accessMode.
- Update API DeleteCustomAgent: add response parameters Body.data.accessScope.
- Update API DeleteExternalAgent: add response parameters Body.data.accessMode.
- Update API DeleteExternalAgent: add response parameters Body.data.accessScope.
- Update API DeleteManagedAgent: add response parameters Body.data.accessMode.
- Update API DeleteManagedAgent: add response parameters Body.data.accessScope.
- Update API GetCustomAgent: add response parameters Body.data.accessMode.
- Update API GetCustomAgent: add response parameters Body.data.accessScope.
- Update API GetManagedAgent: add response parameters Body.data.accessMode.
- Update API GetManagedAgent: add response parameters Body.data.accessScope.
- Update API GetMcp: add response parameters Body.data.permissionMode.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.privateIngressEnabled.
- Update API ListCustomAgents: add response parameters Body.items.$.accessMode.
- Update API ListCustomAgents: add response parameters Body.items.$.accessScope.
- Update API ListManagedAgents: add response parameters Body.items.$.accessMode.
- Update API ListManagedAgents: add response parameters Body.items.$.accessScope.
- Update API ListMcps: add response parameters Body.items.$.permissionMode.
- Update API UpdateCustomAgent: add request parameters body.accessMode.
- Update API UpdateCustomAgent: add request parameters body.accessScope.
- Update API UpdateCustomAgent: add response parameters Body.data.accessMode.
- Update API UpdateCustomAgent: add response parameters Body.data.accessScope.
- Update API UpdateManagedAgent: add request parameters body.accessMode.
- Update API UpdateManagedAgent: add request parameters body.accessScope.
- Update API UpdateManagedAgent: add response parameters Body.data.accessMode.
- Update API UpdateManagedAgent: add response parameters Body.data.accessScope.
- Update API UpdateMcp: add request parameters body.permissionMode.


2026-10-30 Version: 3.1.0
- Generated python 2026-08-04 for AgentCore.

2026-10-28 Version: 3.0.1
- Generated python 2026-08-04 for AgentCore.

2026-10-27 Version: 3.0.0
- Support API CreateIdentityProviderSCIMCredential.
- Support API DeleteIdentityProviderSCIMCredential.
- Support API GetIdentityProviderSCIM.
- Support API GetIdentityProviderServiceProvider.
- Support API ListIdentityProviderSCIMCredentials.
- Support API PrepareIdentityProviderSCIM.
- Support API UpdateIdentityProviderSCIM.
- Update API CreateIdentityProvider: delete response parameters Body.data.configuration.jitProvisionStatus.
- Update API CreateIdentityProvider: delete response parameters Body.data.configuration.jitUpdateStatus.
- Update API CreateIdentityProvider: delete response parameters Body.data.saml.jitProvisionEnabled.
- Update API CreateIdentityProvider: delete response parameters Body.data.saml.jitUpdateEnabled.
- Update API CreateWorkspace: add request parameters body.agentSpace.
- Update API CreateWorkspace: add request parameters body.cmsWorkspace.
- Update API DeleteIdentityProvider: delete response parameters Body.data.configuration.jitProvisionStatus.
- Update API DeleteIdentityProvider: delete response parameters Body.data.configuration.jitUpdateStatus.
- Update API DeleteIdentityProvider: delete response parameters Body.data.saml.jitProvisionEnabled.
- Update API DeleteIdentityProvider: delete response parameters Body.data.saml.jitUpdateEnabled.
- Update API GetIdentityProvider: delete response parameters Body.data.configuration.jitProvisionStatus.
- Update API GetIdentityProvider: delete response parameters Body.data.configuration.jitUpdateStatus.
- Update API GetIdentityProvider: delete response parameters Body.data.saml.jitProvisionEnabled.
- Update API GetIdentityProvider: delete response parameters Body.data.saml.jitUpdateEnabled.
- Update API ListIdentityProviders: delete response parameters Body.items.$.configuration.jitProvisionStatus.
- Update API ListIdentityProviders: delete response parameters Body.items.$.configuration.jitUpdateStatus.
- Update API ListIdentityProviders: delete response parameters Body.items.$.saml.jitProvisionEnabled.
- Update API ListIdentityProviders: delete response parameters Body.items.$.saml.jitUpdateEnabled.
- Update API UpdateIdentityProvider: delete request parameters body.saml.jitProvisionEnabled.
- Update API UpdateIdentityProvider: delete request parameters body.saml.jitUpdateEnabled.
- Update API UpdateIdentityProvider: delete response parameters Body.data.configuration.jitProvisionStatus.
- Update API UpdateIdentityProvider: delete response parameters Body.data.configuration.jitUpdateStatus.
- Update API UpdateIdentityProvider: delete response parameters Body.data.saml.jitProvisionEnabled.
- Update API UpdateIdentityProvider: delete response parameters Body.data.saml.jitUpdateEnabled.


2026-10-21 Version: 2.4.0
- Support API CreateImageCache.
- Support API DeleteImageCache.
- Support API GetImageCache.
- Support API ListImageCaches.
- Support API RetryImageCache.
- Update API CreateCustomAgent: add request parameters body.observability.
- Update API CreateCustomAgent: add request parameters body.useImageCache.
- Update API CreateCustomAgent: add response parameters Body.data.effectiveSpecVersion.
- Update API CreateCustomAgent: add response parameters Body.data.imageCacheId.
- Update API CreateCustomAgent: add response parameters Body.data.imageCachePreparation.
- Update API CreateCustomAgent: add response parameters Body.data.observability.
- Update API CreateCustomAgent: add response parameters Body.data.useImageCache.
- Update API GetCustomAgent: add response parameters Body.data.effectiveSpecVersion.
- Update API GetCustomAgent: add response parameters Body.data.imageCacheId.
- Update API GetCustomAgent: add response parameters Body.data.observability.
- Update API GetCustomAgent: add response parameters Body.data.useImageCache.
- Update API UpdateCustomAgent: add request parameters body.observability.
- Update API UpdateCustomAgent: add request parameters body.useImageCache.
- Update API UpdateCustomAgent: add response parameters Body.data.effectiveSpecVersion.
- Update API UpdateCustomAgent: add response parameters Body.data.imageCacheId.
- Update API UpdateCustomAgent: add response parameters Body.data.imageCachePreparation.
- Update API UpdateCustomAgent: add response parameters Body.data.observability.
- Update API UpdateCustomAgent: add response parameters Body.data.useImageCache.


2026-10-16 Version: 2.3.1
- Update API CreateWorkspace: add request parameters body.networkConfiguration.publicEgressEnabled.
- Update API CreateWorkspace: add request parameters body.networkConfiguration.publicIngressEnabled.
- Update API CreateWorkspace: add response parameters Body.data.networkConfiguration.publicEgressEnabled.
- Update API CreateWorkspace: add response parameters Body.data.networkConfiguration.publicIngressEnabled.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.publicEgressEnabled.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.publicIngressEnabled.
- Update API ListWorkspaces: add response parameters Body.items.$.networkConfiguration.publicEgressEnabled.
- Update API ListWorkspaces: add response parameters Body.items.$.networkConfiguration.publicIngressEnabled.
- Update API UpdateWorkspace: add request parameters body.networkConfiguration.publicEgressEnabled.
- Update API UpdateWorkspace: add request parameters body.networkConfiguration.publicIngressEnabled.
- Update API UpdateWorkspace: add response parameters Body.data.networkConfiguration.publicEgressEnabled.
- Update API UpdateWorkspace: add response parameters Body.data.networkConfiguration.publicIngressEnabled.


2026-10-13 Version: 2.3.0
- Support API AddMemories.
- Support API CreateMemoryStore.
- Support API DeleteMemory.
- Support API DeleteMemoryStore.
- Support API GetMemory.
- Support API GetMemoryStore.
- Support API GetMemoryTask.
- Support API ListMemories.
- Support API ListMemorySessionMessages.
- Support API ListMemorySessions.
- Support API ListMemoryStores.
- Support API SearchMemories.
- Support API UpdateMemory.
- Support API UpdateMemoryStore.


2026-10-13 Version: 2.2.2
- Generated python 2026-08-04 for AgentCore.

2026-10-12 Version: 2.2.1
- Update API CreateExternalAgent: add request parameters body.skills.$.sourceType.
- Update API CreateExternalAgent: add request parameters body.skills.$.versionSelector.
- Update API CreateExternalAgent: add response parameters Body.data.configuredSkills.
- Update API CreateExternalAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API CreateExternalAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API CreateExternalAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API CreateExternalAgent: add response parameters Body.data.skills.$.sourceType.
- Update API CreateExternalAgent: add response parameters Body.data.skills.$.versionSelector.
- Update API GetExternalAgent: add response parameters Body.data.configuredSkills.
- Update API GetExternalAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API GetExternalAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API GetExternalAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API GetExternalAgent: add response parameters Body.data.skills.$.sourceType.
- Update API GetExternalAgent: add response parameters Body.data.skills.$.versionSelector.
- Update API ListUsers: add request parameters email.
- Update API UpdateExternalAgent: add request parameters body.skills.$.sourceType.
- Update API UpdateExternalAgent: add request parameters body.skills.$.versionSelector.
- Update API UpdateExternalAgent: add response parameters Body.data.configuredSkills.
- Update API UpdateExternalAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API UpdateExternalAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API UpdateExternalAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API UpdateExternalAgent: add response parameters Body.data.skills.$.sourceType.
- Update API UpdateExternalAgent: add response parameters Body.data.skills.$.versionSelector.


2026-10-11 Version: 2.2.0
- Support API CreateCustomAgent.
- Support API DeleteCustomAgent.
- Support API GetCustomAgent.
- Support API ListCustomAgents.
- Support API UpdateCustomAgent.


2026-09-22 Version: 2.1.1
- Update API CreateManagedAgent: add request parameters body.subAgents.$.skills.
- Update API CreateManagedAgent: add response parameters Body.data.subAgents.$.skills.
- Update API GetManagedAgent: add response parameters Body.data.subAgents.$.skills.
- Update API UpdateManagedAgent: add request parameters body.subAgents.$.skills.
- Update API UpdateManagedAgent: add response parameters Body.data.subAgents.$.skills.


2026-09-21 Version: 2.1.0
- Support API GetWorkspaceAgenticFsMountRamAuthorizeUrl.
- Support API ListSkillReferences.
- Support API VerifyWorkspaceAgenticFsMountRamAuthorization.
- Update API CreateManagedAgent: add request parameters body.agenticFsMounts.
- Update API CreateManagedAgent: add request parameters body.skills.$.sourceType.
- Update API CreateManagedAgent: add request parameters body.skills.$.versionSelector.
- Update API CreateManagedAgent: add response parameters Body.data.agenticFsMounts.
- Update API CreateManagedAgent: add response parameters Body.data.configuredSkills.
- Update API CreateManagedAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API CreateManagedAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API CreateManagedAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API CreateManagedAgent: add response parameters Body.data.skills.$.sourceType.
- Update API CreateManagedAgent: add response parameters Body.data.skills.$.versionSelector.
- Update API ForcePublishSkillVersion: add request parameters body.commitMsg.
- Update API GetAgentSpecLatest: add response parameters Body.data.skills.$.sourceType.
- Update API GetAgentSpecLatest: add response parameters Body.data.skills.$.versionSelector.
- Update API GetManagedAgent: add response parameters Body.data.agenticFsMounts.
- Update API GetManagedAgent: add response parameters Body.data.configuredSkills.
- Update API GetManagedAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API GetManagedAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API GetManagedAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API GetManagedAgent: add response parameters Body.data.skills.$.sourceType.
- Update API GetManagedAgent: add response parameters Body.data.skills.$.versionSelector.
- Update API GetSkillDetail: add response parameters Body.data.draftMode.
- Update API GetSkillDetail: add response parameters Body.data.versions.$.contentMd5.
- Update API ListAgentSpecs: add response parameters Body.data.pageItems.$.skills.$.sourceType.
- Update API ListAgentSpecs: add response parameters Body.data.pageItems.$.skills.$.versionSelector.
- Update API ListSkills: add response parameters Body.data.pageItems.$.draftMode.
- Update API PrecheckSkillUploadViaOss: add response parameters Body.data.$.draftMode.
- Update API PrecheckSkillUploadViaOss: add response parameters Body.data.$.headRevision.
- Update API PrecheckSkillUploadViaOss: add response parameters Body.data.$.headStatus.
- Update API PublishSkillVersion: add request parameters body.commitMsg.
- Update API UpdateManagedAgent: add request parameters body.agenticFsMounts.
- Update API UpdateManagedAgent: add request parameters body.skills.$.sourceType.
- Update API UpdateManagedAgent: add request parameters body.skills.$.versionSelector.
- Update API UpdateManagedAgent: add response parameters Body.data.agenticFsMounts.
- Update API UpdateManagedAgent: add response parameters Body.data.configuredSkills.
- Update API UpdateManagedAgent: add response parameters Body.data.skills.$.appliedVersion.
- Update API UpdateManagedAgent: add response parameters Body.data.skills.$.fromTemplate.
- Update API UpdateManagedAgent: add response parameters Body.data.skills.$.resolvedVersion.
- Update API UpdateManagedAgent: add response parameters Body.data.skills.$.sourceType.
- Update API UpdateManagedAgent: add response parameters Body.data.skills.$.versionSelector.


2026-09-20 Version: 2.0.3
- Update API GetMcpMarketItem: add response parameters Body.data.i18n.
- Update API InstallMcpMarketItem: add request parameters body.customTags.
- Update API ListMcpMarketItems: add response parameters Body.items.$.i18n.
- Update API ListMcps: add request parameters customTag.


2026-09-18 Version: 2.0.2
- Generated python 2026-08-04 for AgentCore.

2026-09-15 Version: 2.0.0
- Support API ConvertMcpToFreeEdit.
- Support API DisableConnector.
- Support API EnableConnector.
- Support API GetMcpMarketItem.
- Support API InstallMcpMarketItem.
- Support API ListConnectorModels.
- Support API ListConnectors.
- Support API ListMcpMarketItems.
- Support API ListSandboxSessions.
- Support API ListSandboxes.
- Support API UpdateConnector.
- Support API UpdateMcpTemplateConfig.
- Support API VerifyConnector.
- Support API VerifyWorkspaceOssMountRamAuthorization.
- Update API CreateCredential: add request parameters body.resourceRefs.
- Update API CreateCredential: add request parameters body.resourceScope.
- Update API CreateCredential: add response parameters Body.data.resourceRefs.
- Update API CreateCredential: add response parameters Body.data.resourceScope.
- Update API CreateExternalAgent: delete response parameters Body.data.effectiveResult.
- Update API CreateExternalAgent: delete response parameters Body.data.effectiveSpecVersion.
- Update API CreateManagedAgent: add request parameters body.harness.
- Update API CreateManagedAgent: add request parameters body.ossMounts.
- Update API CreateManagedAgent: add request parameters body.runtime.hpa.
- Update API CreateManagedAgent: add response parameters Body.data.harness.
- Update API CreateManagedAgent: add response parameters Body.data.ossMounts.
- Update API CreateManagedAgent: add response parameters Body.data.sandboxPhaseCounts.
- Update API CreateManagedAgent: add response parameters Body.data.runtime.hpa.
- Update API CreateMcp: add request parameters body.customTags.
- Update API CreateMcp: add request parameters body.deploymentConfig.
- Update API CreateMcp: add request parameters body.auth.codePackage.
- Update API CreateMcp: add response parameters Body.data.customTags.
- Update API CreateMcp: add response parameters Body.data.deploymentConfig.
- Update API CreateMcp: add response parameters Body.data.endpoint.
- Update API CreateMcp: add response parameters Body.data.functionName.
- Update API CreateMcp: add response parameters Body.data.marketSource.
- Update API CreateMcp: add response parameters Body.data.officialTag.
- Update API CreateMcp: add response parameters Body.data.template.
- Update API CreateMcp: add response parameters Body.data.usageActive.
- Update API CreateMcp: add response parameters Body.data.auth.codePackage.
- Update API CreateWorkspace: add request parameters body.storageType.
- Update API CreateWorkspace: add response parameters Body.data.aiRegistryNamespaceId.
- Update API CreateWorkspace: add response parameters Body.data.authorizationStatus.
- Update API CreateWorkspace: add response parameters Body.data.bucketName.
- Update API CreateWorkspace: add response parameters Body.data.cmsWorkspaceId.
- Update API CreateWorkspace: add response parameters Body.data.createTime.
- Update API CreateWorkspace: add response parameters Body.data.resourceGroupId.
- Update API CreateWorkspace: add response parameters Body.data.statusReason.
- Update API CreateWorkspace: add response parameters Body.data.storageType.
- Update API CreateWorkspace: add response parameters Body.data.tags.
- Update API DeleteExternalAgent: delete response parameters Body.data.effectiveSpecVersion.
- Update API DeleteManagedAgent: delete response parameters Body.data.effectiveSpecVersion.
- Update API GetCredential: add response parameters Body.data.resourceRefs.
- Update API GetCredential: add response parameters Body.data.resourceScope.
- Update API GetExternalAgent: delete response parameters Body.data.effectiveResult.
- Update API GetExternalAgent: delete response parameters Body.data.effectiveSpecVersion.
- Update API GetManagedAgent: add response parameters Body.data.harness.
- Update API GetManagedAgent: add response parameters Body.data.ossMounts.
- Update API GetManagedAgent: add response parameters Body.data.sandboxPhaseCounts.
- Update API GetManagedAgent: add response parameters Body.data.runtime.hpa.
- Update API GetMcp: add response parameters Body.data.createdAt.
- Update API GetMcp: add response parameters Body.data.customTags.
- Update API GetMcp: add response parameters Body.data.deploymentConfig.
- Update API GetMcp: add response parameters Body.data.endpoint.
- Update API GetMcp: add response parameters Body.data.functionName.
- Update API GetMcp: add response parameters Body.data.marketSource.
- Update API GetMcp: add response parameters Body.data.officialTag.
- Update API GetMcp: add response parameters Body.data.template.
- Update API GetMcp: add response parameters Body.data.updatedAt.
- Update API GetMcp: add response parameters Body.data.usageActive.
- Update API GetMcp: add response parameters Body.data.auth.codePackage.
- Update API GetTeam: delete response parameters Body.data.agents.$.effectiveSpecVersion.
- Update API GetWorkspace: add response parameters Body.data.authorizationStatus.
- Update API GetWorkspace: add response parameters Body.data.bucketName.
- Update API GetWorkspace: add response parameters Body.data.storageType.
- Update API GetWorkspace: add response parameters Body.data.networkConfiguration.publicEgressIp.
- Update API ListCredentials: add response parameters Body.items.$.resourceRefs.
- Update API ListCredentials: add response parameters Body.items.$.resourceScope.
- Update API ListExternalAgents: delete response parameters Body.items.$.effectiveSpecVersion.
- Update API ListManagedAgents: add response parameters Body.items.$.harness.
- Update API ListManagedAgents: delete response parameters Body.items.$.effectiveSpecVersion.
- Update API ListMcps: add request parameters officialTag.
- Update API ListMcps: add request parameters usageActive.
- Update API ListMcps: add response parameters Body.items.$.createdAt.
- Update API ListMcps: add response parameters Body.items.$.customTags.
- Update API ListMcps: add response parameters Body.items.$.deploymentConfig.
- Update API ListMcps: add response parameters Body.items.$.endpoint.
- Update API ListMcps: add response parameters Body.items.$.functionName.
- Update API ListMcps: add response parameters Body.items.$.marketSource.
- Update API ListMcps: add response parameters Body.items.$.officialTag.
- Update API ListMcps: add response parameters Body.items.$.updatedAt.
- Update API ListMcps: add response parameters Body.items.$.usageActive.
- Update API ListMcps: add response parameters Body.items.$.auth.codePackage.
- Update API UpdateCredential: add request parameters body.resourceRefs.
- Update API UpdateCredential: add request parameters body.resourceScope.
- Update API UpdateCredential: add response parameters Body.data.resourceRefs.
- Update API UpdateCredential: add response parameters Body.data.resourceScope.
- Update API UpdateExternalAgent: delete response parameters Body.data.effectiveResult.
- Update API UpdateExternalAgent: delete response parameters Body.data.effectiveSpecVersion.
- Update API UpdateManagedAgent: add request parameters body.harness.
- Update API UpdateManagedAgent: add request parameters body.ossMounts.
- Update API UpdateManagedAgent: add request parameters body.runtime.hpa.
- Update API UpdateManagedAgent: add response parameters Body.data.harness.
- Update API UpdateManagedAgent: add response parameters Body.data.ossMounts.
- Update API UpdateManagedAgent: add response parameters Body.data.sandboxPhaseCounts.
- Update API UpdateManagedAgent: add response parameters Body.data.runtime.hpa.
- Update API UpdateMcp: add request parameters body.customTags.
- Update API UpdateMcp: add request parameters body.deploymentConfig.
- Update API UpdateMcp: add request parameters body.auth.codePackage.
- Update API UpdateModel: add request parameters body.capabilities.
- Update API UpdateModel: add request parameters body.contextSize.
- Update API UpdateModel: add request parameters body.maxTokens.
- Update API UpdateWorkspace: add response parameters Body.data.authorizationStatus.
- Update API UpdateWorkspace: add response parameters Body.data.bucketName.
- Update API UpdateWorkspace: add response parameters Body.data.storageType.


2026-08-29 Version: 1.2.1
- Update API ListMcps: add request parameters name.
- Update API ListMcps: add request parameters searchType.
- Update API ListModelConnections: add request parameters searchType.


2026-08-28 Version: 1.2.0
- Support API BatchUploadSkillsViaOss.
- Support API CreateAgentIMChannel.
- Support API CreateAgentSpec.
- Support API CreateAgentSpecVersion.
- Support API CreateExternalAgent.
- Support API CreateExternalAgentBootstrapToken.
- Support API CreateMcp.
- Support API CreateSkillDraft.
- Support API DeleteAgentIMChannel.
- Support API DeleteAgentSpec.
- Support API DeleteAgentSpecVersion.
- Support API DeleteExternalAgent.
- Support API DeleteMcp.
- Support API DeleteSkill.
- Support API DeleteSkillDraft.
- Support API DownloadAgentSpecViaOss.
- Support API DownloadSkillVersionViaOss.
- Support API ForcePublishSkillVersion.
- Support API GetAgentIMChannel.
- Support API GetAgentSpec.
- Support API GetAgentSpecImportFileUrl.
- Support API GetAgentSpecLatest.
- Support API GetAgentSpecVersion.
- Support API GetExternalAgent.
- Support API GetExternalAgentBootstrapOptions.
- Support API GetMcp.
- Support API GetServiceEndpoint.
- Support API GetServiceEndpointApiKey.
- Support API GetSkillDetail.
- Support API GetSkillImportFileUrl.
- Support API GetSkillVersionDetail.
- Support API GetWorkspacePlugin.
- Support API InstallWorkspacePlugin.
- Support API ListAgentIMChannels.
- Support API ListAgentSpecs.
- Support API ListAgentTeams.
- Support API ListExternalAgents.
- Support API ListMcpTools.
- Support API ListMcps.
- Support API ListServiceEndpoints.
- Support API ListSkills.
- Support API OfflineSkill.
- Support API OnlineSkill.
- Support API PrecheckSkillUploadViaOss.
- Support API PublishSkillVersion.
- Support API RedraftSkillVersion.
- Support API SubmitAgentSpecVersion.
- Support API SubmitSkillVersion.
- Support API UpdateAgentIMChannel.
- Support API UpdateAgentIMChannelCredential.
- Support API UpdateAgentSpec.
- Support API UpdateExternalAgent.
- Support API UpdateMcp.
- Support API UpdateSkillBizTags.
- Support API UpdateSkillLabels.
- Support API UpdateSkillScope.
- Support API UploadAgentSpecViaOss.
- Support API UploadSkillViaOss.


2026-08-26 Version: 1.1.0
- Support API CreateManagedAgent.
- Support API CreateWorkspace.
- Support API DeleteManagedAgent.
- Support API DeleteWorkspace.
- Support API GetManagedAgent.
- Support API GetWorkspace.
- Support API ListManagedAgents.
- Support API ListWorkspaces.
- Support API UpdateManagedAgent.
- Support API UpdateWorkspace.


2026-08-25 Version: 1.0.0
- Generated python 2026-08-04 for AgentCore.

