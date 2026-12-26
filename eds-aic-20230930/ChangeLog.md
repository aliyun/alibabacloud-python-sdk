2026-12-26 Version: 4.38.8
- Update API DescribeImageList: add response parameters Body.Data.$.ImageSource.
- Update API DescribeImageList: add response parameters Body.Data.$.SnapshotAssociated.
- Update API DescribeImageList: add response parameters Body.Data.$.SnapshotId.
- Update API DescribeImageList: add response parameters Body.Data.$.SnapshotSizeGb.


2026-12-22 Version: 4.38.7
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.FailedReason.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.InputFiles.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.Artifacts.$.StorageType.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.Artifacts.$.Uri.
- Update API RunAgentTask: add request parameters RunConfig.Artifact.
- Update API RunAgentTask: add request parameters RunConfig.InputFiles.


2026-12-10 Version: 4.38.6
- Update API BackupAndroidInstance: add request parameters BackupType.
- Update API BackupFile: add request parameters BackupType.


2026-12-04 Version: 4.38.5
- Update API CreateScheduledTask: add request parameters RunConfig.AgentId.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.AgentId.
- Update API DescribeScheduledTaskExecutions: add response parameters Body.Executions.$.AgentId.
- Update API DescribeScheduledTaskExecutions: add response parameters Body.Executions.$.SessionId.
- Update API DescribeScheduledTaskExecutions: add response parameters Body.Executions.$.TaskDigest.
- Update API DescribeScheduledTasks: add response parameters Body.Tasks.$.AgentId.
- Update API ModifyScheduledTask: add request parameters RunConfig.AgentId.
- Update API RunAgentTask: add request parameters RunConfig.AgentId.
- Update API RunAgentTask: add request parameters RunConfig.ModelId.


2026-12-04 Version: 4.38.4
- Update API CreateMobileAgentPackage: add request parameters CloudPhoneType.


2026-11-06 Version: 4.38.2
- Update API BackupFile: add request parameters CustomScripts.
- Update API DescribeJVSInstance: add response parameters Body.Data.$.InstanceName.
- Update API RecoveryFile: add request parameters CustomScripts.


2026-10-30 Version: 4.38.1
- Generated python 2023-09-30 for eds-aic.

2026-10-23 Version: 4.38.0
- Support API DescribeBandwidthPackagePrice.
- Support API DescribeCloudPhoneNodePrice.
- Support API DescribeCloudPhoneNodeRenewPrice.
- Support API DescribeCreditPackagePrice.
- Support API DescribeInstanceGroupPrice.
- Support API DescribeInstanceGroupPriceForRenew.
- Support API DescribeMobileAgentPackagePrice.
- Support API DescribeMobileAgentPackagePriceForRenew.
- Support API RebootCloudPhoneNodes.
- Update API CreateMobileAgentPackage: add request parameters BandwidthPackageId.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.SingleInstanceMode.
- Update API DescribeCreditDetail: add request parameters TaskIds.


2026-10-12 Version: 4.37.0
- Support API CreateMobileAgentTask.
- Support API ModifyMobileAgentPackage.


2026-09-21 Version: 4.36.0
- Support API UpdateCloudPhoneNodeSystemImage.
- Update API CreateMobileAgentPackage: add request parameters Tag.
- Update API DescribeMobileAgentPackage: add response parameters Body.PackageList.$.Tags.
- Update API ImportImage: add request parameters BaseImageId.


2026-08-21 Version: 4.34.2
- Generated python 2023-09-30 for eds-aic.

2026-08-15 Version: 4.34.1
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.Channel.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.PackageId.
- Update API RenewMobileAgentPackage: add request parameters ClientToken.


2026-07-24 Version: 4.33.0
- Support API CreateAICloudPhone.
- Update API DescribeCreditDetail: add request parameters MaxResults.
- Update API DescribeCreditDetail: add request parameters NextToken.
- Update API DescribeCreditDetail: add response parameters Body.Data.NextToken.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.ApiKeyName.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.CachedTokens.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.InputTokens.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.InstanceName.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.ModelId.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.OutputTokens.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.RequestId.
- Update API DescribeCreditDetail: add response parameters Body.Data.Details.$.TotalTokens.
- Update API DescribeMobileAgentPackage: add response parameters Body.PackageList.$.PeriodEndTime.
- Update API DescribeMobileAgentPackage: add response parameters Body.PackageList.$.PeriodStartTime.
- Update API ModifyJVSInstance: add request parameters ImageId.


