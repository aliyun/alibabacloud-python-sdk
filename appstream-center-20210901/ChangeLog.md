2026-12-30 Version: 5.19.3
- Update API ListNodeInstanceType: add response parameters Body.NodeInstanceTypeModels.$.FixedSystemDiskSize.


2026-12-24 Version: 5.19.2
- Update API ListLlmTemplates: add response parameters Body.Data.$.Capabilities.


2026-12-17 Version: 5.19.1
- Update API CreateWuyingServer: add request parameters ModelConfig.ServerRunConfigMap.
- Update API DeleteWuyingServer: add request parameters ProductType.
- Update API DescribeWuyingServer: add response parameters Body.Data.ServerModelInfo.RunConfig.
- Update API ListNodeInstanceType: add response parameters Body.NodeInstanceTypeModels.$.WuyingServerModelMetaInfo.DisplayProperties.
- Update API ListNodeInstanceType: add response parameters Body.NodeInstanceTypeModels.$.WuyingServerModelMetaInfo.RunConfigDefaults.
- Update API ListNodeInstanceType: add response parameters Body.NodeInstanceTypeModels.$.WuyingServerModelMetaInfo.RunConfigOptions.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.ServerModelInfo.RunConfig.


2026-12-10 Version: 5.19.0
- Support API AddProviderTemplateToModelTemplate.
- Support API ListModelProvidersForRouting.
- Support API RemoveProviderTemplateFromModelTemplate.
- Support API TestModelProviderConnection.
- Update API BatchCreateLlmTemplates: add request parameters ProviderName.
- Update API DeleteLlmTemplate: add request parameters ModelTemplateId.
- Update API ListLlmTemplates: add response parameters Body.Data.$.Status.
- Update API ListModelProviderEndpoints: add request parameters Language.
- Update API ListModelProviderLlmCodes: add request parameters Capabilities.
- Update API ListModelProviderLlmCodes: add response parameters Body.Data.LlmInfoList.$.Capabilities.
- Update API ListModelProviderTemplates: add request parameters ProviderTypes.
- Update API ListModelProviderTemplates: add response parameters Body.Data.$.ModelCount.
- Update API ListModelProviderTemplates: add response parameters Body.Data.$.ModelTemplates.
- Update API ListModelProviderTemplates: add response parameters Body.Data.$.SupportConnectionTest.
- Update API ListModelTemplates: add request parameters IncludeSystemDefaultGroup.
- Update API ListModelTemplates: add request parameters Language.
- Update API ListModelTemplates: add response parameters Body.Data.$.Source.


2026-11-18 Version: 5.17.2
- Generated python 2021-09-01 for appstream-center.

2026-11-14 Version: 5.17.0
- Support API ClearAgentInstanceMemory.
- Support API DescribeUserProfilePathRules.
- Support API GetTenantMemoryConfig.
- Support API ListAgentInstanceMemory.
- Support API ModifyAgentInstanceMemoryConfig.
- Support API ModifyTenantMemoryConfig.
- Support API SetUserProfilePathRules.
- Update API GetRuntimeModelConfig: add request parameters Language.


2026-11-12 Version: 5.16.0
- Generated python 2021-09-01 for appstream-center.

2026-11-09 Version: 5.15.0
- Support API GetMqttTicket.


2026-11-07 Version: 5.14.0
- Support API ListAgentInstanceVersions.
- Support API ListBrowserBookmarks.
- Support API ListBrowserRestrictedURLs.
- Support API QuerySessionData.
- Support API ValidateLlmTemplateConfig.


2026-11-06 Version: 5.13.0
- Support API CreateExportTask.
- Support API DescribeExportTasks.
- Support API GetAgentRuntimeStatistic.
- Support API GetResourceGroupAgentModelSettings.
- Support API ListModelProviderLlmCodes.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.AgentInstanceInfoList.$.MindCenterVersion.


2026-11-06 Version: 5.12.0
- Generated python 2021-09-01 for appstream-center.

