2026-12-30 Version: 12.0.1
- Update API CreateLogicalModel: add request parameters body.billingMode.
- Update API CreateLogicalModel: add request parameters body.credit.
- Update API CreateLogicalModel: add response parameters Body.data.billingMode.
- Update API CreateLogicalModel: add response parameters Body.data.credit.
- Update API GetLogicalModel: add response parameters Body.data.billingMode.
- Update API GetLogicalModel: add response parameters Body.data.credit.
- Update API ListGateways: add response parameters Body.data.items.$.vpc.name.
- Update API ListLogicalModels: add response parameters Body.data.items.$.billingMode.
- Update API ListLogicalModels: add response parameters Body.data.items.$.credit.
- Update API PreviewLogicalModelUpdate: add request parameters body.billingMode.
- Update API PreviewLogicalModelUpdate: add request parameters body.credit.
- Update API UpdateLogicalModel: add request parameters body.billingMode.
- Update API UpdateLogicalModel: add request parameters body.credit.
- Update API UpdateLogicalModel: add response parameters Body.data.billingMode.
- Update API UpdateLogicalModel: add response parameters Body.data.credit.


2026-12-30 Version: 12.0.0
- Update API CreateAiModelCard: add request parameters body.meta.mediaMetering.
- Update API CreateAiModelCard: add request parameters body.meta.mediaTemplate.
- Update API CreateAiModelCard: add request parameters body.meta.usageWeights.
- Update API CreateAiModelCard: add response parameters Body.data.meta.mediaMetering.
- Update API CreateAiModelCard: add response parameters Body.data.meta.mediaTemplate.
- Update API CreateAiModelCard: add response parameters Body.data.meta.usageWeights.
- Update API CreateAiModelSourceModel: add request parameters body.meta.mediaMetering.
- Update API CreateAiModelSourceModel: add request parameters body.meta.mediaTemplate.
- Update API CreateAiModelSourceModel: add request parameters body.meta.usageWeights.
- Update API CreateAiModelSourceModel: add response parameters Body.data.meta.mediaMetering.
- Update API CreateAiModelSourceModel: add response parameters Body.data.meta.mediaTemplate.
- Update API CreateAiModelSourceModel: add response parameters Body.data.meta.usageWeights.
- Update API GetAiModelCard: add response parameters Body.data.mediaPricing.
- Update API GetAiModelCard: add response parameters Body.data.meta.mediaMetering.
- Update API GetAiModelCard: add response parameters Body.data.meta.mediaTemplate.
- Update API GetAiModelCard: add response parameters Body.data.meta.usageWeights.
- Update API GetAiModelSourceModel: add response parameters Body.data.meta.mediaMetering.
- Update API GetAiModelSourceModel: add response parameters Body.data.meta.mediaTemplate.
- Update API GetAiModelSourceModel: add response parameters Body.data.meta.usageWeights.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.periodCredit.packageBalance.
- Update API GetGatewayQuotaRuleSubjectUsage: delete response parameters Body.data.periodCredit.package.
- Update API ListAiModelCards: add response parameters Body.data.items.$.mediaPricing.
- Update API ListAiModelCards: add response parameters Body.data.items.$.meta.mediaMetering.
- Update API ListAiModelCards: add response parameters Body.data.items.$.meta.mediaTemplate.
- Update API ListAiModelCards: add response parameters Body.data.items.$.meta.usageWeights.
- Update API ListAiModelSourceModels: add response parameters Body.data.items.$.meta.mediaMetering.
- Update API ListAiModelSourceModels: add response parameters Body.data.items.$.meta.mediaTemplate.
- Update API ListAiModelSourceModels: add response parameters Body.data.items.$.meta.usageWeights.
- Update API ListModelCards: add response parameters Body.data.$.mediaPricing.
- Update API UpdateAiModelCard: add request parameters body.meta.mediaMetering.
- Update API UpdateAiModelCard: add request parameters body.meta.mediaTemplate.
- Update API UpdateAiModelCard: add request parameters body.meta.usageWeights.
- Update API UpdateAiModelCard: add response parameters Body.data.meta.mediaMetering.
- Update API UpdateAiModelCard: add response parameters Body.data.meta.mediaTemplate.
- Update API UpdateAiModelCard: add response parameters Body.data.meta.usageWeights.
- Update API UpdateAiModelSourceModel: add request parameters body.meta.mediaMetering.
- Update API UpdateAiModelSourceModel: add request parameters body.meta.mediaTemplate.
- Update API UpdateAiModelSourceModel: add request parameters body.meta.usageWeights.
- Update API UpdateAiModelSourceModel: add response parameters Body.data.meta.mediaMetering.
- Update API UpdateAiModelSourceModel: add response parameters Body.data.meta.mediaTemplate.
- Update API UpdateAiModelSourceModel: add response parameters Body.data.meta.usageWeights.


