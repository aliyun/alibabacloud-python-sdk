2026-12-30 Version: 10.20.0
- Support API CreateAlertRuleTemplate.
- Support API DeleteAlertRuleTemplate.
- Support API ListAlertRuleTemplate.
- Support API UpdateAlertRuleTemplate.


2026-12-28 Version: 10.19.0
- Support API CreateEvaluationTask.
- Support API CreateLicenseKey.
- Support API CreateMission.
- Support API DeleteEvaluationTask.
- Support API DeleteLicenseKey.
- Support API DescribeProductMeta.
- Support API DescribeSecurityGroupForIntranetSynthetic.
- Support API DescribeVpcForIntranetSynthetic.
- Support API GetAddonMetrics.
- Support API GetEvaluationTask.
- Support API GetLicenseKey.
- Support API ImportAlertRules.
- Support API InitCmsAlertResources.
- Support API ListAvailableRegionsForSynthetics.
- Support API ListDigitalEmployees.
- Support API ListEndpointConnectors.
- Support API ListEvaluationTasks.
- Support API ListIntegrationPolicyCollectorJobTargets.
- Support API ListLicenseKeys.
- Support API ListNotifyStrategies.
- Support API ListSiteMonitors.
- Support API ListTasks.
- Support API UnapplyAlertRuleTemplate.
- Support API UpdateAlertRuleTemplateArmsSync.
- Support API UpdateEvaluationTask.


2026-12-25 Version: 10.18.0
- Support API CreateDigitalEmployee.
- Support API CreateEscalationPolicy.
- Support API CreateSiteMonitor.
- Support API CreateSubscriptionAndNotifyStrategy.
- Support API DeleteSiteMonitor.
- Support API DisableSiteMonitor.
- Support API EnableSiteMonitor.
- Support API GetDigitalEmployee.
- Support API ListEventMetaCacheKeys.
- Support API SyncNotifyTargetFromV1.
- Support API UpdateDigitalEmployee.
- Support API UpdateEscalationPolicy.
- Support API UpdateSiteMonitor.
- Support API UpdateSubscriptionAndNotifyStrategy.
- Support API VerifyItsmOperator.


2026-12-25 Version: 10.17.0
- Support API ApplyAlertRuleTemplate.
- Support API CountAlertHistoriesByTime.
- Support API CountAlertRulesByFields.
- Support API CountIntegrationEvent.
- Support API CreateAlertRule.
- Support API CreateRcaTask.
- Support API CreateThread.
- Support API DeleteAlertRules.
- Support API DeleteEscalationPolicy.
- Support API DeleteMission.
- Support API DeleteNotifyStrategy.
- Support API DeleteServiceObservability.
- Support API DeleteSubscriptionAndNotifyStrategy.
- Support API DescribeIntranetRegions.
- Support API DescribeNotificationTargets.
- Support API DescribeVswitchForIntranetSynthetic.
- Support API DisableAlertRules.
- Support API DisableEscalationPolicy.
- Support API DisableSubscriptionAndNotifyStrategy.
- Support API EnableAlertRules.
- Support API EnableEscalationPolicy.
- Support API EnableSubscriptionAndNotifyStrategy.
- Support API EnqueueCustomEvent.
- Support API ExportAlertRules.
- Support API GetAddonAlertTemplates.
- Support API GetAlertRuleTemplate.
- Support API GetAlertRuleTemplateArmsCount.
- Support API GetArtifact.
- Support API GetEscalationPolicy.
- Support API GetMission.
- Support API GetSiteMonitor.
- Support API GetSubscriptionAndNotifyStrategy.
- Support API GetThread.
- Support API InitializeSyntheticsResources.
- Support API ListAiAgentRegistrations.
- Support API ListAlertRuleTemplates.
- Support API ListAlertRules.
- Support API ListCustomRawEventTopN.
- Support API ListEscalationPolicies.
- Support API ListEventMetaCacheAllKeys.
- Support API ListEventMetaCacheValues.
- Support API ListIncidentEvents.
- Support API ListIncidentTimelines.
- Support API ListMissions.
- Support API ListPrometheusClusters.
- Support API ListPrometheusMetrics.
- Support API ListRcaTasks.
- Support API ListTagKeys.
- Support API ListTagValues.
- Support API ListThreads.
- Support API MockSystemEvent.
- Support API PatchAlertRule.
- Support API ProxyApiForMemberAccount.
- Support API PutIncidentCommand.
- Support API SendItsmVerifyCode.
- Support API SyncAlertRulesByGroup.
- Support API SyncNotifyTargetFromV1Manually.
- Support API UpdateAlertRule.
- Support API UpdateMission.
- Support API UpdateThread.