2026-10-30 Version: 5.10.1
- Generated python 2021-09-01 for appstream-center.

2026-10-28 Version: 5.10.0
- Support API ModifyShareImage.
- Update API CreateBrowserInstanceGroup: add request parameters Policy.MultiScreen.
- Update API GetBrowserInstanceGroup: add response parameters Body.BrowserInstanceGroupModel.Policy.MultiScreen.
- Update API GetRuntimeModelConfig: add request parameters SmartModel.
- Update API ListBrowserInstanceGroup: add response parameters Body.BrowserInstanceGroupModels.$.Policy.MultiScreen.
- Update API ListLlmTemplates: add request parameters Language.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.MultiScreen.


2026-09-22 Version: 5.9.0
- Support API ListAppsByAppInstanceGroupId.
- Support API ListAuthorizedAppsByUser.
- Support API ListPublishedAppInstanceGroup.
- Support API ListPublishedApps.
- Support API ListTagResources.
- Support API ListZones.
- Support API TagResources.
- Support API UntagResources.


2026-09-21 Version: 5.8.0
- Support API AuthorizeUsersForApp.
- Support API CreateBrowserInstanceGroup.
- Support API GetBrowserInstanceGroup.
- Support API ListAuthorizedAppInstanceGroupByUser.
- Support API ListAuthorizedUsers.
- Support API ListBrowserInstanceGroup.
- Update API AuthorizeInstanceGroup: add request parameters AppInstanceGroupSetId.
- Update API CreateWuyingServer: add request parameters ErdmaEnabled.
- Update API CreateWuyingServer: add request parameters GpuDriverVersion.
- Update API DescribeWuyingServer: add response parameters Body.Data.SupportASP.
- Update API GetConnectionTicket: add request parameters AppInstanceGroupSetId.
- Update API ListAuthorizedUserGroups: add request parameters AppInstanceGroupSetId.
- Update API ListAuthorizedUserGroups: add response parameters Body.UserGroups.$.AppInstanceGroupSetId.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.ErdmaStatus.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.SupportASP.
- Update API ModifyBrowserInstanceGroup: add request parameters AuthNotificationEnabled.
- Update API ModifyWuyingServerAttribute: add request parameters ErdmaEnabled.


2026-08-25 Version: 5.7.0
- Support API GetFileUploadInfo.


2026-08-16 Version: 5.6.4
- Update API CreateModelTemplate: add request parameters RefScope.
- Update API GetRuntimeModelConfig: add response parameters Body.Data.ModelProviderList.$.LlmInfoList.$.CreditMultiplier.
- Update API ListLlmTemplates: add request parameters BizType.
- Update API ListLlmTemplates: add request parameters SmartModel.
- Update API ListLlmTemplates: add response parameters Body.Data.$.CreditMultiplier.
- Update API ListLlmTemplates: add response parameters Body.Data.$.Features.
- Update API ListLlmTemplates: add response parameters Body.Data.$.InferenceMetadata.
- Update API ListLlmTemplates: add response parameters Body.Data.$.ModelInfo.
- Update API ListLlmTemplates: add response parameters Body.Data.$.Prices.
- Update API ListLlmTemplates: add response parameters Body.Data.$.PublishedTime.
- Update API ListLlmTemplates: add response parameters Body.Data.$.RefScope.
- Update API ListLlmTemplates: add response parameters Body.Data.$.RoutePolicyCount.
- Update API ListModelTemplates: add request parameters Name.
- Update API ListModelTemplates: add request parameters RefScope.
- Update API ListModelTemplates: add request parameters Source.
- Update API ListModelTemplates: add response parameters Body.Data.$.ModelCount.
- Update API ListModelTemplates: add response parameters Body.Data.$.RefScope.
- Update API ListModelTemplates: add response parameters Body.Data.$.UserCount.
- Update API ListModelTemplates: add response parameters Body.Data.$.UserGroupCount.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.AppContentProtection.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.AuthorizeAccessPolicyRules.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClientTypes.
- Update API UpdateModelTemplate: add request parameters RefScope.