2026-12-29 Version: 11.19.0
- Support API ListGatewayQuotaRuleSubjectPackageOperations.
- Support API RechargeGatewayQuotaRuleSubjectPackage.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.periodCredit.


2026-12-26 Version: 11.18.0
- Support API PreviewAiModelSourceModelEndpoints.
- Update API CreateAiModelSourceModel: add request parameters body.endpointSchemaVersion.
- Update API CreateAiModelSourceModel: add request parameters body.expectedEndpointBasis.
- Update API CreateAiModelSourceModel: add request parameters body.availablePaths.$.convertTo.
- Update API CreateAiModelSourceModel: add response parameters Body.data.endpointSchemaVersion.
- Update API CreateAiModelSourceModel: add response parameters Body.data.availablePaths.$.convertTo.
- Update API CreateLogicalModel: add response parameters Body.data.availablePaths.$.convertTo.
- Update API GetAiModelSourceModel: add response parameters Body.data.endpointSchemaVersion.
- Update API GetAiModelSourceModel: add response parameters Body.data.availablePaths.$.convertTo.
- Update API GetLogicalModel: add response parameters Body.data.availablePaths.$.convertTo.
- Update API ListAiModelSourceModels: add response parameters Body.data.items.$.endpointSchemaVersion.
- Update API ListAiModelSourceModels: add response parameters Body.data.items.$.availablePaths.$.convertTo.
- Update API ListLogicalModels: add response parameters Body.data.items.$.availablePaths.$.convertTo.
- Update API ListModelCards: add response parameters Body.data.$.endpointSchemaVersion.
- Update API ListModelCards: add response parameters Body.data.$.availablePaths.$.convertTo.
- Update API UpdateAiModelSourceModel: add request parameters body.endpointSchemaVersion.
- Update API UpdateAiModelSourceModel: add request parameters body.expectedEndpointBasis.
- Update API UpdateAiModelSourceModel: add request parameters body.availablePaths.$.convertTo.
- Update API UpdateAiModelSourceModel: add response parameters Body.data.endpointSchemaVersion.
- Update API UpdateAiModelSourceModel: add response parameters Body.data.availablePaths.$.convertTo.
- Update API UpdateLogicalModel: add response parameters Body.data.availablePaths.$.convertTo.


2026-12-25 Version: 11.17.2
- Update API GetGateway: add response parameters Body.data.gatewayOperation.
- Update API ListConsumers: add request parameters descriptionLike.
- Update API ListModelCards: add request parameters gatewayId.


2026-12-25 Version: 11.17.1
- Generated python 2024-03-27 for APIG.

2026-12-23 Version: 11.17.0
- Support API ChangeGatewayChargeType.


2026-12-22 Version: 11.16.1
- Update API ListConsumerConsoleSummaries: add response parameters Body.data.agentIdentityImportEnabled.


2026-12-21 Version: 11.16.0
- Support API GetModelConcurrencyLimit.
- Support API UpdateModelConcurrencyLimit.
- Update API GetConsumerAccessOverview: add request parameters includeModelConcurrency.
- Update API GetConsumerAccessOverview: add response parameters Body.data.modelConcurrencyLimits.
- Update API GetGateway: add response parameters Body.data.modelCardDefaultCurrency.
- Update API GetGateway: add response parameters Body.data.modelCardDualCurrencyPricingEnabled.
- Update API ListGateways: add response parameters Body.data.items.$.modelCardDefaultCurrency.
- Update API ListGateways: add response parameters Body.data.items.$.modelCardDualCurrencyPricingEnabled.
- Update API ListModelCards: add response parameters Body.data.$.pricingPerMillionTokens.


2026-12-18 Version: 11.15.1
- Update API GetGateway: add response parameters Body.data.networkAccessMutationEnabled.
- Update API GetGateway: add response parameters Body.data.networkAccessOperation.
- Update API ListGateways: add response parameters Body.data.items.$.networkAccessMutationEnabled.
- Update API ListGateways: add response parameters Body.data.items.$.networkAccessOperation.
- Update API UpdateHttpApiRoute: add request parameters body.expectedPolicyRevision.
- Update API UpdateNetworkAccess: add request parameters endpointSecurityGroupId.
- Update API UpdateNetworkAccess: add request parameters expectedOperationId.
- Update API UpdateNetworkAccess: add response parameters Body.data.


