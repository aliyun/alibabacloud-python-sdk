2026-12-31 Version: 6.25.0
- Support API UpdateGatewayElasticPolicy.


2026-12-09 Version: 6.24.0
- Support API CreateNacosSkillDraft.
- Support API DeleteNacosSkill.
- Support API ForcePublishNacosSkillVersion.
- Support API GetNacosSkillDetail.
- Support API ListNacosSkills.
- Support API OfflineNacosSkill.
- Support API OnlineNacosSkill.
- Support API PublishNacosSkillVersion.
- Support API RedraftNacosSkillVersion.
- Support API SubmitNacosSkillVersion.
- Support API UpdateNacosSkillBizTags.
- Support API UpdateNacosSkillDraft.
- Support API UpdateNacosSkillLabels.
- Support API UpdateNacosSkillScope.
- Support API UploadNacosSkillViaOss.


2026-11-07 Version: 6.23.4
- Update API GetGatewayConfig: add response parameters Body.Data.LogRequestResponseConfig.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.EnableWaf.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.SupportWaf.
- Update API ListGatewayDomain: add response parameters Body.Data.$.EnableWaf.
- Update API ListGatewayDomain: add response parameters Body.Data.$.SupportWaf.
- Update API UpdateGatewayDomain: add request parameters EnableWaf.


2026-03-16 Version: 6.23.2
- Update API AddGatewayDomain: add request parameters CaCertIdentifier.
- Update API AddGatewayDomain: add request parameters MtlsEnabled.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.CaCertIdentifier.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.MtlsEnabled.
- Update API UpdateGatewayDomain: add request parameters CaCertIdentifier.
- Update API UpdateGatewayDomain: add request parameters MtlsEnabled.


2026-01-20 Version: 6.23.1
- Update API QueryConfig: add response parameters Body.Data.NacosRunningEnv.fencePolicy.serviceName.


2026-01-14 Version: 6.23.0
- Support API DeleteBlackWhiteList.
- Support API DeleteGatewayAuth.
- Support API ListGatewayAuth.
- Support API UpdateGatewayAuth.


2025-12-23 Version: 6.22.2
- Update API ListNacosConfigs: add response parameters Body.Configurations.$.ConfigTags.
- Update API ListNacosConfigs: add response parameters Body.Configurations.$.Description.
- Update API QueryConfig: add response parameters Body.Data.PrometheusSdProtocolEnabled.
- Update API QueryConfig: add response parameters Body.Data.NacosRunningEnv.fenceEnabled.
- Update API QueryConfig: add response parameters Body.Data.NacosRunningEnv.fencePolicy.


2025-12-10 Version: 6.22.1
- Update API GetGatewayConfig: add response parameters Body.Data.LiteMetrics.
- Update API GetGatewayConfig: add response parameters Body.Data.PreserveExternalRequestID.


2025-11-26 Version: 6.22.0
- Support API QueryNacosGrayConfig.


2025-11-06 Version: 6.21.3
- Update API GetNacosMcpServer: add response parameters Body.Data.ToolSpec.ToolDecryptStatus.


2025-11-06 Version: 6.21.3
- Update API GetNacosMcpServer: add response parameters Body.Data.ToolSpec.ToolDecryptStatus.


2025-10-09 Version: 6.21.2
- Update API CreateNacosMcpServer: add request parameters EncryptToolSpec.
- Update API GetNacosMcpServer: add response parameters Body.Data.ToolSpec.SecuritySchemes.
- Update API GetNacosMcpServer: add response parameters Body.Data.ToolSpec.SpecificationType.


2025-08-22 Version: 6.21.1
- Update API GetAppMessageQueueRoute: add response parameters Body.Data.GrayBaseTags.
- Update API UpdateMessageQueueRoute: add request parameters GrayBaseTags.


2025-08-14 Version: 6.21.0
- Support API CreateNacosMcpServer.
- Support API DeleteNacosMcpServer.
- Support API GetNacosMcpServer.
- Support API ListNacosMcpServers.