2026-07-22 Version: 4.32.0
- Support API CreateScheduledTask.
- Support API DeleteScheduledTask.
- Support API DescribeScheduledTaskExecutions.
- Support API DescribeScheduledTasks.
- Support API ModifyScheduledTask.
- Update API DescribeAndroidInstanceGroups: add request parameters SortKey.
- Update API DescribeAndroidInstanceGroups: add request parameters SortType.
- Update API DescribeCloudPhoneNodes: add request parameters SortKey.
- Update API DescribeCloudPhoneNodes: add request parameters SortType.


2026-07-13 Version: 4.31.2
- Update API CreateAndroidInstanceGroup: add request parameters ChannelCookie.
- Update API CreateCloudPhoneNode: add request parameters ChannelCookie.
- Update API CreateCreditPackage: add request parameters ChannelCookie.
- Update API CreateCreditPackage: add request parameters PackageAmount.
- Update API CreateCreditPackage: add response parameters Body.CreditPackageIds.
- Update API CreateMobileAgentPackage: add request parameters ChannelCookie.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.DigestSource.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.Reason.
- Update API DescribeAgentTask: add response parameters Body.Tasks.$.TaskDigest.
- Update API DescribeCreditPackage: add response parameters Body.CreditsPackageInfos.$.CreateTime.
- Update API ResumeAgentTask: add request parameters ClarificationAnswers.
- Update API ResumeAgentTask: add request parameters ToolCallId.


2026-07-09 Version: 4.31.1
- Update API ListPolicyGroups: add response parameters Body.PolicyGroupModel.$.AccessPolicies.


2026-07-07 Version: 4.31.0
- Support API ActivateEdgeMobileAgent.
- Support API CreateEdgeMobileAgentPackage.
- Support API DescribeEdgeMobileAgentPackages.
- Support API RefreshAuthTokens.


2026-07-02 Version: 4.30.1
- Update API RunAgentTask: add request parameters Targets.
- Update API RunAgentTask: add response parameters Body.Tasks.$.SessionId.


2026-07-01 Version: 4.30.0
- Support API DescribeCreditDetail.


2026-06-26 Version: 4.29.1
- Update API RunAgentTask: add request parameters ScheduleId.
- Update API RunAgentTask: add request parameters TaskConfigId.


2026-06-25 Version: 4.29.0
- Support API DeleteMobileAgentPackage.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.Channel.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.PackageId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.Channel.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.PackageId.
- Update API DescribeBackupFiles: add response parameters Body.Data.$.Channel.


2026-06-25 Version: 4.29.0
- Support API DeleteMobileAgentPackage.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.Channel.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.PackageId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.Channel.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.PackageId.
- Update API DescribeBackupFiles: add response parameters Body.Data.$.Channel.


2026-06-04 Version: 4.28.1
- Update API CreateMobileAgentPackage: add request parameters ImageId.
- Update API CreateMobileAgentPackage: add request parameters PackageSpecId.
- Update API DescribeMobileAgentPackage: add response parameters Body.PackageList.$.PackageSpecName.
- Update API SendFile: add request parameters FileMd5.


2026-06-02 Version: 4.28.0
- Support API CreateCreditPackage.
- Support API DescribeCreditPackage.


2026-06-01 Version: 4.27.0
- Support API CreateMobileAgentPackage.
- Support API DescribeMobileAgentPackage.
- Support API RenewMobileAgentPackage.


2026-05-19 Version: 4.26.0
- Support API PauseAgentTask.
- Support API ResumeAgentTask.


2026-05-09 Version: 4.25.1
- Update API DescribeSpec: add request parameters ChargeType.


2026-04-30 Version: 4.25.0
- Support API DescribeJVSInstance.
- Support API ModifyJVSInstance.


2026-04-30 Version: 4.25.0
- Support API DescribeJVSInstance.
- Support API ModifyJVSInstance.