2026-12-16 Version: 11.15.0
- Support API ChangeGatewaySpec.
- Support API ForceDeleteSource.
- Support API GetModelRequestRateLimit.
- Support API UpdateModelRequestRateLimit.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.resourceIdentifier.gatewayId.
- Update API CreateHttpApi: add request parameters body.ingressConfig.gatewayId.
- Update API CreateService: add request parameters body.serviceConfigs.$.useSocks5Proxy.
- Update API GetConsumerAccessOverview: add request parameters includeModelRpm.
- Update API GetConsumerAccessOverview: add response parameters Body.data.modelRpmLimits.
- Update API GetConsumerAccessOverview: add response parameters Body.data.modelTpmLimits.$.consumerGroups.
- Update API GetConsumerAccessOverview: add response parameters Body.data.modelTpmLimits.$.effectiveTpm.
- Update API GetModelTokenRateLimit: add response parameters Body.data.consumerGroupRuleIds.
- Update API GetModelTokenRateLimit: add response parameters Body.data.consumerGroups.
- Update API GetSource: add response parameters Body.data.forceDeleteSupported.
- Update API ListAiModelProviders: add request parameters includeTaskScenarioModels.
- Update API ListAiModelProviders: add response parameters Body.data.taskScenarioModels.
- Update API ListGatewayFeatures: add response parameters Body.data.items.$.valueState.
- Update API ListGatewayLoadBalancers: add response parameters Body.data.pvlConnectionInfoSupported.
- Update API ListGatewayLoadBalancers: add response parameters Body.data.items.$.enablePvlConnectionInfo.
- Update API ListSources: add response parameters Body.data.items.$.forceDeleteSupported.
- Update API QueryConsumerAuthorizationRules: add request parameters gatewayId.
- Update API UpdateGatewayLoadBalancer: add request parameters body.loadBalancerDTO.enablePvlConnectionInfo.
- Update API UpdateGatewayLoadBalancer: add response parameters Body.data.enablePvlConnectionInfo.
- Update API UpdateHttpApi: add request parameters body.ingressConfig.gatewayId.
- Update API UpdateModelTokenRateLimit: add request parameters body.consumerGroups.
- Update API UpdateModelTokenRateLimit: add response parameters Body.data.consumerGroupRuleIds.
- Update API UpdateModelTokenRateLimit: add response parameters Body.data.consumerGroups.
- Update API UpdateService: add request parameters body.useSocks5Proxy.


2026-11-24 Version: 11.13.0
- Support API BatchDeployHttpApiRoutes.
- Support API ListBatchImportTasks.


2026-11-24 Version: 11.12.0
- Generated python 2024-03-27 for APIG.

2026-11-18 Version: 11.11.0
- Support API GetGatewayWebsocketUsage.
- Support API ListGatewayWebsocketEvents.


2026-11-18 Version: 11.10.2
- Generated python 2024-03-27 for APIG.

2026-11-10 Version: 11.9.0
- Support API CreateGatewayQuotaRuleSubjectUsageExportTask.
- Support API GetGatewayQuotaRuleSubjectUsageExportTask.


2026-11-06 Version: 11.8.1
- Generated python 2024-03-27 for APIG.

2026-11-06 Version: 11.8.0
- Generated python 2024-03-27 for APIG.

2026-10-13 Version: 11.6.0
- Support API CreatePortal.
- Support API CreateProduct.
- Support API GetPortal.
- Support API GetProduct.
- Support API GetProductCategory.
- Support API GetProductRef.
- Support API HandleOidcCallback.
- Support API InitiateOidcAuth.
- Support API ListApiPathFieldTemplates.
- Support API ListChatSessions.
- Support API ListDevelopers.
- Support API ListHiMarketConsumerSubscriptions.
- Support API ListHiMarketConsumers.
- Support API ListMcpProductTools.
- Support API ListModelCards.
- Support API ListPortalPublications.
- Support API ListPortals.
- Support API ListProductCategories.
- Support API ListProductPublications.
- Support API ListProductSubscriptions.
- Support API ListProducts.
- Support API ListPublishableProducts.
- Support API LoginDeveloper.
- Support API LogoutDeveloper.
- Support API PublishProduct.
- Support API SubscribeProduct.
- Support API UnpublishProduct.
- Support API UpdateCategoryProducts.
- Support API UpdateDeveloperStatus.
- Support API UpdatePortal.
- Support API UpdateProduct.
- Support API UpdateProductCategory.


2026-10-12 Version: 11.5.0
- Support API CheckCommodityStatus.
- Support API CreateChatSession.
- Support API CreateDeveloper.
- Support API CreateProductCategory.
- Support API CreateProductRef.
- Support API DeletePortal.
- Support API DeleteProduct.
- Support API DeleteProductCategory.
- Support API DeleteProductRef.
- Support API GetApiPathFieldConfig.
- Support API GetApiPathFieldTemplate.
- Support API GetDeveloper.
- Support API GetHiMarketConsumer.
- Support API GetHiMarketConsumerCredential.


2026-09-17 Version: 11.4.0
- Support API GetGatewayResourceQuotaUsage.


2026-09-16 Version: 11.3.5
- Update API UpdateHttpApi: add request parameters clientToken.


2026-09-14 Version: 11.3.3
- Update API CreateConsumer: add request parameters clientToken.
- Update API CreateConsumer: add request parameters dryRun.


2026-09-08 Version: 11.3.1
- Update API GetGatewayQuotaRuleSubjectUsage: add request parameters endTime.
- Update API GetGatewayQuotaRuleSubjectUsage: add request parameters startTime.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.cachedAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.inputAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.outputAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.quotaDimension.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.usedAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.cachedAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.inputAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.outputAmountDecimal.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.usedAmountDecimal.