2026-07-02 Version: 5.6.2
- Update API ListTenantConfig: add response parameters Body.TenantConfigModel.MultiSessionSupportType.
- Update API ListTenantConfig: add response parameters Body.TenantConfigModel.MultiSessionSupportedRegions.


2026-07-02 Version: 5.6.2
- Update API ListTenantConfig: add response parameters Body.TenantConfigModel.MultiSessionSupportType.
- Update API ListTenantConfig: add response parameters Body.TenantConfigModel.MultiSessionSupportedRegions.


2026-06-24 Version: 5.6.1
- Update API ListDesktopAgentRuntime: add request parameters ManagementStatus.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.ManagementStatuses.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.AgentInstanceInfoList.$.AgentPlatform.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.AgentInstanceInfoList.$.AgentProvider.


2026-05-29 Version: 5.6.0
- Support API ListModelProviderEndpoints.
- Update API GetRuntimeChannel: add response parameters Body.Data.$.ChannelType.
- Update API GetRuntimeModelConfig: add response parameters Body.Data.ModelTemplateRefType.
- Update API GetRuntimeModelConfig: add response parameters Body.Data.ResourceGroupId.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.ModelTemplateId.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.ModelTemplateName.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.RegionLocation.


2026-05-28 Version: 5.5.1
- Update API ListImage: add request parameters Distro.


2026-05-28 Version: 5.5.1
- Update API ListImage: add request parameters Distro.


2026-05-27 Version: 5.5.0
- Support API DescribeWuyingServer.


2026-05-27 Version: 5.4.0
- Support API AssignWuyingServerPrivateAddresses.
- Support API UnassignWuyingServerPrivateAddresses.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.EniPrivateIpAddressQuantity.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.PrivateIpSets.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.VkUpgradeNeeded.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.VkVersion.


2026-05-12 Version: 5.3.0
- Support API DeliverToUserSls.


2026-05-11 Version: 5.2.1
- Update API ConfigRuntimeChannel: add request parameters ConfigMode.
- Update API GetRuntimeChannel: add response parameters Body.Data.$.AvatarUrl.
- Update API GetRuntimeChannel: add response parameters Body.Data.$.ConfigMode.
- Update API GetRuntimeChannel: add response parameters Body.Data.$.QrCodeNotifyUrl.
- Update API GetRuntimeChannel: add response parameters Body.Data.$.QrCodeStatus.
- Update API ListDesktopAgentRuntime: add request parameters ResourceIds.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.OsType.
- Update API ListDesktopAgentRuntime: add response parameters Body.Data.$.QrCodeConfiguringList.


2026-05-06 Version: 5.2.0
- Support API BatchCreateLlmTemplates.
- Support API CreateModelProviderTemplate.
- Support API DeleteLlmTemplate.
- Support API DeleteModelProviderTemplate.
- Support API DeleteModelTemplate.
- Support API GetModelProviderTemplate.
- Support API ListLlmTemplates.
- Support API ListModelProviderTemplates.
- Support API ListModelTemplates.
- Support API UpdateModelProviderTemplate.
- Support API UpdateModelTemplate.


2026-05-01 Version: 5.1.0
- Support API ConfigResourceGroupModelTemplate.
- Support API ConfigRuntimeChannel.
- Support API ConfigRuntimeModelTemplate.
- Support API CreateModelTemplate.
- Support API GetRuntimeChannel.
- Support API GetRuntimeModelConfig.
- Support API ListDesktopAgentRuntime.
- Support API ListModelTemplateResourceGroup.
- Support API RemoveResourceGroupModelTemplate.
- Support API RemoveRuntimeChannel.
- Support API RemoveRuntimeModelTemplate.