2025-08-13 Version: 6.20.1
- Update API ListGateway: add response parameters Body.Data.Result.$.GatewayEntry.$.Ipv6List.
- Update API ListGateway: add response parameters Body.Data.Result.$.GatewayEntry.$.Status.


2025-08-01 Version: 6.20.0
- Support API CreateSentinelBlockFallbackDefinition.
- Update API AddGatewayDomain: add request parameters TlsCipherSuitesConfigJSON.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.TlsCipherSuitesConfig.
- Update API ListGatewayDomain: add response parameters Body.Data.$.TlsCipherSuitesConfig.
- Update API UpdateGatewayDomain: add request parameters TlsCipherSuitesConfigJSON.


2025-06-19 Version: 6.19.2
- Update API ListClusters: add request parameters VpcId.


2025-06-09 Version: 6.19.1
- Update API UpdateAcl: add request parameters NetworkType.


2025-06-09 Version: 6.19.1
- Update API UpdateAcl: add request parameters NetworkType.


2025-05-08 Version: 6.19.0
- Support API CreateWebFlowRule.
- Support API DeleteWebFlowRules.
- Support API ListWebFlowRules.
- Support API UpdateWebFlowRule.
- Update API ImportServices: add request parameters ServiceList.$.SaeAppId.
- Update API PullServices: add response parameters Body.Data.$.Services.$.SaeAppId.


2025-04-23 Version: 6.18.6
- Update API QueryConfig: add response parameters Body.Data.NacosRunningEnv.grayAuth.


2025-04-21 Version: 6.18.5
- Generated python 2019-05-31 for mse.

2025-04-15 Version: 6.18.4
- Update API GetGovernanceKubernetesCluster: add response parameters Body.Data.PilotVersion.
- Update API GetGovernanceKubernetesCluster: add response parameters Body.Data.VersionLifeCycle.
- Update API QueryGovernanceKubernetesCluster: add response parameters Body.Data.Result.$.PilotVersion.
- Update API QueryGovernanceKubernetesCluster: add response parameters Body.Data.Result.$.VersionLifeCycle.


2025-04-08 Version: 6.18.3
- Update API AddGateway: add request parameters ManagedEntryNetworkType.
- Update API GetGatewayConfig: add response parameters Body.Data.EnableGzipHardwareAccelerate.
- Update API GetGatewayDomainDetail: add response parameters Body.Data.IsManaged.
- Update API ListGatewayDomain: add response parameters Body.Data.$.IsManaged.
- Update API ListGatewayZone: add response parameters Body.Data.$.SupportQat.


2025-04-02 Version: 6.18.2
- Update API ListClusters: add response parameters Body.Data.$.VersionLifecycle.
- Update API ListGateway: add response parameters Body.Data.Result.$.GatewayEntry.
- Update API ListGateway: add response parameters Body.Data.Result.$.VersionLifecycle.
- Update API QueryClusterDetail: add response parameters Body.Data.VersionLifecycle.
- Update API QueryClusterInfo: add response parameters Body.Data.VersionLifecycle.


2025-03-25 Version: 6.18.1
- Update API AddGatewayServiceVersion: update response param.
- Update API CreateApplication: add param Tags.
- Update API CreateNamespace: add param Tag.
- Update API DeleteGateway: update response param.
- Update API DeleteGatewayServiceVersion: update response param.
- Update API GetApplicationList: add param Tags.
- Update API GetApplicationList: update response param.
- Update API ListNamespaces: add param Tag.
- Update API ListNamespaces: update response param.
- Update API QueryClusterDetail: update response param.
- Update API UpdateGatewayName: update response param.
- Update API UpdateGatewayServiceTrafficPolicy: update response param.
- Update API UpdateGatewayServiceVersion: update response param.


2025-03-17 Version: 6.18.0
- Support API UpdateGatewayConfig.