2026-09-01 Version: 11.3.0
- Support API ListConsumerGroupQuotaRules.


2026-08-28 Version: 11.2.0
- Support API ListPluginWorkspace.
- Support API ListRiskCheckResults.
- Support API ListSources.
- Support API ListSyncMCPServer.
- Support API RefreshPluginOAuthCode.
- Support API RunPluginPipeline.
- Support API UpdateAuthorizationRule.
- Support API UpdateGatewayElasticPolicy.
- Support API UpdateGatewayLoadBalancer.
- Update API AddGatewayQuotaRule: add request parameters body.subjectType.
- Update API AddGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectId.
- Update API AddGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectName.
- Update API AddGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectType.
- Update API GetGatewayQuotaRule: add request parameters withSubjects.
- Update API GetGatewayQuotaRule: add response parameters Body.data.subjectCount.
- Update API GetGatewayQuotaRule: add response parameters Body.data.subjectType.
- Update API GetGatewayQuotaRule: add response parameters Body.data.subjects.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.subjectType.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.consumer.
- Update API GetGatewayQuotaRuleSubjectUsage: add response parameters Body.data.details.items.$.requestId.
- Update API ResetGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectId.
- Update API ResetGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectName.
- Update API ResetGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectType.
- Update API UpdateGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectId.
- Update API UpdateGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectName.
- Update API UpdateGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.subjectType.


2026-08-24 Version: 11.0.4
- Update API CreateHttpApiRoute: add request parameters body.backendConfig.services.$.groupName.
- Update API CreateHttpApiRoute: add request parameters body.backendConfig.services.$.httpDubboTranscoder.
- Update API CreateHttpApiRoute: add request parameters body.backendConfig.services.$.namespace.
- Update API CreateHttpApiRoute: add request parameters body.backendConfig.services.$.sourceType.
- Update API UpdateHttpApiRoute: add request parameters body.backendConfig.services.$.groupName.
- Update API UpdateHttpApiRoute: add request parameters body.backendConfig.services.$.httpDubboTranscoder.
- Update API UpdateHttpApiRoute: add request parameters body.backendConfig.services.$.namespace.
- Update API UpdateHttpApiRoute: add request parameters body.backendConfig.services.$.sourceType.


2026-08-21 Version: 11.0.3
- Update API CreateDomain: add request parameters clientToken.


2026-08-21 Version: 11.0.3
- Update API CreateDomain: add request parameters clientToken.


2026-08-21 Version: 11.0.2
- Generated python 2024-03-27 for APIG.

2026-08-20 Version: 11.0.1
- Update API DeployHttpApi: add request parameters body.restApiConfig.enableRouteCompression.


2026-08-20 Version: 11.0.0
- Update API BatchImportHttpApis: add request parameters body.specContentBase64.
- Update API CreateDomain: add request parameters dryRun.
- Update API DeleteHttpApi: add request parameters dryRun.
- Update API DeleteHttpApi: add request The number of query or body parameters has changed from zero to many.
- Update API GetHttpApi: add request parameters expandPolicyConfigs.
- Update API GetHttpApi: add request The number of query or body parameters has changed from zero to many.
- Update API UpdateHttpApi: add request parameters dryRun.


2026-08-12 Version: 10.2.1
- Update API CreateHttpApiRoute: add request parameters body.backendConfig.services.$.modelName.
- Update API ListGatewayFeatures: add response parameters Body.data.items.$.constraints.
- Update API UpdateHttpApiRoute: add request parameters body.backendConfig.services.$.modelName.


2026-08-07 Version: 10.1.4
- Update API QueryConsumerAuthorizationRules: add request parameters consumerGroupNameLike.


2026-07-30 Version: 10.1.1
- Update API CreateAiModelProvider: add request parameters clientToken.
- Update API CreateAiModelProvider: add response parameters Body.data.modelCards.$.sourceURL.
- Update API GetGatewayQuotaRuleSubjectUsage: add request parameters filterFailedRequests.
- Update API ListGateways: add request parameters vpcId.


2026-07-15 Version: 10.1.0
- Support API BatchAddConsumerGroupConsumers.
- Support API BatchRemoveConsumerGroupConsumers.
- Support API CreateAiModelCard.
- Support API CreateConsumerGroup.
- Support API DeleteAiModelCard.
- Support API DeleteAiModelProvider.
- Support API DeleteConsumerGroup.
- Support API GetAiModelCard.
- Support API GetAiModelProvider.
- Support API GetConsumerGroup.
- Support API ListAiModelCards.
- Support API ListAiModelProviders.
- Support API ListConsumerGroupConsumers.
- Support API ListConsumerGroups.
- Support API UpdateAiModelCard.
- Support API UpdateAiModelProvider.
- Support API UpdateConsumerGroup.