2026-12-21 Version: 10.16.0
- Support API CreateAlertEventIntegrationPolicy.
- Support API ListIntegrationPolicyResources.


2026-12-18 Version: 10.15.1
- Update API GetAddon: add response parameters Body.data.environments.$.policies.bindEntity.
- Update API ListAddons: add response parameters Body.addons.$.environments.$.policies.bindEntity.


2026-12-17 Version: 10.15.0
- Support API CountAlertHistoriesByFields.
- Support API DescribeMetricDataForAlertPreview.
- Support API GetServiceDictionary.
- Support API ListAlertMetricGroups.
- Support API ListAlertMetrics.
- Support API ListArtifacts.
- Support API ListSubscriptionAndNotifyStrategies.
- Support API UpdateTransformerSortId.
- Update API CreateIntegrationPolicy: add request parameters body.dryRun.
- Update API DeleteAddonRelease: add request parameters dryRun.
- Update API GetIntegrationPolicy: add response parameters Body.policy.bindResource.apiServerAccess.


2026-12-15 Version: 10.14.0
- Support API CreateDigitalEmployeeSkill.
- Support API CreateNotifyStrategy.
- Support API CreateTransformer.
- Support API DeleteDigitalEmployee.
- Support API DeleteDigitalEmployeeSkill.
- Support API DeleteThread.
- Support API DeleteTransformer.
- Support API DisableAlertEventIntegrationPolicy.
- Support API DisableNotifyStrategy.
- Support API DisableTransformer.
- Support API EnableAlertEventIntegrationPolicy.
- Support API EnableNotifyStrategy.
- Support API GetAlertEventIntegrationPolicy.
- Support API GetNotifyStrategy.
- Support API ListDigitalEmployeeSkillVersions.
- Support API ResolveIncident.
- Support API UpdateAlertEventIntegrationPolicy.
- Support API UpdateAlertEventIntegrationPolicyToken.
- Support API UpdateDigitalEmployeeSkill.
- Support API UpdateTransformer.


2026-12-14 Version: 10.13.0
- Support API ListWorkspaceAddonReleases.


2026-12-10 Version: 10.12.0
- Support API CreateChat.
- Support API CreateManagedCollector.
- Support API DeleteAlertEventIntegrationPolicy.
- Support API DeleteManagedCollector.
- Support API GetDigitalEmployeeSkill.
- Support API GetIncident.
- Support API GetManagedCollector.
- Support API GetThreadData.
- Support API ListAlertEventIntegrationPolicies.
- Support API ListDigitalEmployeeSkills.
- Support API ListEventLabelCacheKeys.
- Support API ListEventLabelCacheValues.
- Support API ListIncidents.
- Support API ListManagedCollectorRuntimeVersions.
- Support API ListManagedCollectors.
- Support API ListTransformers.
- Support API RenderAlertMetric.
- Support API UpdateManagedCollector.