2025-02-20 Version: 6.17.3
- Update API GetGatewayConfig: update response param.
- Update API ListClusterHealthCheckTask: update response param.


2025-02-20 Version: 6.17.3
- Update API GetGatewayConfig: update response param.
- Update API ListClusterHealthCheckTask: update response param.


2025-01-13 Version: 6.17.0
- Support API GetLocalityRule.
- Support API UpdateLocalityRule.
- Update API AddGatewayRoute: update param EnableWaf.
- Update API CreateFlowRule: add param LimitApp.
- Update API CreateFlowRule: update response param.
- Update API CreateIsolationRule: add param LimitApp.
- Update API CreateIsolationRule: update response param.
- Update API ListFlowRules: update response param.
- Update API ListIsolationRules: update response param.
- Update API QueryAllSwimmingLane: update response param.
- Update API UpdateFlowRule: add param LimitApp.
- Update API UpdateFlowRule: update response param.
- Update API UpdateGatewayRoute: update param EnableWaf.
- Update API UpdateIsolationRule: add param LimitApp.
- Update API UpdateIsolationRule: update response param.


2024-12-26 Version: 6.16.2
- Update API QueryAllSwimmingLane: update response param.


2024-12-26 Version: 6.16.2
- Update API QueryAllSwimmingLane: update response param.


2024-12-20 Version: 6.16.1
- Update API GetApplicationInstanceList: update param AppName.
- Update API GetServiceListPage: update param AppName.
- Update API ImportServices: add param SourceId.
- Update API PullServices: add param SourceId.
- Update API PullServices: update response param.


2024-12-09 Version: 6.16.0
- Support API CreateNamespace.
- Support API ListNamespaces.
- Update API GetGatewayServiceDetail: update response param.
- Update API GetPluginConfig: update response param.
- Update API GetPlugins: update response param.
- Update API ImportServices: update param ServiceList.
- Update API ListGatewayService: update response param.
- Update API UpdateGatewayService: add param DnsServerList.


2024-12-09 Version: 6.16.0
- Support API CreateNamespace.
- Support API ListNamespaces.
- Update API GetGatewayServiceDetail: update response param.
- Update API GetPluginConfig: update response param.
- Update API GetPlugins: update response param.
- Update API ImportServices: update param ServiceList.
- Update API ListGatewayService: update response param.
- Update API UpdateGatewayService: add param DnsServerList.


2024-11-29 Version: 6.15.1
- Update API ListServiceSource: update response param.


2024-11-21 Version: 6.15.0
- Support API UpdateGatewayService.
- Update API CreateNacosConfig: update param Content.
- Update API GetNacosConfig: update response param.
- Update API ListListenersByConfig: add param ExtGrayRules.
- Update API ListListenersByConfig: update response param.
- Update API ListNacosConfigs: update param RequestPars.
- Update API UpdateCluster: update param ClusterAliasName.
- Update API UpdateNacosConfig: update param Content.
- Update API UpdateNacosGrayConfig: add param GrayRuleName.
- Update API UpdateNacosGrayConfig: add param GrayRulePriority.
- Update API UpdateNacosGrayConfig: add param OpType.
- Update API UpdateNacosGrayConfig: update param RequestPars.


2024-10-11 Version: 6.14.0
- Support API InitializeServiceLinkRole.
- Update API AddGatewayAuth: update param ExternalAuthZJSON.
- Update API GetGatewayAuthDetail: update response param.


2024-09-25 Version: 6.13.1
- Update API GetServiceListPage: update response param.


2024-09-13 Version: 6.13.0
- Support API ChangeResourceGroup.


2024-09-10 Version: 6.12.1
- Update API CreateOrUpdateSwimmingLane: update param GatewaySwimmingLaneRouteJson.
- Update API CreateOrUpdateSwimmingLaneGroup: add param SwimVersion.
- Update API GetGatewayServiceDetail: update response param.
- Update API ListEngineNamespaces: update response param.
- Update API ListGateway: update response param.
- Update API ListGatewayRoute: update response param.
- Update API QueryAllSwimmingLane: update response param.
- Update API QueryAllSwimmingLaneGroup: update response param.