2026-07-15 Version: 10.0.0
- Support API DeletePluginClass.
- Update API GetDomain: add response parameters Body.data.certDetailErrorCode.
- Update API GetDomain: add response parameters Body.data.certDetailErrorMessage.
- Update API GetDomain: add response parameters Body.data.certDetailStatus.
- Update API ListZones: add request parameters gatewayEdition.
- Update API ListZones: add request The number of query or body parameters has changed from zero to many.


2026-07-03 Version: 9.3.0
- Support API CreateAiModelProvider.
- Support API CreatePluginClass.
- Support API GetPluginClass.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.consumerGroupId.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.principalType.
- Update API CreateService: add request parameters body.serviceConfigs.$.modelProviderId.
- Update API GetConsumer: add response parameters Body.data.consumerGroups.
- Update API QueryConsumerAuthorizationRules: add request parameters consumerGroupId.
- Update API QueryConsumerAuthorizationRules: add request parameters principalType.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.consumerGroupId.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.consumerGroupInfo.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.principalType.
- Update API UpdateService: add request parameters body.modelProviderId.


2026-07-03 Version: 9.3.0
- Support API CreateAiModelProvider.
- Support API CreatePluginClass.
- Support API GetPluginClass.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.consumerGroupId.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.principalType.
- Update API CreateService: add request parameters body.serviceConfigs.$.modelProviderId.
- Update API GetConsumer: add response parameters Body.data.consumerGroups.
- Update API QueryConsumerAuthorizationRules: add request parameters consumerGroupId.
- Update API QueryConsumerAuthorizationRules: add request parameters principalType.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.consumerGroupId.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.consumerGroupInfo.
- Update API QueryConsumerAuthorizationRules: add response parameters Body.data.items.$.principalType.
- Update API UpdateService: add request parameters body.modelProviderId.


2026-06-29 Version: 9.2.0
- Support API ListTagResources.
- Support API TagResources.
- Support API UntagResources.


2026-06-26 Version: 9.1.1
- Generated python 2024-03-27 for APIG.

2026-06-25 Version: 9.1.0
- Support API ListConsumerQuotaRules.


2026-06-23 Version: 9.0.0
- Update API AddGatewayQuotaRule: add request parameters body.periodMultiplier.
- Update API AddGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictPeriodType.
- Update API AddGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictType.
- Update API AddGatewayQuotaRule: update response parameters Body.data.accepted' type has changed.
- Update API GetGatewayQuotaRule: add response parameters Body.data.consumers.
- Update API ResetGatewayQuotaRule: add request parameters body.periodMultiplier.
- Update API ResetGatewayQuotaRule: add request parameters body.windowAlignment.
- Update API ResetGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictPeriodType.
- Update API ResetGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictType.
- Update API UpdateGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictPeriodType.
- Update API UpdateGatewayQuotaRule: add response parameters Body.data.conflictPreview.items.$.conflictType.


2026-06-22 Version: 8.0.0
- Update API DescribeRegions: delete response parameters Body.regions.


2026-06-17 Version: 7.2.2
- Update API CreateDomain: add request parameters body.domainScope.
- Update API GetDomain: add response parameters Body.data.domainScope.
- Update API GetSource: add response parameters Body.data.associationReason.
- Update API GetSource: add response parameters Body.data.associationStatus.
- Update API ListDomains: add request parameters domainScope.
- Update API UpdateDomain: add request parameters body.domainScope.


2026-06-15 Version: 7.2.1
- Update API DescribeRegions: add response parameters Body.data.


2026-06-12 Version: 7.2.0
- Support API DescribeRegions.
- Update API ImportHttpApi: add request parameters body.withGatewayExtension.
- Update API ImportHttpApi: add response parameters Body.data.dryRunInfo.failureRoutes.
- Update API ImportHttpApi: add response parameters Body.data.dryRunInfo.successRoutes.


2026-06-11 Version: 7.1.0
- Support API AddGatewayQuotaRule.
- Support API DeleteGatewayQuotaRule.
- Support API GetGatewayQuotaRule.
- Support API GetGatewayQuotaRuleSubjectUsage.
- Support API ListGatewayQuotaRules.
- Support API ResetGatewayQuotaRule.
- Support API UpdateGatewayQuotaRule.
- Support API UpdateGatewayQuotaRuleStatus.


2026-06-05 Version: 7.0.5
- Update API GetMcpServer: add response parameters Body.data.apiId.


2026-05-23 Version: 7.0.4
- Generated python 2024-03-27 for APIG.

2026-05-21 Version: 7.0.3
- Generated python 2024-03-27 for APIG.

2026-04-21 Version: 7.0.1
- Update API DeployHttpApi: add response parameters Body.data.