2026-04-17 Version: 4.24.0
- Support API CancelAgentTask.
- Update API CreateCloudPhoneNode: add request parameters PaidCallBackUrl.
- Update API ExpandDataVolume: add request parameters PaidCallBackUrl.
- Update API ExpandPhoneDataVolume: add request parameters PaidCallBackUrl.
- Update API InstallApp: add response parameters Body.ChildTaskInfo.$.AppId.
- Update API RenewAndroidInstanceGroups: add request parameters PaidCallBackUrl.
- Update API RenewCloudPhoneNodes: add request parameters PaidCallBackUrl.
- Update API RunCommand: add response parameters Body.TaskId.
- Update API RunCommand: add response parameters Body.RunCommandInfos.$.ChildTaskId.
- Update API UninstallApp: add response parameters Body.ChildTaskInfo.$.AppId.
- Update API UpgradeAndroidInstanceGroup: add request parameters PaidCallBackUrl.


2026-04-13 Version: 4.23.0
- Support API DescribeAgentTask.
- Support API RunAgentTask.


2026-04-11 Version: 4.22.2
- Update API CreateAndroidInstanceGroup: add request parameters InstanceVersion.
- Update API DescribeAndroidInstanceGroups: add request parameters InstanceVersion.
- Update API DescribeAndroidInstances: add request parameters InstanceVersion.
- Update API DescribeAndroidInstances: add request parameters SortKey.
- Update API DescribeAndroidInstances: add request parameters SortType.
- Update API FetchFile: add request parameters ClientToken.
- Update API InstallApp: add response parameters Body.ChildTaskInfo.
- Update API SendFile: add request parameters ClientToken.
- Update API UninstallApp: add response parameters Body.ChildTaskInfo.


2026-03-31 Version: 4.22.1
- Update API CreateAndroidInstanceGroup: add request parameters SaleMode.


2026-03-23 Version: 4.22.0
- Support API RunSyncCommand.


2026-03-21 Version: 4.21.4
- Update API RebootAndroidInstancesInGroup: add response parameters Body.Tasks.
- Update API ResetAndroidInstancesInGroup: add response parameters Body.Tasks.
- Update API UpdateInstanceImage: add response parameters Body.Tasks.


2026-03-21 Version: 4.21.4
- Update API RebootAndroidInstancesInGroup: add response parameters Body.Tasks.
- Update API ResetAndroidInstancesInGroup: add response parameters Body.Tasks.
- Update API UpdateInstanceImage: add response parameters Body.Tasks.


2026-03-15 Version: 4.21.3
- Update API BatchGetAcpConnectionTicket: add request parameters Ports.
- Update API CreateAndroidInstanceGroup: add request parameters PaidCallBackUrl.
- Update API DescribeCloudPhoneNodes: add request parameters Tags.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.Tags.


2026-03-11 Version: 4.21.2
- Update API CreateAndroidInstanceGroup: add request parameters NetworkInfo.PaidCallbackUrl.
- Update API CreateCloudPhoneNode: add request parameters NetworkInfo.PaidCallbackUrl.


2026-03-05 Version: 4.21.1
- Update API CreateAndroidInstanceGroup: add request parameters NetworkInfo.PromotionId.


2026-01-23 Version: 4.21.0
- Support API GetNetworkBlacklist.
- Support API SetNetworkBlacklist.
- Update API DescribeCloudPhoneNodes: add request parameters NodeNameList.


2026-01-15 Version: 4.20.1
- Update API BatchGetAcpConnectionTicket: add request parameters ConnectionMode.
- Update API BatchGetAcpConnectionTicket: add response parameters Body.InstanceConnectionModels.$.Port.
- Update API RebootAndroidInstancesInGroup: add request parameters IgnoreParamValidation.
- Update API ResetAndroidInstancesInGroup: add request parameters IgnoreParamValidation.
- Update API UpdateInstanceImage: add request parameters IgnoreParamValidation.


2026-01-12 Version: 4.20.0
- Support API BackupAndroidInstance.
- Support API BackupApp.
- Support API RecoverAndroidInstance.
- Support API RecoverApp.


2026-01-05 Version: 4.19.2
- Generated python 2023-09-30 for eds-aic.

2025-12-11 Version: 4.19.1
- Update API CreateCloudPhoneNode: add request parameters IsSingleImgDisk.