2026-12-04 Version: 10.11.2
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.licenseKey.
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.regionId.
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.userId.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.target.licenseKey.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.target.regionId.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.target.userId.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.licenseKey.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.regionId.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.userId.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.licenseKey.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.regionId.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.userId.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.licenseKey.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.regionId.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.userId.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.target.licenseKey.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.target.regionId.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.target.userId.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.target.licenseKey.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.target.regionId.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.target.userId.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.target.licenseKey.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.target.regionId.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.target.userId.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.target.licenseKey.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.target.regionId.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.target.userId.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.target.licenseKey.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.target.regionId.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.target.userId.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.licenseKey.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.regionId.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.target.userId.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.target.licenseKey.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.target.regionId.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.target.userId.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.licenseKey.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.regionId.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.target.userId.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.licenseKey.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.regionId.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.target.userId.


2026-12-04 Version: 10.11.1
- Generated python 2024-03-30 for Cms.

2026-11-21 Version: 10.9.1
- Update API CreateEntityStore: add request parameters dryRun.
- Update API CreateUmodel: add request parameters dryRun.
- Update API DeleteUmodelData: add request parameters dryRun.
- Update API PutWorkspace: add request parameters DryRun.
- Update API UpsertUmodelCommonSchemaRef: add request parameters dryRun.
- Update API UpsertUmodelData: add request parameters dryRun.


2026-11-12 Version: 10.9.0
- Generated python 2024-03-30 for Cms.

2026-10-28 Version: 10.8.0
- Support API ListAlertHistories.


2026-10-28 Version: 10.7.0
- Generated python 2024-03-30 for Cms.

2026-10-26 Version: 10.6.0
- Support API CreateSubscription.
- Support API DeleteSubscription.
- Support API DisableSubscription.
- Support API EnableSubscription.
- Support API GetSubscription.
- Support API ListSubscriptions.
- Support API ListUserNotifyHistories.


2026-10-26 Version: 10.5.6
- Update API CreateAddonRelease: add request parameters body.apiVersion.
- Update API CreateIntegrationPolicy: add request parameters body.apiVersion.
- Update API GetAddonSchema: add request parameters apiVersion.
- Update API GetIntegrationPolicy: add response parameters Body.policy.apiVersion.
- Update API ListAddons: add request parameters apiVersion.
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.apiVersion.


2026-10-15 Version: 10.5.4
- Update API GetIntegrationPolicy: add response parameters Body.policy.bindResource.entityUserId.
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.bindResource.entityUserId.


2026-09-21 Version: 10.5.3
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.assignments.
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.parameters.
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.projections.
- Update API CreateDataPipeline: add request parameters body.outputs.$.processors.$.config.scope.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.assignments.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.parameters.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.projections.
- Update API CreateDataPipeline: add request parameters body.processors.$.config.scope.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.assignments.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.parameters.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.projections.
- Update API CreateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.scope.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.assignments.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.parameters.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.projections.
- Update API CreateDataPipeline: add response parameters Body.pipeline.processors.$.config.scope.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.assignments.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.parameters.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.projections.
- Update API GetDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.scope.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.assignments.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.parameters.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.projections.
- Update API GetDataPipeline: add response parameters Body.pipeline.processors.$.config.scope.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.assignments.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.parameters.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.projections.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.outputs.$.processors.$.config.scope.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.assignments.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.parameters.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.projections.
- Update API ListDataPipelines: add response parameters Body.pipelines.$.processors.$.config.scope.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.assignments.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.parameters.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.projections.
- Update API PreviewDataPipeline: add request parameters body.outputs.$.processors.$.config.scope.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.assignments.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.parameters.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.projections.
- Update API PreviewDataPipeline: add request parameters body.processors.$.config.scope.
- Update API PreviewDataPipeline: add response parameters Body.diagnostics.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.assignments.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.parameters.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.projections.
- Update API UpdateDataPipeline: add request parameters body.outputs.$.processors.$.config.scope.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.assignments.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.parameters.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.projections.
- Update API UpdateDataPipeline: add request parameters body.processors.$.config.scope.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.assignments.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.parameters.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.projections.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.outputs.$.processors.$.config.scope.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.assignments.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.parameters.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.projections.
- Update API UpdateDataPipeline: add response parameters Body.pipeline.processors.$.config.scope.


2026-09-18 Version: 10.5.2
- Generated python 2024-03-30 for Cms.