2024-08-15 Version: 6.12.0
- Support API UpdateNacosGrayConfig.


2024-08-12 Version: 6.11.0
- Support API GetGatewayConfig.


2024-08-02 Version: 6.10.0
- Support API GatewayBlackWhiteList.
- Update API CloneNacosConfig: add param DataIds.
- Update API CloneNacosConfig: update param Ids.
- Update API CloneNacosConfig: update response param.


2024-07-25 Version: 6.9.0
- Support API CreatePluginConfig.
- Support API DeletePluginConfig.
- Support API EnableHttp2.
- Support API PreserveHeaderFormat.
- Update API GetKubernetesSource: update response param.


2024-06-27 Version: 6.8.2
- Update API AddMigrationTask: add param SyncType.
- Update API AddMigrationTask: update response param.
- Update API GetServiceListeners: update param ClusterId.
- Update API ImportNacosConfig: update response param.
- Update API ListAnsInstances: update param ClusterId.
- Update API ListAnsServiceClusters: update param ClusterId.
- Update API ListAnsServices: update param ClusterId.
- Update API ListAnsServices: update param InstanceId.
- Update API ListMigrationTask: update response param.
- Update API UpdateConfig: update param AutopurgePurgeInterval.
- Update API UpdateConfig: update param AutopurgeSnapRetainCount.
- Update API UpdateConfig: update param ConfigType.
- Update API UpdateConfig: update param InitLimit.
- Update API UpdateConfig: update param JuteMaxbuffer.
- Update API UpdateConfig: update param MaxClientCnxns.
- Update API UpdateConfig: update param OpenSuperAcl.
- Update API UpdateConfig: update param SyncLimit.
- Update API UpdateConfig: update param TickTime.
- Update API UpdateMigrationTask: add param SyncType.
- Update API UpdateMigrationTask: update response param.


2024-06-21 Version: 6.8.1
- Update API AddGateway: add param ClbNetworkType.
- Update API AddGateway: update param NlbNetworkType.


2024-06-17 Version: 6.8.0
- Support API EnableProxyProtocol.


2024-06-12 Version: 6.7.1
- Update API QueryConfig: update response param.
- Update API UpdateConfig: add param AuthEnabled.
- Update API UpdateConfig: add param Enable4lw.


2024-06-12 Version: 6.7.0
- Support API ListGatewayZone.
- Update API GetPluginConfig: update response param.
- Update API UpdatePluginConfig: add param ResourceIdList.
- Update API UpdatePluginConfig: update param GatewayId.
- Update API UpdatePluginConfig: update param GatewayUniqueId.
- Update API UpdatePluginConfig: update param GmtCreate.
- Update API UpdatePluginConfig: update param GmtModified.
- Update API UpdatePluginConfig: update param PluginId.
- Update API UpdatePluginConfig: update response param.


2024-05-29 Version: 6.6.3
- Update API CreateCircuitBreakerRule: update param ResourceType.
- Update API CreateFlowRule: update param ResourceType.
- Update API CreateOrUpdateSwimmingLane: add param PathIndependentPercentageEnable.
- Update API CreateOrUpdateSwimmingLane: update param GatewaySwimmingLaneRouteJson.
- Update API CreateOrUpdateSwimmingLane: update response param.
- Update API QueryAllSwimmingLane: update response param.
- Update API QuerySwimmingLaneById: update response param.


2024-05-08 Version: 6.6.2
- Generated python 2019-05-31 for mse.

2024-05-07 Version: 6.6.1
- Update API GetGatewayServiceDetail: update response param.
- Update API GetMseSource: add param VpcId.
- Update API ListGatewayService: update response param.


2024-04-24 Version: 6.6.0
- Support API CloneSentinelRuleFromAhas.


2024-04-17 Version: 6.5.0
- Support API BindSentinelBlockFallbackDefinition.
- Support API ListSentinelBlockFallbackDefinitions.