2025-12-05 Version: 4.19.0
- Support API ImportImage.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.BizImageType.


2025-11-28 Version: 4.18.1
- Update API CreateAndroidInstanceGroup: add request parameters StreamMode.
- Update API ModifyAndroidInstanceGroup: add request parameters StreamMode.


2025-11-17 Version: 4.18.0
- Support API DescribeMetricList.
- Support API DescribeMetricTop.
- Support API ListInstanceAdbAttributes.
- Support API StartInstanceAdb.
- Support API StopInstanceAdb.


2025-11-14 Version: 4.17.3
- Update API DescribeBackupFiles: add request parameters SaleMode.


2025-11-07 Version: 4.17.2
- Update API DescribeMetricLast: add response parameters Body.MetricTotalModel.$.MetricModelList.$.DataPoints.$.GpuId.


2025-11-06 Version: 4.17.1
- Generated python 2023-09-30 for eds-aic.

2025-11-04 Version: 4.14.0
- Support API DescribeBuckets.
- Support API InstanceHealer.
- Update API ChangeCloudPhoneNode: add request parameters ShareDataVolume.
- Update API ChangeCloudPhoneNode: add request parameters SwapSize.
- Update API CreateCloudPhoneNode: add request parameters SwapSize.
- Update API CreateScreenshot: add request parameters ScreenshotId.
- Update API CreateScreenshot: add response parameters Body.Tasks.$.ScreenshotId.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.BindQosRules.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.ZoneId.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.SwapSize.
- Update API DescribeImageList: add request parameters SystemType.
- Update API DescribeMetricLast: add request parameters InstanceIds.


2025-09-29 Version: 4.13.1
- Update API BackupFile: add request parameters ExcludeSourceFilePathList.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.ImageVersion.


2025-09-22 Version: 4.13.0
- Support API ExpandPhoneDataVolume.
- Update API RunCommand: add response parameters Body.RunCommandInfos.


2025-09-12 Version: 4.12.6
- Update API ChangeCloudPhoneNode: add request parameters DisplayConfig.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.InternetStatus.
- Update API DescribeBackupFiles: add response parameters Body.Data.$.SystemVersion.


2025-09-05 Version: 4.12.5
- Update API ChangeCloudPhoneNode: add request parameters PromotionId.
- Update API CreateAndroidInstanceGroup: add request parameters PromotionId.
- Update API CreateCloudPhoneNode: add request parameters PromotionId.
- Update API ExpandDataVolume: add request parameters PromotionId.
- Update API ModifyInstanceChargeType: add request parameters PromotionId.
- Update API RenewAndroidInstanceGroups: add request parameters PromotionId.
- Update API RenewCloudPhoneNodes: add request parameters PromotionId.
- Update API UpgradeAndroidInstanceGroup: add request parameters PromotionId.


2025-08-27 Version: 4.12.4
- Update API RunCommand: add request parameters AgentType.


2025-08-22 Version: 4.12.3
- Update API CreateAndroidInstanceGroup: add request parameters BandwidthPackageId.
- Update API CreateAndroidInstanceGroup: add request parameters BandwidthPackageType.
- Update API CreateAndroidInstanceGroup: add request parameters NetworkInfo.
- Update API CreateAndroidInstanceGroup: add request parameters NetworkType.
- Update API CreateAndroidInstanceGroup: add response parameters Body.NetworkPackageOrderModel.
- Update API CreateCloudPhoneNode: add request parameters NetworkInfo.VisibleType.
- Update API DescribeAndroidInstanceGroups: add request parameters Tags.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.BandwidthPackageId.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.BandwidthPackageStatus.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.BandwidthPackageType.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.NetworkType.
- Update API DescribeAndroidInstanceGroups: add response parameters Body.InstanceGroupModel.$.Tags.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.SystemVersion.
- Update API UpdateInstanceImage: add request parameters Reset.


2025-08-15 Version: 4.12.2
- Update API CreateCloudPhoneNode: add request parameters NetworkInfo.PayType.


2025-08-15 Version: 4.12.1
- Generated python 2023-09-30 for eds-aic.