2026-08-26 Version: 10.4.2
- Update API GetPrometheusInstance: add response parameters Body.prometheusInstance.storeConfig.
- Update API UpdatePrometheusInstance: add request parameters body.storeConfig.


2026-08-14 Version: 10.4.1
- Update API GetIntegrationPolicy: add response parameters Body.policy.addonNames.
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.addonNames.
- Update API ListIntegrationPolicyCustomScrapeJobRules: add request parameters collectorReleaseName.
- Update API ListIntegrationPolicyPodMonitors: add request parameters collectorReleaseName.
- Update API ListIntegrationPolicyServiceMonitors: add request parameters collectorReleaseName.


2026-08-12 Version: 10.4.0
- Support API CreateDataPipeline.
- Support API DeleteDataPipeline.
- Support API GetDataPipeline.
- Support API ListDataPipelines.
- Support API PreviewDataPipeline.
- Support API UpdateDataPipeline.


2026-08-04 Version: 10.3.1
- Update API GetWorkspace: add response parameters Body.resourceGroupId.
- Update API GetWorkspace: add response parameters Body.tags.
- Update API ListWorkspaces: add request parameters resourceGroupId.
- Update API ListWorkspaces: add request parameters tags.
- Update API ListWorkspaces: add response parameters Body.workspaces.$.resourceGroupId.
- Update API ListWorkspaces: add response parameters Body.workspaces.$.tags.
- Update API PutWorkspace: add request parameters body.resourceGroupId.
- Update API PutWorkspace: add request parameters body.tags.


2026-07-29 Version: 10.3.0
- Support API CreateServiceTask.
- Support API DeleteServiceTask.
- Support API GetServiceTask.
- Support API ListServiceTask.


2026-07-27 Version: 10.2.1
- Update API ManageAlertRules: add request parameters callSource.
- Update API QueryAlertRules: add request parameters queryJson.


2026-07-14 Version: 10.2.0
- Support API CreateNotifyPolicy.
- Support API DeleteNotifyPolicy.
- Support API DisableNotifyPolicy.
- Support API EnableNotifyPolicy.
- Support API GetNotifyPolicy.
- Support API ListNotifyPolicies.
- Support API UpdateNotifyPolicy.


2026-07-09 Version: 10.1.0
- Support API CreateServiceRecord.
- Support API DeleteServiceRecord.
- Support API GetServiceRecord.
- Support API ListServiceRecords.
- Support API UpdateServiceRecord.


2026-07-09 Version: 10.0.1
- Update API CreatePrometheusInstance: add request parameters body.resourceGroupId.
- Update API ListAlertRobots: add response parameters Body.robots.$.robotSignKey.
- Update API ListPrometheusInstances: add response parameters Body.prometheusInstances.$.resourceGroupId.
- Update API ListPrometheusViews: add response parameters Body.prometheusViews.$.resourceGroupId.


2026-06-11 Version: 10.0.0
- Support API OpenCmsService.
- Update API DescribeRegions: add request parameters RegionId.
- Update API DescribeRegions: change request The number of host parameters has changed.
- Update API GetCloudResourceData: add response parameters Body.responseStatus.
- Update API ListAddonReleases: add request parameters maxResults.
- Update API ListAddonReleases: add request parameters nextToken.
- Update API ListAddonReleases: add response parameters Body.nextToken.


2026-05-17 Version: 9.2.2
- Generated python 2024-03-30 for Cms.

2026-05-13 Version: 9.2.1
- Update API DescribeMetricMetaList: add request parameters keywords.
- Update API DescribeMetricMetaList: add response parameters Body.resources.$.metaFormat.
- Update API GetPipeline: add response parameters Body.source.logstore.query.


2026-05-08 Version: 9.2.0
- Support API AddContexts.
- Support API CreateContextStore.
- Support API CreateContextStoreAPIKey.
- Support API DeleteContext.
- Support API DeleteContextStore.
- Support API DeleteContextStoreAPIKey.
- Support API DeleteContexts.
- Support API GetContext.
- Support API GetContextStore.
- Support API ListContextStoreAPIKeys.
- Support API ListContextStores.
- Support API SearchContext.
- Support API UpdateContext.
- Support API UpdateContextStore.