2024-04-11 Version: 6.4.1
- Generated python 2019-05-31 for mse.

2024-04-11 Version: 6.4.0
- Support API CreateGatewayCircuitBreakerRule.
- Support API CreateGatewayFlowRule.
- Support API CreateGatewayIsolationRule.
- Support API DeleteGatewayCircuitBreakerRule.
- Support API DeleteGatewayFlowRule.
- Support API DeleteGatewayIsolationRule.
- Support API ListGatewayCircuitBreakerRule.
- Support API ListGatewayFlowRule.
- Support API ListGatewayIsolationRule.
- Support API UpdateGatewayCircuitBreakerRule.
- Support API UpdateGatewayFlowRule.
- Support API UpdateGatewayIsolationRule.


2024-04-11 Version: 6.3.3
- Update API AddGatewayAuth: add param AuthResourceConfig.
- Update API AddGatewayAuth: add param AuthResourceMode.
- Update API AddGatewayAuth: update response param.
- Update API GetGatewayAuthDetail: update response param.


2024-04-10 Version: 6.3.2
- Update API ListListenersByConfig: update response param.
- Update API ListListenersByIp: update response param.


2024-04-07 Version: 6.3.1
- Generated python 2019-05-31 for mse.

2024-03-14 Version: 6.3.0
- Support API AddGatewayAuth.
- Support API CreateIsolationRule.
- Support API DeleteIsolationRules.
- Support API GetGatewayAuthDetail.
- Support API ListIsolationRules.
- Support API UpdateIsolationRule.
- Update API CreateOrUpdateSwimmingLane: update param GatewaySwimmingLaneRouteJson.
- Update API CreateOrUpdateSwimmingLaneGroup: add param CanaryModel.
- Update API CreateOrUpdateSwimmingLaneGroup: add param Paths.
- Update API CreateOrUpdateSwimmingLaneGroup: add param RouteIds.
- Update API CreateOrUpdateSwimmingLaneGroup: update response param.
- Update API ListClusterTypes: update response param.
- Update API QueryAllSwimmingLane: update response param.
- Update API QueryAllSwimmingLaneGroup: update response param.


2024-02-29 Version: 6.2.0
- Support API AddGatewayAuth.
- Support API CreateIsolationRule.
- Support API DeleteIsolationRules.
- Support API GetGatewayAuthDetail.
- Support API ListIsolationRules.
- Support API UpdateIsolationRule.
- Update API ListClusterTypes: update response param.


2024-02-23 Version: 6.1.0
- Support API AddGatewayAuth.
- Support API GetGatewayAuthDetail.
- Update API ListClusterTypes: update response param.


2024-02-22 Version: 6.0.0
- Support API AddGatewayAuth.
- Support API GetGatewayAuthDetail.


2024-02-20 Version: 5.3.0
- Support API AddGatewayAuth.
- Support API GetGatewayAuthDetail.


2024-01-31 Version: 5.2.12
- Update API UpdateClusterSpecadd AutoPay param.
add PubNetworkFlow param.
update response param.


2024-01-29 Version: 5.2.11
- Update API GetGatewayRouteDetailupdate response param.


2024-01-25 Version: 5.2.10
- Generated python 2019-05-31 for mse.

2024-01-19 Version: 5.2.9
- Generated python 2019-05-31 for mse.

2024-01-18 Version: 5.2.8
- Generated python 2019-05-31 for mse.

2023-12-20 Version: 5.2.7
- Generated python 2019-05-31 for mse.

2023-12-20 Version: 5.2.7
- Generated python 2019-05-31 for mse.

2023-12-19 Version: 5.2.6
- Generated python 2019-05-31 for mse.

2023-12-11 Version: 5.2.5
- Generated python 2019-05-31 for mse.

2023-11-08 Version: 5.2.4
- Generated python 2019-05-31 for mse.

2023-10-19 Version: 5.2.3
- Generated python 2019-05-31 for mse.