2025-08-08 Version: 4.12.0
- Support API ListTagResources.
- Support API TagResources.
- Support API UntagResources.
- Update API ChangeCloudPhoneNode: add request parameters AutoPay.
- Update API ChangeCloudPhoneNode: add request parameters DownBandwidthLimit.
- Update API ChangeCloudPhoneNode: add request parameters PhoneDataVolume.
- Update API ChangeCloudPhoneNode: add request parameters UpBandwidthLimit.
- Update API ChangeCloudPhoneNode: add response parameters Body.OrderId.
- Update API ChangeCloudPhoneNode: add response parameters Body.NodeInfos.$.ShareDataVolume.
- Update API ChangeCloudPhoneNode: add response parameters Body.NodeInfos.$.InstanceInfos.$.PhoneDataVolume.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.BandwidthPackageStatus.
- Update API ExpandDataVolume: add request parameters PhoneDataVolume.


2025-08-06 Version: 4.11.5
- Generated python 2023-09-30 for eds-aic.

2025-08-06 Version: 4.11.4
- Generated python 2023-09-30 for eds-aic.

2025-08-06 Version: 4.11.4
- Generated python 2023-09-30 for eds-aic.

2025-08-01 Version: 4.11.3
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.ServerStatus.


2025-08-01 Version: 4.11.3
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.ServerStatus.


2025-08-01 Version: 4.11.2
- Generated python 2023-09-30 for eds-aic.

2025-08-01 Version: 4.11.1
- Generated python 2023-09-30 for eds-aic.

2025-08-01 Version: 4.11.0
- Support API InstallMonitorAgent.
- Support API UninstallMonitorAgent.
- Update API SendFile: add request parameters AutoInstall.


2025-07-28 Version: 4.10.0
- Support API CreateSystemPropertyTemplate.
- Support API DeleteSystemPropertyTemplates.
- Support API DescribeSystemPropertyTemplates.
- Support API GetInstanceProperties.
- Support API ModifySystemPropertyTemplate.
- Support API SendSystemPropertyTemplate.
- Update API CreateCloudPhoneNode: add request parameters UseTemplate.


2025-07-28 Version: 4.10.0
- Support API CreateSystemPropertyTemplate.
- Support API DeleteSystemPropertyTemplates.
- Support API DescribeSystemPropertyTemplates.
- Support API GetInstanceProperties.
- Support API ModifySystemPropertyTemplate.
- Support API SendSystemPropertyTemplate.
- Update API CreateCloudPhoneNode: add request parameters UseTemplate.


2025-07-25 Version: 4.9.2
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.BizTags.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.ServerType.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.BizTags.
- Update API DescribeImageList: add request parameters ImageBizTags.
- Update API DescribeImageList: add request parameters InstanceType.
- Update API DescribeImageList: add response parameters Body.Data.$.ImageBizTags.


2025-07-15 Version: 4.9.1
- Update API CreateCloudPhoneNode: add request parameters BandwidthPackageId.
- Update API CreateCloudPhoneNode: add request parameters BandwidthPackageType.
- Update API CreateCloudPhoneNode: add request parameters DownBandwidthLimit.
- Update API CreateCloudPhoneNode: add request parameters NetworkInfo.
- Update API CreateCloudPhoneNode: add request parameters NetworkType.
- Update API CreateCloudPhoneNode: add request parameters UpBandwidthLimit.
- Update API CreateCloudPhoneNode: add response parameters Body.NetworkPackageOrderModel.
- Update API DescribeAndroidInstances: add request parameters PrivateIpAddress.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.BandwidthPackageId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.BandwidthPackageType.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.DownBandwidthLimit.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.NetworkType.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.UpBandwidthLimit.
- Update API DescribeCloudPhoneNodes: add request parameters BandwidthPackageId.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.BandwidthPackageId.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.BandwidthPackageType.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.NetworkType.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.NetworkInfos.$.BandwidthPackageId.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.NetworkInfos.$.BandwidthPackageType.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.NetworkInfos.$.NetworkType.
- Update API ModifyAndroidInstance: add request parameters DownBandwidthLimit.
- Update API ModifyAndroidInstance: add request parameters InstanceIds.
- Update API ModifyAndroidInstance: add request parameters UpBandwidthLimit.


2025-07-08 Version: 4.9.0
- Support API DescribeMetricLast.