2026-05-08 Version: 9.1.0
- Support API CreatePipeline.
- Support API DeletePipeline.
- Support API GetPipeline.
- Support API ListPipelines.
- Support API UpdatePipeline.


2026-04-30 Version: 9.0.1
- Generated python 2024-03-30 for Cms.

2026-04-27 Version: 9.0.0
- Update API SearchMemories: add request parameters body.retrievalOption.
- Update API SearchMemories: delete request parameters body.retrieveLevel.


2026-04-24 Version: 8.1.0
- Support API DescribeMetricMetaList.


2026-04-24 Version: 8.0.1
- Update API GetPrometheusInstance: add response parameters Body.prometheusInstance.httpApiInternalUrl.
- Update API GetPrometheusInstance: add response parameters Body.prometheusInstance.pushGatewayInternalUrl.
- Update API GetPrometheusInstance: add response parameters Body.prometheusInstance.remoteReadInternalUrl.
- Update API GetPrometheusInstance: add response parameters Body.prometheusInstance.remoteWriteInternalUrl.
- Update API GetPrometheusView: add response parameters Body.prometheusView.httpApiInternalUrl.
- Update API GetPrometheusView: add response parameters Body.prometheusView.remoteReadInternalUrl.
- Update API ListPrometheusVirtualInstances: add request parameters maxResults.
- Update API ListPrometheusVirtualInstances: add request parameters nextToken.
- Update API ListPrometheusVirtualInstances: add response parameters Body.maxResults.
- Update API ListPrometheusVirtualInstances: add response parameters Body.nextToken.
- Update API ListPrometheusVirtualInstances: add response parameters Body.totalCount.


2026-04-23 Version: 8.0.0
- Delete API CreateChat.
- Delete API CreateDigitalEmployee.
- Delete API CreateDigitalEmployeeSkill.
- Delete API CreateThread.
- Delete API DeleteDigitalEmployee.
- Delete API DeleteDigitalEmployeeSkill.
- Delete API DeleteThread.
- Delete API GetDigitalEmployee.
- Delete API GetDigitalEmployeeSkill.
- Delete API GetThread.
- Delete API GetThreadData.
- Delete API ListDigitalEmployeeSkillVersions.
- Delete API ListDigitalEmployeeSkills.
- Delete API ListDigitalEmployees.
- Delete API ListThreads.
- Delete API UpdateDigitalEmployee.
- Delete API UpdateDigitalEmployeeSkill.
- Delete API UpdateThread.


2026-04-17 Version: 7.1.0
- Support API ListAlertRobots.
- Support API ListContactGroups.
- Support API ListContacts.


2026-04-17 Version: 7.1.0
- Support API ListAlertRobots.
- Support API ListContactGroups.
- Support API ListContacts.


2026-04-17 Version: 7.0.2
- Update API SearchMemories: add request parameters body.searchType.


2026-04-14 Version: 7.0.1
- Update API CreatePrometheusVirtualInstance: add request parameters body.tenantId.
- Update API ListPrometheusVirtualInstances: add request parameters tenantId.


2026-04-10 Version: 7.0.0
- Update API GetMemories: add request parameters body.filters.
- Update API SearchMemories: add request parameters body.filters.
- Update API SearchMemories: add request parameters body.retrieveLevel.
- Update API SearchMemories: add request parameters body.threshold.
- Update API SearchMemories: delete request parameters body.metadata.
- Update API SearchMemories: update response parameters Body.results.$.metadata' type has changed.


2026-04-02 Version: 6.4.0
- Support API CreateDataset.
- Support API DeleteDataset.
- Support API DeletePrometheusVirtualInstance.
- Support API ExecuteQuery.
- Support API GetDataset.
- Support API ListDatasets.
- Support API UpdateDataset.