2026-04-30 Version: 5.0.1
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.FileManager.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardReadLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardReadSizeUnit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardWriteLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardWriteSizeUnit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.TextClipboardReadLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.TextClipboardReadSizeUnit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.TextClipboardWriteLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.TextClipboardWriteSizeUnit.


2026-04-25 Version: 5.0.0
- Update API ModifyBrowserInstanceGroup: update request parameters BrowserConfig.CookiesSync' type has changed.


2026-04-16 Version: 4.7.13
- Update API ModifyBrowserInstanceGroup: add request parameters MaxAmount.
- Update API ModifyBrowserInstanceGroup: add request parameters StoragePolicy.
- Update API ModifyBrowserInstanceGroup: add request parameters BrowserConfig.BookmarksFilePath.
- Update API ModifyBrowserInstanceGroup: add request parameters BrowserConfig.CookiesSync.
- Update API ModifyBrowserInstanceGroup: add request parameters Network.RestrictedURLsFilePath.


2026-04-16 Version: 4.7.13
- Update API ModifyBrowserInstanceGroup: add request parameters MaxAmount.
- Update API ModifyBrowserInstanceGroup: add request parameters StoragePolicy.
- Update API ModifyBrowserInstanceGroup: add request parameters BrowserConfig.BookmarksFilePath.
- Update API ModifyBrowserInstanceGroup: add request parameters BrowserConfig.CookiesSync.
- Update API ModifyBrowserInstanceGroup: add request parameters Network.RestrictedURLsFilePath.


2026-03-27 Version: 4.7.12
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardSizeUnit.


2026-03-27 Version: 4.7.12
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardLimit.
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.RichTextClipboardSizeUnit.


2026-03-10 Version: 4.7.11
- Update API ListNodeInstanceType: add request parameters InstanceTypeForModify.
- Update API ListNodeInstanceType: add request parameters OrderType.


2026-02-11 Version: 4.7.10
- Update API ListImage: add response parameters Body.Data.$.SnapshotList.
- Update API ListWuyingServer: add request parameters BizType.
- Update API ListWuyingServer: add request parameters ProductType.
- Update API ListWuyingServer: add request parameters Users.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.AliUid.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.Bandwidth.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.FotaVersion.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.PolicyGroupIdList.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.ResourceSessionStatus.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.Sessions.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.SystemDiskId.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.TimerGroupId.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.Users.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.DataDisk.$.DataDiskId.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.DataDisk.$.DataDiskNo.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.ServerInstanceTypeInfo.GpuSpec.
- Update API ModifyWuyingServerAttribute: add request parameters ProductType.
- Update API RestartWuyingServer: add request parameters ProductType.
- Update API StartWuyingServer: add request parameters ProductType.
- Update API StopWuyingServer: add request parameters ProductType.


2026-02-06 Version: 4.7.9
- Update API CreateImageByInstance: add request parameters TagList.


2026-01-27 Version: 4.7.8
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.VirtualKubeletIp.


2026-01-21 Version: 4.7.7
- Update API ModifyBrowserInstanceGroup: add request parameters Policy.ClipboardPolicy.ClipboardSizeUnit.


2026-01-08 Version: 4.7.6
- Update API ListImage: add response parameters Body.Data.$.EnvironmentId.
- Update API ListImage: add response parameters Body.Data.$.ImageIconUrl.
- Update API ListImage: add response parameters Body.Data.$.Rating.
- Update API ListImage: add response parameters Body.Data.$.TagList.


2025-12-26 Version: 4.7.5
- Update API CreateWuyingServer: add request parameters MaxPrice.
- Update API CreateWuyingServer: add request parameters SubPayType.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.MaxPrice.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.SubPayType.


2025-12-17 Version: 4.7.4
- Generated python 2021-09-01 for appstream-center.

2025-12-17 Version: 4.7.3
- Update API DescribeWuyingServerEipInfo: add response parameters Body.EipInfoModel.EipId.