2023-10-12 Version: 5.2.2
- Generated python 2019-05-31 for mse.

2023-09-20 Version: 5.2.1
- Generated python 2019-05-31 for mse.

2023-09-19 Version: 5.2.0
- Generated python 2019-05-31 for mse.

2023-09-18 Version: 5.1.1
- Generated python 2019-05-31 for mse.

2023-09-13 Version: 5.1.0
- Generated python 2019-05-31 for mse.

2023-09-07 Version: 5.0.1
- Generated python 2019-05-31 for mse.

2023-09-07 Version: 5.0.0
- Generated python 2019-05-31 for mse.

2023-08-30 Version: 4.0.0
- Generated python 2019-05-31 for mse.

2023-04-17 Version: 3.0.67
- Support RAM.
- Update API CreateOrUpdateSwimmingLaneGroup.
- Update API GetApplicationInstanceList.
- Update error code for QueryAppSystemMetricsOfGroup, QueryAppSummaryMetricsOverview, ListEventsPage, GetServiceListPage.
- Update APIs.
- Supported for creating gateway of exact version.

2023-04-11 Version: 3.0.66
- Optimize lossless offline and online.

2023-04-10 Version: 3.0.65
- Fixed some desc.
- Fixed public param.

2023-03-30 Version: 3.0.64
- Improve SwimmingLane API.
- Improve error code.
- Change action segment.
- Improve QueryAllSwimmingLaneGroup API.
- Supported for jwt.
- Publish API QueryNamespace.
- Update QueryNamespace.
- Update API QueryNamespace.
- Update API DeleteNamespace.
- Fixed ErrorCode for UpdateAcl.
- Update Tag Policy API.
- Fixed bid for CreateCluster.
- Support ram check in different namespace.
- Support ram check in different namespaces.

2023-03-07 Version: 3.0.63
- Fixed ErrorCode for UpgradeCluster.
- Update FC for ImportServices.

2023-03-07 Version: 3.0.62
- Supported for route debug.
- API optimization for SwimmingLane.
- Support circuit breaker rule.
- Improve swimming lane.
- Change GetServiceMethodPageWithMetrics and GetDubboServicePageWithMetrics parameters.
- Change parameters of GetServiceMethodPageWithMetrics and GetDubboServicePageWithMetrics.

2023-03-02 Version: 3.0.61
- Update QueryConfig.
- Supporte for Edas gray.

2023-03-02 Version: 3.0.60
- Fixed errorCode for Gateway API.
- Fixed errorCode for Gateway apis.
- Support no login.
- Fix bug for action segment.
- Supported for route type.
- Supported for gateway config version controller.
- Fixed configLevel.
- Delete isdelete segment.
- Fixed UpgradeGateway resource group.
- Support Eureka item on-off buttom.

2023-02-15 Version: 3.0.59
- Fixed ErrorCode for UpdateGatewayRoute.
- Fixed ErrorCode for AddGatewayRoute.

2023-02-02 Version: 3.0.58
- Suport mse nologin.
- Support mse nologin.
- Fixed bugs timeout for ListEngineNamespaces.
- Fixed api description.
- Support change mseVersion.
- Support listNamespace source type.
- Support for checking Lua.

2023-01-12 Version: 3.0.57
- Insert ahas into mse.
- Supported gray.

2023-01-11 Version: 3.0.56
- Fixed bugs for UpdateGatewaySls.
- Traffic gover block.

2023-01-09 Version: 3.0.55
- Supported gateway new parameters.
- Insert AHAS into mse.

2023-01-03 Version: 3.0.54
- Support zookeeper extendedTypesEnabled.

2022-12-30 Version: 3.0.53
- Fix read.
- Fix writeOrRead type.
- Supported for gateway auth with header paramters.

2022-12-23 Version: 3.0.52
- Modify api read type.

2022-12-16 Version: 3.0.51
- Supported active notification and process details for losslessRule.