2026-03-27 Version: 6.3.0
- Support API CreateDeliveryTask.
- Support API DeleteDeliveryTask.
- Support API GetDeliveryTask.
- Support API ListDeliveryTasks.
- Support API UpdateDeliveryTask.
- Update API CreateMemoryStore: add request parameters body.sourceType.
- Update API CreateMemoryStore: add request parameters body.traceSourceConfig.
- Update API GetMemoryStore: add response parameters Body.sourceType.
- Update API GetMemoryStore: add response parameters Body.traceSourceConfig.


2026-03-24 Version: 6.2.4
- Update API CreateAlertWebhook: add request parameters body.workspace.
- Update API ListAlertWebhooks: add request parameters workspace.
- Update API ListAlertWebhooks: add response parameters Body.webhooks.$.workspace.


2026-03-20 Version: 6.2.3
- Update API AddMemories: add request parameters body.timestamp.
- Update API GetMemories: add response parameters Body.results.$.appId.
- Update API GetMemory: add response parameters Body.agentId.
- Update API GetMemory: add response parameters Body.appId.
- Update API GetMemory: add response parameters Body.runId.
- Update API GetMemory: add response parameters Body.userId.


2026-03-19 Version: 6.2.2
- Update API GetMemoryStore: add response parameters Body.shortTermStorage.
- Update API ListMemoryStores: add response parameters Body.total.


2026-03-17 Version: 6.2.1
- Update API CreateThread: add request parameters body.attributes.
- Update API GetThread: add response parameters Body.attributes.
- Update API ListThreads: add response parameters Body.threads.$.attributes.
- Update API UpdateThread: add request parameters body.attributes.


2026-03-10 Version: 6.2.0
- Support API AddMemories.
- Support API CreateMemoryStore.
- Support API DeleteMemories.
- Support API DeleteMemory.
- Support API DeleteMemoryStore.
- Support API GetMemories.
- Support API GetMemory.
- Support API GetMemoryHistory.
- Support API GetMemoryStore.
- Support API ListMemoryStores.
- Support API SearchMemories.
- Support API UpdateMemory.
- Support API UpdateMemoryStore.


2026-02-24 Version: 6.1.0
- Support API CreateDigitalEmployeeSkill.
- Support API DeleteDigitalEmployeeSkill.
- Support API GetDigitalEmployeeSkill.
- Support API ListDigitalEmployeeSkillVersions.
- Support API ListDigitalEmployeeSkills.
- Support API UpdateDigitalEmployeeSkill.


2026-02-02 Version: 6.0.1
- Update API CreateDigitalEmployee: add request parameters body.resourceGroupId.
- Update API CreateDigitalEmployee: add request parameters body.tags.
- Update API GetDigitalEmployee: add response parameters Body.resourceGroupId.
- Update API GetDigitalEmployee: add response parameters Body.tags.
- Update API ListDigitalEmployees: add request parameters resourceGroupId.
- Update API ListDigitalEmployees: add request parameters tags.
- Update API ListDigitalEmployees: add response parameters Body.digitalEmployees.$.resourceGroupId.
- Update API ListDigitalEmployees: add response parameters Body.digitalEmployees.$.tags.


2026-01-23 Version: 6.0.0
- Update API ListAggTaskGroups: delete response parameters Body.aggTaskGroups.$.tags.
- Update API ListIntegrationPolicies: delete response parameters Body.policies.$.tags.
- Update API ListPrometheusInstances: add request parameters workspace.
- Update API ListPrometheusInstances: delete response parameters Body.prometheusInstances.$.resourceGroupId.
- Update API ListPrometheusInstances: delete response parameters Body.prometheusInstances.$.tags.
- Update API ListPrometheusViews: delete response parameters Body.prometheusViews.$.resourceGroupId.
- Update API ListPrometheusViews: delete response parameters Body.prometheusViews.$.tags.