2026-04-08 Version: 7.0.0
- Support API ListExternalServices.
- Update API ExportHttpApi: add request parameters body.
- Update API ExportHttpApi: add request The number of query or body parameters has changed from zero to many.
- Update API UpdateHttpApiRoute: delete request parameters body.deployConfigs.
- Update API UpdateHttpApiRoute: delete request parameters body.name.
- Update API UpdateHttpApiRoute: update request parameters body.policyConfigs.$' type has changed.
- Update API UpdateHttpApiRoute: update request parameters body.policyConfigs.$' ref has changed.
- Update API UpdateHttpApiRoute: delete request parameters body.policyConfigs.$.


2026-03-25 Version: 6.0.6
- Update API ImportHttpApi: add response parameters Body.data.dryRunInfo.mcpToolsDefinition.


2026-02-28 Version: 6.0.5
- Generated python 2024-03-27 for APIG.

2026-02-11 Version: 6.0.4
- Update API CreateHttpApi: add request parameters body.belongGatewayId.
- Update API CreateHttpApi: add request parameters body.dryRun.
- Update API CreateHttpApi: add request parameters body.strategy.


2026-02-10 Version: 6.0.3
- Generated python 2024-03-27 for APIG.

2026-02-09 Version: 6.0.2
- Update API DeployHttpApi: add request parameters body.restApiConfig.operationDeployments.


2025-12-18 Version: 5.4.1
- Update API GetResourceOverview: add response parameters Body.data.riskOverview.


2025-12-17 Version: 5.4.0
- Support API UpdateService.


2025-12-11 Version: 5.3.0
- Support API CreateSource.
- Support API DeleteSource.
- Support API GetSource.


2025-12-05 Version: 5.2.1
- Update API CreateMcpServer: add request parameters body.grayMcpServerConfigs.
- Update API GetMcpServer: add response parameters Body.data.grayMcpServerConfigs.
- Update API UpdateMcpServer: add request parameters body.grayMcpServerConfigs.


2025-12-05 Version: 5.2.0
- Support API CreateServiceVersion.
- Support API DeleteServiceVersion.
- Support API UpdateServiceVersion.


2025-11-25 Version: 5.1.1
- Update API ListGateways: add response parameters Body.data.items.$.loadBalancers.$.ipv4Addresses.
- Update API ListGateways: add response parameters Body.data.items.$.loadBalancers.$.ipv6Addresses.


2025-11-20 Version: 5.1.0
- Support API ListGatewayFeatures.


2025-11-06 Version: 5.0.3
- Update API CreateMcpServer: add request parameters body.createFromType.
- Update API UpdateMcpServer: add request parameters body.createFromType.


2025-11-03 Version: 5.0.2
- Generated python 2024-03-27 for APIG.

2025-10-29 Version: 5.0.1
- Update API GetGateway: add response parameters Body.data.loadBalancers.$.ipv4Addresses.
- Update API GetGateway: add response parameters Body.data.loadBalancers.$.ipv6Addresses.
- Update API ListMcpServers: add response parameters Body.data.items.$.apiId.


2025-10-13 Version: 5.0.0
- Support API CreateMcpServer.
- Support API DeleteMcpServer.
- Support API DeployMcpServer.
- Support API GetMcpServer.
- Support API InstallPlugin.
- Support API ListMcpServers.
- Support API UnDeployMcpServer.
- Support API UninstallPlugin.
- Support API UpdateMcpServer.
- Update API CreateGateway: add request parameters body.gatewayEdition.
- Update API CreateHttpApi: add request parameters body.firstByteTimeout.
- Update API GetGateway: add response parameters Body.data.gatewayEdition.
- Update API GetGateway: add response parameters Body.data.maintenancePeriod.
- Update API ImportHttpApi: add request parameters body.gatewayId.
- Update API ImportHttpApi: update request parameters body.deployConfigs' type has changed.
- Update API ImportHttpApi: update request parameters body.deployConfigs' ref has changed.
- Update API ListGateways: add response parameters Body.data.items.$.gatewayEdition.
- Update API ListHttpApiOperations: add request parameters enableAuth.
- Update API UpdateHttpApi: add request parameters body.firstByteTimeout.


2025-08-06 Version: 4.4.1
- Generated python 2024-03-27 for APIG.

2025-08-05 Version: 4.4.0
- Support API CreateAndAttachPolicy.
- Support API ListPolicies.
- Support API UpdateAndAttachPolicy.


2025-07-25 Version: 4.3.2
- Update API ListPolicyClasses: add request parameters attachResourceId.
- Update API ListPolicyClasses: add request parameters gatewayId.


2025-07-24 Version: 4.3.1
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.resourceIdentifier.parentResourceId.
- Update API CreateConsumerAuthorizationRules: add request parameters body.authorizationRules.$.resourceIdentifier.resources.
- Update API CreateHttpApiRoute: add request parameters body.mcpRouteConfig.mcpStatisticsEnable.
- Update API GetDashboard: add request parameters routeId.
- Update API QueryConsumerAuthorizationRules: add request parameters resourceTypes.
- Update API UpdateHttpApiRoute: add request parameters body.mcpRouteConfig.
- Update API UpdateHttpApiRoute: add request parameters body.name.