2025-07-07 Version: 4.8.2
- Update API CreateCloudPhoneNode: add request parameters PhoneDataVolume.


2025-06-28 Version: 4.8.1
- Update API CreateCloudPhoneNode: add request parameters StreamMode.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.StreamMode.
- Update API DisconnectAndroidInstance: add request parameters EndUserId.
- Update API ModifyCloudPhoneNode: add request parameters StreamMode.


2025-06-27 Version: 4.8.0
- Support API DeleteBackupFile.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.PhoneDataInfo.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.PhoneDataInfo.


2025-05-31 Version: 4.7.2
- Update API BatchGetAcpConnectionTicket: add response parameters Body.InstanceConnectionModels.$.AppInstanceId.
- Update API BatchGetAcpConnectionTicket: add response parameters Body.InstanceConnectionModels.$.ErrorCode.
- Update API BatchGetAcpConnectionTicket: add response parameters Body.InstanceConnectionModels.$.PersistentAppInstanceId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.VSwitchId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.ZoneId.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.NetworkInfos.
- Update API ResetAndroidInstancesInGroup: add request parameters SettingResetType.


2025-05-23 Version: 4.7.1
- Update API DescribeAndroidInstances: add request parameters AppManagePolicyId.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.AppManagePolicy.


2025-05-14 Version: 4.7.0
- Support API DescribeDisplayConfig.
- Support API ModifyDisplayConfig.
- Update API DescribeAndroidInstances: add request parameters QosRuleIds.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.QosRuleId.


2025-04-27 Version: 4.6.1
- Generated python 2023-09-30 for eds-aic.

2025-04-25 Version: 4.6.0
- Support API UpdateInstanceImage.
- Update API CreatePolicyGroup: add request parameters Watermark.
- Update API ListPolicyGroups: add response parameters Body.PolicyGroupModel.$.Watermark.
- Update API ModifyPolicyGroup: add request parameters Watermark.
- Update API RenewCloudPhoneNodes: add request parameters AutoPay.


2025-04-17 Version: 4.5.4
- Update API DescribeAndroidInstances: add request parameters AuthorizedUserId.
- Update API ListPolicyGroups: add response parameters Body.PolicyGroupModel.$.PolicyRelatedResources.


2025-04-17 Version: 4.5.4
- Update API DescribeAndroidInstances: add request parameters AuthorizedUserId.
- Update API ListPolicyGroups: add response parameters Body.PolicyGroupModel.$.PolicyRelatedResources.


2025-04-16 Version: 4.5.3
- Update API ModifyPolicyGroup: add request parameters NetRedirectPolicy.Rules.


2025-04-11 Version: 4.5.2
- Update API CreateApp: add request parameters SignApk.
- Update API DescribeApps: add request parameters AppType.
- Update API DescribeApps: add response parameters Body.Data.$.AppType.


2025-04-10 Version: 4.5.1
- Update API DescribeAndroidInstances: add request parameters OfficeSiteIds.


2025-04-09 Version: 4.5.0
- Support API ChangeCloudPhoneNode.
- Support API ExpandDataVolume.


2025-04-07 Version: 4.4.2
- Update API RebootAndroidInstancesInGroup: add request parameters SaleMode.
- Update API ResetAndroidInstancesInGroup: add request parameters SaleMode.
- Update API StartAndroidInstance: add request parameters SaleMode.
- Update API StopAndroidInstance: add request parameters SaleMode.


2025-04-03 Version: 4.4.1
- Update API CreateCloudPhoneNode: add request parameters DisplayConfig.
- Update API CreatePolicyGroup: add request parameters PolicyType.
- Update API DescribeAndroidInstances: add response parameters Body.InstanceModel.$.DisplayConfig.
- Update API DescribeCloudPhoneNodes: add response parameters Body.NodeModel.$.InstanceType.
- Update API ListPolicyGroups: add request parameters PolicyType.


2025-03-31 Version: 4.4.0
- Support API CreateCloudPhoneNode.
- Support API DeleteCloudPhoneNodes.
- Support API DescribeCloudPhoneNodes.
- Support API ModifyCloudPhoneNode.
- Support API RenewCloudPhoneNodes.