2026-01-20 Version: 5.0.0
- Update API CreateChat: add response parameters Body.messages.$.artifacts.
- Update API CreateChat: add response parameters Body.messages.$.events.
- Update API CreateChat: add response parameters Body.messages.$.version.
- Update API CreateChat: update response parameters Body.messages.$.timestamp' type has changed.
- Update API CreateChat: update response parameters Body.messages.$.timestamp' format has changed.
- Update API CreateDigitalEmployee: add request parameters body.knowledges.sop.
- Update API GetDigitalEmployee: add response parameters Body.knowledges.sop.
- Update API GetThreadData: add response parameters Body.data.
- Update API GetThreadData: delete response parameters Body.messages.
- Update API ListDigitalEmployees: add request parameters displayName.
- Update API ListDigitalEmployees: add response parameters Body.digitalEmployees.$.knowledges.sop.
- Update API UpdateDigitalEmployee: add request parameters body.knowledges.sop.


2026-01-06 Version: 4.2.0
- Support API CreateServiceObservability.
- Update API CreateIntegrationPolicy: add request parameters body.entityGroup.clusterNamespace.
- Update API GetDigitalEmployee: add response parameters Body.employeeType.
- Update API ListDigitalEmployees: add request parameters employeeType.
- Update API ListDigitalEmployees: add response parameters Body.digitalEmployees.$.employeeType.


2025-12-30 Version: 4.1.0
- Support API ChangeResourceGroup.
- Support API ListTagResources.
- Support API TagResources.
- Support API UntagResources.


2025-12-29 Version: 4.0.0
- Update API DeleteThread: delete response parameters Body.deleted.


2025-12-26 Version: 3.6.1
- Update API CreateService: add request parameters body.resourceGroupId.
- Update API CreateService: add request parameters body.tags.
- Update API GetService: add response parameters Body.service.resourceGroupId.
- Update API GetService: add response parameters Body.service.tags.
- Update API ListServices: add request parameters resourceGroupId.
- Update API ListServices: add request parameters serviceName.
- Update API ListServices: add request parameters tags.
- Update API ListServices: add response parameters Body.services.$.resourceGroupId.


2025-12-25 Version: 3.6.0
- Support API CreateChat.
- Support API CreateDigitalEmployee.
- Support API CreateThread.
- Support API DeleteDigitalEmployee.
- Support API DeleteThread.
- Support API GetDigitalEmployee.
- Support API GetThread.
- Support API GetThreadData.
- Support API ListDigitalEmployees.
- Support API ListThreads.
- Support API UpdateDigitalEmployee.
- Support API UpdateThread.


2025-11-27 Version: 3.5.0
- Support API CreateBizTrace.
- Support API DeleteBizTrace.
- Support API GetAddon.
- Support API GetAddonCodeTemplate.
- Support API GetAddonSchema.
- Support API GetBizTrace.
- Support API GetIntegrationVersionForCS.
- Support API ListAddons.
- Support API ListBizTraces.
- Support API ListIntegrationPolicyAddons.
- Support API ListIntegrationPolicyCollectors.
- Support API UpdateBizTrace.


2025-11-26 Version: 3.4.0
- Support API CreateCloudResource.
- Support API DeleteCloudResource.
- Support API DescribeRegions.
- Support API GetCloudResource.
- Support API GetCloudResourceData.
- Support API GetCmsService.
- Support API GetPrometheusUserSetting.
- Support API ListIntegrationPolicyServiceMonitors.
- Support API UpdatePrometheusUserSetting.


2025-11-10 Version: 3.3.0
- Support API DeleteUmodelCommonSchemaRef.
- Support API GetUmodelCommonSchemaRef.
- Support API UpdateNotifyStrategy.
- Support API UpdateSubscription.
- Support API UpsertUmodelCommonSchemaRef.


2025-10-30 Version: 3.2.5
- Update API CreateIntegrationPolicy: add request parameters body.entityGroup.entityUserId.
- Update API GetIntegrationPolicy: add response parameters Body.policy.csUmodelStatus.
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.csUmodelStatus.
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.feePackage.