2025-07-21 Version: 4.3.0
- Support API BatchDeleteConsumerAuthorizationRule.
- Support API CreateConsumer.
- Support API CreateConsumerAuthorizationRule.
- Support API CreateConsumerAuthorizationRules.
- Support API CreateGateway.
- Support API DeleteConsumer.
- Support API DeleteConsumerAuthorizationRule.
- Support API GetConsumer.
- Support API GetConsumerAuthorizationRule.
- Support API ListConsumers.
- Support API QueryConsumerAuthorizationRules.
- Support API RemoveConsumerAuthorizationRule.
- Support API UpdateConsumer.
- Support API UpdateConsumerAuthorizationRule.


2025-07-18 Version: 4.2.3
- Update API GetGateway: add response parameters Body.data.isp.


2025-07-17 Version: 4.2.2
- Update API CreateHttpApi: add request parameters body.modelCategory.
- Update API CreateHttpApi: add request parameters body.removeBasePathOnForward.
- Update API UpdateHttpApi: add request parameters body.removeBasePathOnForward.


2025-07-03 Version: 4.2.1
- Update API ListZones: add response parameters Body.data.items.$.supportQat.


2025-06-26 Version: 4.2.0
- Support API DeleteService.
- Update API CreateHttpApi: add request parameters body.agentProtocols.
- Update API CreateService: add request parameters body.serviceConfigs.$.agentServiceConfig.
- Update API UpdateHttpApi: add request parameters body.agentProtocols.


2025-06-11 Version: 4.1.0
- Support API ListPluginAttachments.
- Update API GetGateway: add response parameters Body.data.gatewayType.


2025-06-06 Version: 4.0.4
- Generated python 2024-03-27 for APIG.

2025-06-03 Version: 4.0.3
- Update API ListPlugins: add request parameters includeBuiltinAiGateway.


2025-05-29 Version: 4.0.2
- Update API CreateHttpApiRoute: add request parameters body.mcpRouteConfig.


2025-05-21 Version: 4.0.1
- Update API UpdateHttpApi: add request parameters body.onlyChangeConfig.


2025-05-21 Version: 4.0.0
- Support API CreatePluginAttachment.
- Support API DeletePluginAttachment.
- Support API GetPluginAttachment.
- Support API ListPlugins.
- Support API UpdatePluginAttachment.
- Update API CreateDomain: add request parameters body.gatewayType.
- Update API CreateHttpApi: add request parameters body.ingressConfig.clusterId.
- Update API CreateHttpApiRoute: add request parameters body.deployConfigs.
- Update API DeployHttpApi: add request parameters body.httpApiConfig.
- Update API DeployHttpApi: add request parameters body.restApiConfig.gatewayId.
- Update API DeployHttpApi: add request parameters body.restApiConfig.operationIds.
- Update API GetResourceOverview: add request parameters gatewayType.
- Update API GetResourceOverview: add request The number of query or body parameters has changed from zero to many.
- Update API ImportHttpApi: add request parameters body.deployConfigs.
- Update API ImportHttpApi: add request parameters body.mcpRouteId.
- Update API ListDomains: add request parameters gatewayType.
- Update API ListEnvironments: add request parameters gatewayType.
- Update API ListGateways: add request parameters gatewayType.
- Update API ListGateways: add response parameters Body.data.items.$.gatewayType.
- Update API ListGateways: add response parameters Body.data.items.$.legacy.
- Update API ListHttpApiOperations: add request parameters forDeploy.
- Update API ListHttpApiOperations: add request parameters gatewayId.
- Update API ListHttpApiRoutes: add request parameters forDeploy.
- Update API ListHttpApis: add request parameters gatewayType.
- Update API UndeployHttpApi: add request parameters body.gatewayId.
- Update API UndeployHttpApi: add request parameters body.operationId.
- Update API UpdateHttpApiRoute: add request parameters body.deployConfigs.


2025-04-14 Version: 3.2.2
- Update API ListServices: add request parameters sourceTypes.


2025-03-31 Version: 3.2.1
- Update API GetDashboard: add request parameters pluginId.
- Update API GetDashboard: add request parameters upstreamCluster.
- Update API ListHttpApis: add request parameters withAPIsPublishedToEnvironment.
- Update API ListHttpApis: add request parameters withPolicyConfigs.


2025-03-19 Version: 3.2.0
- Support API UndeployHttpApi.
- Update API CreateDomain: update param body.
- Update API CreateService: update param body.
- Update API GetDomain: update response param.
- Update API UpdateDomain: update param body.


2025-02-26 Version: 3.1.0
- Support API CreateService.
- Support API GetService.
- Support API ListHttpApiRoutes.
- Support API ListServices.