2025-12-15 Version: 4.7.2
- Update API CreateWuyingServer: add request parameters HostName.


2025-12-08 Version: 4.7.1
- Update API ListImage: add response parameters Body.Data.$.Scene.


2025-12-05 Version: 4.7.0
- Support API UpdateWuyingServerImage.
- Update API ListAppInstances: add response parameters Body.AppInstanceModels.$.NetworkInterfaceId.


2025-11-27 Version: 4.6.0
- Support API ModifyBrowserInstanceGroup.
- Update API CreateAppInstanceGroup: add request parameters UserGroupIds.
- Update API CreateWuyingServer: add request parameters SavingPlanId.
- Update API GetAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.SupportUserGroupMixedAuth.
- Update API GetAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.UserGroupAuthMode.
- Update API GetConnectionTicket: add request parameters EnvironmentConfig.
- Update API ListAppInstanceGroup: add request parameters ExcludedUserGroupIds.
- Update API ListAppInstanceGroup: add request parameters UserGroupIds.
- Update API ListAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.$.SupportUserGroupMixedAuth.
- Update API ListAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.$.UserGroupAuthMode.


2025-10-20 Version: 4.5.0
- Support API DeleteImage.
- Support API StartTaskForDistributeImage.
- Update API CreateWuyingServer: add request parameters ServerPortRange.


2025-10-16 Version: 4.4.0
- Support API CreateImageByInstance.
- Support API ListImage.


2025-10-13 Version: 4.3.0
- Support API DescribeWuyingServerEipInfo.
- Update API CreateWuyingServer: add request parameters Bandwidth.
- Update API CreateWuyingServer: add request parameters NetworkStrategyType.


2025-10-04 Version: 4.2.0
- Support API DeleteWuyingServer.
- Update API CreateWuyingServer: add request parameters IdempotenceToken.


2025-08-29 Version: 4.1.1
- Update API CreateWuyingServer: add request parameters VirtualNodePoolId.
- Update API ListWuyingServer: add request parameters AddVirtualNodePoolStatusList.
- Update API ListWuyingServer: add request parameters VirtualNodePoolId.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.AddVirtualNodePoolStatus.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.SecurityGroupIds.
- Update API ListWuyingServer: add response parameters Body.WuyingServerList.$.VirtualNodePoolId.


2025-08-18 Version: 4.1.0
- Support API CreateWuyingServer.
- Support API ListWuyingServer.
- Support API ModifyWuyingServerAttribute.
- Support API RenewWuyingServer.
- Support API RestartWuyingServer.
- Support API StartWuyingServer.
- Support API StopWuyingServer.


2025-07-10 Version: 4.0.1
- Update API RenewAppInstanceGroup: add request parameters RenewAmount.
- Update API RenewAppInstanceGroup: add request parameters RenewMode.
- Update API RenewAppInstanceGroup: add request parameters RenewNodes.


2025-06-25 Version: 4.0.0
- Support API ListAuthorizedUserGroups.
- Delete API AccessPageSetAcl.
- Delete API AskSessionPackagePrice.
- Delete API BuySessionPackage.
- Delete API CreateAccessPage.
- Delete API DeleteAccessPage.
- Delete API GetAccessPageSession.
- Delete API ListAccessPages.
- Delete API ListSessionPackages.
- Update API AuthorizeInstanceGroup: add request parameters AuthorizeUserGroupIds.
- Update API AuthorizeInstanceGroup: add request parameters AvatarId.
- Update API AuthorizeInstanceGroup: add request parameters UnAuthorizeUserGroupIds.
- Update API GetAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.AccessType.
- Update API GetAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.AuthMode.
- Update API GetConnectionTicket: add request parameters AppPolicyId.
- Update API GetConnectionTicket: add response parameters Body.AvatarId.
- Update API ListAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.$.AccessType.
- Update API ListAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.$.AuthMode.


2025-04-27 Version: 3.2.4
- Update API GetAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.Tags.