2025-03-14 Version: 4.3.2
- Update API DescribeAndroidInstanceGroups: update response param.
- Update API DescribeAndroidInstances: update response param.
- Update API DescribeImageList: update response param.
- Update API DescribeSpec: update response param.
- Update API SendFile: add param TargetFileName.


2025-03-13 Version: 4.3.1
- Generated python 2023-09-30 for eds-aic.

2025-03-13 Version: 4.3.0
- Support API ModifyInstanceChargeType.


2025-02-26 Version: 4.2.0
- Support API DisconnectAndroidInstance.
- Support API EndCoordination.
- Support API GenerateCoordinationCode.


2025-02-21 Version: 4.1.0
- Support API SetAdbSecure.
- Update API CreateAndroidInstanceGroup: add param EnableIpv6.
- Update API CreateAndroidInstanceGroup: add param Ipv6Bandwidth.
- Update API CreateAndroidInstanceGroup: add param Tag.
- Update API CreateApp: add param CustomAppInfo.
- Update API DescribeAndroidInstances: update response param.
- Update API SendFile: update param UploadEndpoint.


2025-01-07 Version: 3.2.2
- Generated python 2023-09-30 for eds-aic.

2025-01-07 Version: 3.2.1
- Generated python 2023-09-30 for eds-aic.

2025-01-03 Version: 3.2.0
- Support API OperateApp.
- Update API BackupFile: add param BackupAll.
- Update API DescribeAndroidInstances: update response param.
- Update API DescribeBackupFiles: add param BackupAll.
- Update API DescribeBackupFiles: update response param.
- Update API DescribeTasks: update response param.
- Update API RecoveryFile: add param BackupAll.


2024-12-25 Version: 3.1.0
- Support API BatchGetAcpConnectionTicket.


2024-12-20 Version: 3.0.5
- Update API DescribeAndroidInstances: add param BizRegionId.
- Update API DescribeAndroidInstances: add param Tag.
- Update API DescribeAndroidInstances: update response param.


2024-12-17 Version: 3.0.4
- Update API BackupFile: update response param.
- Update API DescribeApps: add param MD5.
- Update API DescribeApps: update response param.
- Update API DescribeTasks: add param InstanceId.
- Update API DescribeTasks: add param InstanceName.
- Update API DescribeTasks: add param Level.
- Update API DescribeTasks: add param Param.
- Update API DescribeTasks: add param ParentTaskId.
- Update API DescribeTasks: add param TaskStatuses.
- Update API DescribeTasks: add param TaskTypes.
- Update API DescribeTasks: update response param.
- Update API FetchFile: update response param.
- Update API InstallApp: update response param.
- Update API RecoveryFile: update response param.
- Update API SendFile: update response param.
- Update API UninstallApp: add param InstanceIdList.
- Update API UninstallApp: update param InstanceGroupIdList.
- Update API UninstallApp: update response param.


2024-12-06 Version: 3.0.3
- Generated python 2023-09-30 for eds-aic.

2024-12-06 Version: 3.0.2
- Update API BackupFile: add param BackupFileName.
- Update API DescribeAndroidInstanceGroups: update response param.


2024-11-22 Version: 3.0.1
- Update API CheckResourceStock: update param AcpSpecId.


2024-11-21 Version: 3.0.0
- Delete API GetAdbSecure.
- Delete API SetAdbSecure.
- Update API BackupFile: add param SourceAppList.
- Update API BackupFile: update param SourceFilePathList.
- Update API CreateApp: update param AppName.
- Update API CreatePolicyGroup: update param NetRedirectPolicy.
- Update API DescribeBackupFiles: add param StatusList.
- Update API DescribeBackupFiles: update response param.
- Update API DescribeRegions: add param AcceptLanguage.
- Update API DescribeRegions: update response param.
- Update API DescribeTasks: update response param.
- Update API ListPolicyGroups: update response param.
- Update API ModifyPolicyGroup: update param NetRedirectPolicy.


2024-11-04 Version: 2.0.2
- Update API RunCommand: add param ContentEncoding.


2024-10-24 Version: 2.0.1
- Update API CreateAndroidInstanceGroup: add param KeyPairId.