2022-12-16 Version: 3.0.50
- Supported For Plugin Market v2.
- Support For Plugin Log.
- Suport taishan.
- Support zk export data.
- Support app_ip.
- Support un login.
- Support no login.
- Suport no login.
- Supported For Sls Config.
- Fix CreateNacosInstance userRateLimit.
- Fix Cluster relation.

2022-12-06 Version: 3.0.49
- Adjust timeout.
- Support running env.

2022-11-28 Version: 3.0.48
- Change timeout of GetApplicationList.
- Update timeout for DeleteGateway.
- Update timeout for AddGateway.
- Update GetKubernetesSource.
- Change some segment read only.
- Supported For Zk Track.

2022-11-22 Version: 3.0.47
- Support riskNotice switch.
- Change some segment to read only.
- Supported For Gateway RegExp Test.
- No change.
- Fixed Docs For These API.
- Adjust timeout.
- Change some segment from optional to necessary.

2022-11-15 Version: 3.0.46
- MSE.
- Fixed Describe For These API.

2022-11-15 Version: 3.0.45
- Support MSE and AHAS integrated.

2022-11-07 Version: 3.0.44
- Supported MSE Gateway For ResourceGroup.

2022-11-07 Version: 3.0.43
- Supported MSE Gateway For ResourceGroup.

2022-11-04 Version: 3.0.42
- Change some optional segment to necessary.

2022-10-25 Version: 3.0.41
- Automatically generate sdk tasks.

2022-10-14 Version: 3.0.40
- Automatically generate sdk tasks.

2022-10-13 Version: 3.0.39
- Automatically generate sdk tasks.

2022-10-12 Version: 3.0.38
- Add normandy api.

2022-09-28 Version: 3.9.6
- Automatically generate sdk tasks.

2022-09-27 Version: 3.9.5
- Automatically generate sdk tasks.

2022-09-27 Version: 3.9.4
- Automatically generate sdk tasks.

2022-09-22 Version: 3.9.3
- Automatically generate sdk tasks.

2022-09-21 Version: 3.9.2
- Automatically generate sdk tasks.

2022-09-15 Version: 3.9.1
- Automatically generate sdk tasks.

2022-09-15 Version: 3.9.0
- Automatically generate sdk tasks.

2022-08-25 Version: 3.8.9
- I.

2022-06-21 Version: 3.0.23
- Add Seata List Cluster open.
- Add Seata List Group.

2022-06-20 Version: 3.0.22
- Add UpdateGatewaySpec open.
- Add UpdateClusterSpec open.

2022-05-13 Version: 3.0.19
- Add ListDashboardUrl api.

2022-04-30 Version: 3.0.18
- Add GrtApplicationList.

2022-04-11 Version: 3.0.17
- Fix some bug.

2022-04-07 Version: 3.0.16
- Add Message Queue Route API.

2022-03-23 Version: 3.0.14
- Fix Gateway api.

2022-02-21 Version: 3.0.12
- Bugfix QueryMoniter.

2022-02-21 Version: 3.0.11
- Add DleteNacosInstance.
- Change CreateCluster parameter.
- Change UpdateNacosInstance errorCode.

2022-02-19 Version: 3.0.10
- Add Gateway route api.

2022-02-18 Version: 3.0.9
- Add Gateway route api.

2022-02-16 Version: 3.0.8
- Fix QueryMonitor response data.

2022-02-16 Version: 3.0.7
- Fix normandy query api.

2022-02-10 Version: 3.0.6
- Add deleteNacosInstance.

2022-01-19 Version: 3.0.4
- ReportOneAgentInfo.


2021-12-08 Version: 3.0.2
- HeterogeInterworking.


2021-11-25 Version: 3.0.1
- HeterogeInterworking.


2021-11-24 Version: 3.0.0
- HeterogeInterworking.

2021-10-12 Version: 1.0.1
- Add AddRoutePolicyRequest.

2021-04-15 Version: 1.0.0
- Publish first version.