2025-04-25 Version: 3.2.3
- Update API ListAppInstanceGroup: add request parameters Tag.
- Update API ListAppInstanceGroup: add response parameters Body.AppInstanceGroupModels.$.Tags.


2025-04-11 Version: 3.2.2
- Generated python 2021-09-01 for appstream-center.

2025-04-07 Version: 3.2.1
- Update API GetConnectionTicket: add request parameters AccessType.


2025-03-28 Version: 3.2.0
- Support API ListPersistentAppInstances.


2025-03-27 Version: 3.1.1
- Update API AuthorizeInstanceGroup: add request parameters AppInstancePersistentId.
- Update API CreateAppInstanceGroup: add request parameters AuthMode.
- Update API CreateAppInstanceGroup: add request parameters RuntimePolicy.PersistentAppInstanceScheduleMode.


2025-03-13 Version: 3.1.0
- Support API ListNodes.
- Support API ListTagCloudResources.
- Support API ModifyNodePoolAmount.
- Support API TagCloudResources.
- Support API UntagCloudResources.


2025-03-12 Version: 3.0.3
- Update API ListAppInstanceGroup: update response param.
- Update API ListAppInstances: update response param.


2024-10-22 Version: 2.0.4
- Update API AuthorizeInstanceGroup: add param UserMeta.
- Update API CreateAppInstanceGroup: update param AppInstanceGroupName.
- Update API CreateAppInstanceGroup: update param Network.
- Update API GetAppInstanceGroup: update response param.
- Update API ListAppInstanceGroup: add param OfficeSiteId.
- Update API ListAppInstanceGroup: update response param.
- Update API ListNodeInstanceType: add param Cpu.
- Update API ListNodeInstanceType: add param Gpu.
- Update API ListNodeInstanceType: add param GpuMemory.
- Update API ListNodeInstanceType: add param Memory.
- Update API ListNodeInstanceType: add param NodeInstanceTypeFamily.
- Update API ListNodeInstanceType: add param OrderBy.
- Update API ListNodeInstanceType: add param SortType.
- Update API ListNodeInstanceType: update response param.


2024-09-12 Version: 2.0.3
- Update API CreateAppInstanceGroup: update param NodePool.
- Update API GetAppInstanceGroup: update response param.
- Update API ListAppInstanceGroup: update response param.
- Update API ModifyNodePoolAttribute: update param NodePoolStrategy.


2024-08-02 Version: 2.0.2
- Update API AuthorizeInstanceGroup: update param AuthorizeUserIds.
- Update API AuthorizeInstanceGroup: update param UnAuthorizeUserIds.
- Update API ListRegions: add param BizSource.


2024-07-23 Version: 2.0.1
- Generated python 2021-09-01 for appstream-center.

2024-07-22 Version: 2.0.0
- Support API ModifyAppPolicy.
- Update API BuySessionPackage: add param AutoPay.
- Update API CreateAppInstanceGroup: add param UserDefinePolicy.
- Update API CreateAppInstanceGroup: add param VideoPolicy.
- Update API ListAppInstanceGroup: add param RegionId.
- Update API ListRegions: add param ProductType.


2024-01-15 Version: 1.1.0
- Generated python 2021-09-01 for appstream-center.

2023-08-22 Version: 1.0.8
- Generated python 2021-09-01 for appstream-center.

2023-05-09 Version: 1.0.7
- Modify ListAppInstance.

2023-04-03 Version: 1.0.6
- Add ListAppInstances Open API.

2023-03-22 Version: 1.0.5
- Add ListAppInstances Open API.

2023-03-21 Version: 1.0.4
- Add Unbind Open API.

2023-03-10 Version: 1.0.3
- Add Unbind Open API.

2023-03-09 Version: 1.0.2
- Add GetConnectionTicket Open API.

2023-01-30 Version: 1.0.1
- For new api version.

2022-11-01 Version: 1.0.0
- For new api version.