2024-10-17 Version: 2.0.0
- Update API BackupFile: update response param.
- Update API CheckResourceStock: add param Amount.
- Update API CreatePolicyGroup: add param LockResolution.
- Update API DescribeAndroidInstances: add param ChargeType.
- Update API DescribeAndroidInstances: add param InstanceGroupName.
- Update API DescribeAndroidInstances: update response param.
- Update API DescribeApps: update response param.
- Update API DescribeSpec: add param BizRegionId.
- Update API FetchFile: update response param.
- Update API ListPolicyGroups: update response param.
- Update API ModifyPolicyGroup: add param LockResolution.
- Update API RecoveryFile: update response param.
- Update API RunCommand: update param InstanceIds.
- Update API SendFile: update response param.


2024-08-22 Version: 1.3.5
- Update API CreateAndroidInstanceGroup: add param ClientToken.
- Update API CreateAndroidInstanceGroup: update param Amount.
- Update API CreateAndroidInstanceGroup: update response param.
- Update API CreateCustomImage: add param ClientToken.
- Update API CreateCustomImage: update response param.
- Update API CreatePolicyGroup: add param NetRedirectPolicy.
- Update API DescribeAndroidInstances: add param InstanceGroupIds.
- Update API DescribeTasks: update response param.
- Update API InstallApp: add param InstanceIdList.
- Update API InstallApp: update param InstanceGroupIdList.
- Update API ListPolicyGroups: update response param.
- Update API ModifyPolicyGroup: add param NetRedirectPolicy.


2024-08-19 Version: 1.3.4
- Update API CreateAndroidInstanceGroup: add param ClientToken.
- Update API CreateAndroidInstanceGroup: update param Amount.
- Update API CreateAndroidInstanceGroup: update response param.
- Update API CreateCustomImage: add param ClientToken.
- Update API CreateCustomImage: update response param.
- Update API CreatePolicyGroup: add param NetRedirectPolicy.
- Update API DescribeAndroidInstances: add param InstanceGroupIds.
- Update API InstallApp: add param InstanceIdList.
- Update API InstallApp: update param InstanceGroupIdList.
- Update API ListPolicyGroups: update response param.
- Update API ModifyPolicyGroup: add param NetRedirectPolicy.


2024-08-12 Version: 1.3.3
- Update API RecoveryFile: update param BackupFileId.
- Update API RecoveryFile: update param BackupFilePath.


2024-07-29 Version: 1.3.2
- Update API CheckResourceStock: add param GpuAcceleration.


2024-07-24 Version: 1.3.1
- Update API CreateAndroidInstanceGroup: add param GpuAcceleration.
- Update API DescribeAndroidInstanceGroups: update response param.
- Update API DescribeAndroidInstances: update response param.
- Update API DescribeImageList: update response param.
- Update API UpgradeAndroidInstanceGroup: update response param.


2024-07-03 Version: 1.3.0
- Support API DescribeTasks.
- Update API CreateAndroidInstanceGroup: add param Amount.
- Update API DescribeAndroidInstanceGroups: update response param.
- Update API RebootAndroidInstancesInGroup: add param ForceStop.
- Update API StopAndroidInstance: add param ForceStop.


2024-07-02 Version: 1.2.3
- Update API CreateAndroidInstanceGroup: add param Amount.
- Update API DescribeAndroidInstanceGroups: update response param.
- Update API RebootAndroidInstancesInGroup: add param ForceStop.
- Update API StopAndroidInstance: add param ForceStop.


2024-06-27 Version: 1.2.2
- Update API CreateApp: add param BizRegionId.
- Update API DescribeApps: add param BizRegionId.
- Update API DescribeApps: update response param.


2024-06-26 Version: 1.2.1
- Update API CreateApp: add param BizRegionId.
- Update API DescribeApps: add param BizRegionId.
- Update API DescribeApps: update response param.


2024-06-13 Version: 1.2.0
- Support API DescribeImageList.
- Support API RebootAndroidInstancesInGroup.
- Support API StopAndroidInstance.


2024-06-12 Version: 1.1.0
- Support API CreateAndroidInstanceGroup.
- Support API CreateApp.
- Support API DescribeApps.


2024-06-11 Version: 1.0.0
- Generated python 2023-09-30 for eds-aic.