2025-10-20 Version: 3.2.4
- Update API ListIntegrationPolicyDashboards: add request parameters language.
- Update API ListIntegrationPolicyDashboards: add response parameters Body.dashboards.$.engine.


2025-10-15 Version: 3.2.3
- Update API ListIntegrationPolicies: add request parameters bindResourceId.
- Update API ListIntegrationPolicyDashboards: add response parameters Body.dashboards.$.name.


2025-10-14 Version: 3.2.2
- Update API ListIntegrationPolicies: add response parameters Body.policies.$.managedInfo.eniId.


2025-10-13 Version: 3.2.1
- Update API CreateIntegrationPolicy: add request parameters body.entityGroup.disablePolicyShare.


2025-09-28 Version: 3.2.0
- Support API ListIntegrationPolicies.
- Support API ListIntegrationPolicyDashboards.


2025-09-24 Version: 3.1.1
- Generated python 2024-03-30 for Cms.

2025-09-10 Version: 3.1.0
- Support API CreateAddonRelease.
- Support API CreateAggTaskGroup.
- Support API CreateIntegrationPolicy.
- Support API CreatePrometheusView.
- Support API CreatePrometheusVirtualInstance.
- Support API DeleteAddonRelease.
- Support API DeleteAggTaskGroup.
- Support API DeleteIntegrationPolicy.
- Support API DeletePrometheusInstance.
- Support API DeletePrometheusView.
- Support API GetAddonRelease.
- Support API GetAggTaskGroup.
- Support API GetIntegrationPolicy.
- Support API GetPrometheusInstance.
- Support API GetPrometheusView.
- Support API ListAddonReleases.
- Support API ListAggTaskGroups.
- Support API ListIntegrationPolicyCustomScrapeJobRules.
- Support API ListIntegrationPolicyPodMonitors.
- Support API ListIntegrationPolicyStorageRequirements.
- Support API ListPrometheusDashboards.
- Support API ListPrometheusInstances.
- Support API ListPrometheusViews.
- Support API ListPrometheusVirtualInstances.
- Support API UpdateAddonRelease.
- Support API UpdateAggTaskGroup.
- Support API UpdateAggTaskGroupStatus.
- Support API UpdateIntegrationPolicy.
- Support API UpdatePrometheusInstance.
- Support API UpdatePrometheusView.
- Update API GetEntityStoreData: add response parameters Body.responseStatus.


2025-08-12 Version: 3.0.0
- Update API CreateUmodel: delete request parameters body.commonSchemaRef.
- Update API GetUmodel: delete response parameters Body.commonSchemaRef.$.items.
- Update API UpdateUmodel: delete request parameters body.commonSchemaRef.


2025-07-25 Version: 2.3.0
- Support API CreateTicket.


2025-07-24 Version: 2.2.0
- Support API CreateService.
- Support API DeleteService.
- Support API GetService.
- Support API ListServices.
- Support API UpdateService.


2025-07-23 Version: 2.1.0
- Support API GetServiceObservability.
- Update API ListAlertActions: add response parameters Body.alertActions.$.ebParam.
- Update API ListAlertActions: add response parameters Body.alertActions.$.fc3Param.


2025-05-13 Version: 2.0.0
- Support API CreateEntityStore.
- Support API CreatePrometheusInstance.
- Support API CreateUmodel.
- Support API DeleteEntityStore.
- Support API DeleteUmodel.
- Support API DeleteUmodelData.
- Support API DeleteWorkspace.
- Support API GetEntityStore.
- Support API GetEntityStoreData.
- Support API GetUmodel.
- Support API GetUmodelData.
- Support API GetWorkspace.
- Support API ListWorkspaces.
- Support API PutWorkspace.
- Support API UpdateUmodel.
- Support API UpsertUmodelData.
- Update API ListAlertActions: add request parameters RegionId.
- Update API ListAlertActions: delete request parameters regionId.


2024-11-04 Version: 1.0.0
- Generated python 2024-03-30 for Cms.