2025-02-14 Version: 3.0.0
- Support API ChangeResourceGroup.
- Support API CreateHttpApiRoute.
- Support API CreatePolicy.
- Support API CreatePolicyAttachment.
- Support API DeleteGatewaySecurityGroupRule.
- Support API DeleteHttpApiRoute.
- Support API DeletePolicy.
- Support API DeletePolicyAttachment.
- Support API DeployHttpApi.
- Support API ExportHttpApi.
- Support API GetDashboard.
- Support API GetPolicy.
- Support API GetPolicyAttachment.
- Support API GetResourceOverview.
- Support API GetTraceConfig.
- Support API ImportHttpApi.
- Support API ListPolicyClasses.
- Support API ListSslCerts.
- Support API ListZones.
- Support API RestartGateway.
- Support API UpdateGatewayFeature.
- Support API UpdateGatewayName.
- Support API UpdateHttpApiRoute.
- Support API UpdatePolicy.
- Support API UpgradeGateway.
- Update API CreateHttpApi: update param body.
- Update API GetDomain: update response param.
- Update API ListGateways: add param tag.
- Update API ListGateways: delete param tags.
- Update API ListGateways: update response param.
- Update API ListHttpApis: add param withIngressInfo.
- Update API UpdateDomain: update param body.
- Update API UpdateHttpApi: update param body.


2024-12-03 Version: 2.0.1
- Update API CreateDomain: update param body.
- Update API GetDomain: update response param.
- Update API ListHttpApiOperations: add param withPluginAttachmentByPluginId.
- Update API ListHttpApis: add param withAuthPolicyList.
- Update API ListHttpApis: add param withEnvironmentInfoById.
- Update API ListHttpApis: add param withPluginAttachmentByPluginId.
- Update API UpdateDomain: update param body.


2024-11-26 Version: 2.0.0
- Support API GetHttpApiRoute.
- Delete API CreateGatewayRoute.
- Delete API CreateGatewayService.
- Delete API CreateGatewayServiceVersion.
- Delete API CreateServiceSource.
- Delete API DeleteGatewayRoute.
- Delete API DeleteGatewayService.
- Delete API DeleteGatewayServiceVersion.
- Delete API DeleteServiceSource.
- Delete API GetGatewayRoute.
- Delete API GetGatewayService.
- Delete API ListGatewayRoutes.
- Delete API ListGatewayServices.
- Delete API OfflineGatewayRoute.
- Delete API OfflineHttpApi.
- Delete API PublishGatewayRoute.
- Delete API PublishHttpApi.
- Delete API UpdateGatewayRoute.
- Delete API UpdateGatewayService.
- Delete API UpdateGatewayServiceVersion.
- Delete API UpdateServiceSource.
- Update API CreateDomain: update param body.
- Update API CreateEnvironment: update param body.
- Update API CreateHttpApi: add param RegionId.
- Update API CreateHttpApi: update param body.
- Update API GetDomain: add param withStatistics.
- Update API GetDomain: update response param.
- Update API GetEnvironment: add param withStatistics.
- Update API GetEnvironment: add param withVpcInfo.
- Update API GetEnvironment: update response param.
- Update API GetGateway: update response param.
- Update API ListDomains: add param resourceGroupId.
- Update API ListEnvironments: add param resourceGroupId.
- Update API ListEnvironments: update response param.
- Update API ListGateways: add param resourceGroupId.
- Update API ListGateways: add param tags.
- Update API ListGateways: update response param.
- Update API ListHttpApiOperations: add param consumerAuthorizationRuleId.
- Update API ListHttpApiOperations: add param withConsumerInEnvironmentId.
- Update API ListHttpApiOperations: add param withConsumerInfoById.
- Update API ListHttpApis: add param gatewayId.
- Update API ListHttpApis: add param resourceGroupId.
- Update API ListHttpApis: add param types.
- Update API ListHttpApis: add param withAuthPolicyInEnvironmentId.
- Update API ListHttpApis: add param withConsumerInfoById.
- Update API ListHttpApis: add param withEnvironmentInfo.
- Update API ListHttpApis: delete param publishedOnly.
- Update API ListHttpApis: update param keyword.
- Update API ListHttpApis: update param name.
- Update API ListHttpApis: update param pageNumber.
- Update API ListHttpApis: update param pageSize.
- Update API UpdateDomain: update response param.
- Update API UpdateHttpApi: update param body.


2024-08-08 Version: 1.0.5
- Generated python 2024-03-27 for APIG.

2024-08-06 Version: 1.0.4
- Update API ListGateways: update response param.


2024-08-05 Version: 1.0.3
- Update API ListHttpApiOperations: add param name.
- Update API ListHttpApis: add param name.


2024-08-05 Version: 1.0.3
- Update API ListHttpApiOperations: add param name.
- Update API ListHttpApis: add param name.


2024-07-29 Version: 1.0.2
- Update API ListDomains: add param gatewayId.


2024-07-26 Version: 1.0.1
- Update API ListHttpApis: add param publishedOnly.


2024-07-25 Version: 1.0.0
- Generated python 2024-03-27 for APIG.

