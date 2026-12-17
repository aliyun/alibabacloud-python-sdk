2026-12-17 Version: 3.14.1
- Update API SetDefaultTranscodeTemplateGroup: add request parameters AppId.


2026-11-25 Version: 3.13.0
- Generated python 2017-03-21 for vod.

2026-11-18 Version: 3.12.2
- Update API SubmitWorkflowJob: add request parameters ExtraInputs.


2026-08-26 Version: 3.12.1
- Update API GetAIMediaAuditJob: add response parameters Body.MediaAuditJob.Data.VideoResult.GreenEnhancedResult.
- Update API GetMediaAuditResult: add response parameters Body.MediaAuditResult.VideoResult.GreenEnhancedResult.
- Update API SubmitAIImageAuditJob: add request parameters CensorProvider.
- Update API SubmitAIImageAuditJob: add request parameters ImageService.
- Update API SubmitAIImageAuditJob: add request parameters ServiceParameters.
- Update API SubmitAIMediaAuditJob: add request parameters CensorProvider.
- Update API SubmitAIMediaAuditJob: add request parameters ServiceParameters.
- Update API SubmitAIMediaAuditJob: add request parameters VideoService.
- Update API SubmitAIMediaAuditJob: add request parameters VoiceService.


2026-08-21 Version: 3.12.0
- Support API GetMediaAiAnalysis.


2026-05-07 Version: 3.10.3
- Update API CreateUploadVideo: add request parameters EnableFirstFrameCover.
- Update API CreateUploadVideo: add request parameters GenerateThumbnail.
- Update API RegisterMedia: add request parameters EnableFirstFrameCover.
- Update API RegisterMedia: add request parameters GenerateThumbnail.
- Update API UploadMediaByURL: add request parameters EnableFirstFrameCover.
- Update API UploadMediaByURL: add request parameters GenerateThumbnail.


2026-04-23 Version: 3.10.2
- Update API DescribeVodDomainCertificateInfo: add request parameters HeraApiAutoVersion.


2026-02-06 Version: 3.10.1
- Update API GetPlayInfo: add request parameters CodecName.
- Update API GetURLUploadInfos: add response parameters Body.URLUploadInfoList.$.RegisteredMediaId.


2025-12-05 Version: 3.10.0
- Support API GetAppPlayKey.
- Support API SetAppPlayKey.


2025-12-03 Version: 3.9.2
- Update API BatchGetMediaInfos: add request parameters ReferenceIds.
- Update API BatchGetMediaInfos: add response parameters Body.NonExistReferenceIds.
- Update API BatchGetMediaInfos: add response parameters Body.MediaInfos.$.MediaInfo.ReferenceId.
- Update API CreateUploadVideo: add request parameters ReferenceId.
- Update API DeleteMezzanines: add request parameters ReferenceIds.
- Update API DeleteMezzanines: add response parameters Body.NonExistReferenceIds.
- Update API DeleteStream: add request parameters ReferenceId.
- Update API DeleteVideo: add request parameters ReferenceIds.
- Update API DeleteVideo: add response parameters Body.NonExistReferenceIds.
- Update API GetMezzanineInfo: add request parameters ReferenceId.
- Update API GetPlayInfo: add request parameters ReferenceId.
- Update API GetVideoInfo: add request parameters ReferenceId.
- Update API GetVideoInfo: add response parameters Body.Video.ReferenceId.
- Update API GetVideoInfos: add request parameters ReferenceIds.
- Update API GetVideoInfos: add response parameters Body.NonExistReferenceIds.
- Update API GetVideoInfos: add response parameters Body.VideoList.$.ReferenceId.
- Update API GetVideoList: add request parameters ReferenceIds.
- Update API GetVideoList: add response parameters Body.VideoList.$.ReferenceId.
- Update API GetVideoPlayAuth: add request parameters ReferenceId.
- Update API RefreshUploadVideo: add request parameters ReferenceId.
- Update API SearchMedia: add response parameters Body.MediaList.$.Audio.ReferenceId.
- Update API SearchMedia: add response parameters Body.MediaList.$.Video.ReferenceId.
- Update API SubmitSnapshotJob: add request parameters ReferenceId.
- Update API SubmitTranscodeJobs: add request parameters ReferenceId.
- Update API UpdateVideoInfo: add request parameters ReferenceId.
- Update API UpdateVideoInfos: add response parameters Body.NonExistReferenceIds.


2025-11-19 Version: 3.9.1
- Update API BatchGetMediaInfos: add response parameters Body.MediaInfos.$.MezzanineInfo.FileMD5.
- Update API GetMezzanineInfo: add response parameters Body.Mezzanine.FileMD5.


2025-09-22 Version: 3.9.0
- Support API DescribeVodUserVipsByDomain.


2025-08-20 Version: 3.8.2
- Generated python 2017-03-21 for vod.

2025-08-19 Version: 3.8.1
- Generated python 2017-03-21 for vod.

2025-08-06 Version: 3.8.0
- Support API AddCustomTemplateAndGroupConsole.
- Support API AddFilterConfigs.
- Support API AddFreeLicense.
- Support API AddLicense.
- Support API AddMediaSequences.
- Support API AddStorage.
- Support API AddWatermarkConsole.
- Support API AddWorkflow.
- Support API AssignProductAccountId.
- Support API AssumeExperienceRole.
- Support API AssumeOssRole.
- Support API AssumeSlsRole.
- Support API AssumeSlsRoleV2.
- Support API BlockVodObjectCaches.
- Support API CancelBucketRedundancyTransition.
- Support API CancelMediaExportJobs.
- Support API CheckLicense.
- Support API CheckVodDefaultRole.
- Support API ControlVodAppService.
- Support API CreateAppPolicy.
- Support API CreateDNADB.
- Support API CreateIntelligentStrategy.
- Support API CreateKMSServiceKey.
- Support API CreateLicense.
- Support API CreateMediaDNALib.
- Support API CreateMediaLifecycleRule.
- Support API CreateMultiOrderForLicense.
- Support API CreateOrder.
- Support API CreateOrderForLicense.
- Support API CreateVodRealTimeLogDelivery.
- Support API CreateVodUserUsageDetailDataExportTask.
- Support API DelApp.
- Support API DelFreeLicense.
- Support API DeleteAppLicense.
- Support API DeleteAppPolicy.
- Support API DeleteCustomTemplateConsole.
- Support API DeleteDNADB.
- Support API DeleteDRMCertInfo.
- Support API DeleteFilterConfigs.
- Support API DeleteFreeLicense.
- Support API DeleteIntelligentStrategy.
- Support API DeleteMediaExportJobs.
- Support API DeleteMediaLifecycleRule.
- Support API DeleteMessageCloudMonitorConfig.
- Support API DeleteStorage.
- Support API DeleteTemplateGroupConsole.
- Support API DeleteTranscodeTemplates.
- Support API DeleteVodRealTimeLogLogstore.
- Support API DeleteVodRealtimeLogDelivery.
- Support API DeleteWatermarkConsole.
- Support API DeleteWorkflow.
- Support API DescribeBizUserType.
- Support API DescribeCdnDomainLogs.
- Support API DescribeDailyAsyncJob.
- Support API DescribeDomainBpsData.
- Support API DescribeDomainFlowData.
- Support API DescribeFileIdPlayStatisByEdge.
- Support API DescribeFileIdPlayStatisByOrigin.
- Support API DescribeFilterConfigs.
- Support API DescribeMultiPriceForLicense.
- Support API DescribePlayDetail.
- Support API DescribePlayEventList.
- Support API DescribePlayFirstFrameDurationMetricData.
- Support API DescribePlayList.
- Support API DescribePlayMetricAuth.
- Support API DescribePlayMetricData.
- Support API DescribePlayQoeList.
- Support API DescribePlayQosList.
- Support API DescribeQueryConfigs.
- Support API DescribeRefreshQuota.
- Support API DescribeRefreshTasks.
- Support API DescribeUserVodStatus.
- Support API DescribeVodAppName.
- Support API DescribeVodCertificateDetail.
- Support API DescribeVodCertificateDetailById.
- Support API DescribeVodDomainCname.
- Support API DescribeVodDomainHttpCodeData.
- Support API DescribeVodDomainISPData.
- Support API DescribeVodDomainPvData.
- Support API DescribeVodDomainRealTimeSrcBpsData.
- Support API DescribeVodDomainRealTimeSrcTrafficData.
- Support API DescribeVodDomainRealtimeLogDelivery.
- Support API DescribeVodDomainRegionData.
- Support API DescribeVodDomainStagingConfig.
- Support API DescribeVodDomainTopReferVisit.
- Support API DescribeVodDomainTopUrlVisit.
- Support API DescribeVodDomainUvData.
- Support API DescribeVodDomainsUsageByDay.
- Support API DescribeVodMultiUsageData.
- Support API DescribeVodPlayerCollectData.
- Support API DescribeVodPlayerCollectDataDemo.
- Support API DescribeVodPlayerDimensionData.
- Support API DescribeVodPlayerDimensionDataDemo.
- Support API DescribeVodPlayerMetricData.
- Support API DescribeVodPlayerMetricDataDemo.
- Support API DescribeVodRealtimeDeliveryAcc.
- Support API DescribeVodRealtimeLogAuthorized.
- Support API DescribeVodService.
- Support API DescribeVodStatis.
- Support API DescribeVodTagResources.
- Support API DescribeVodTopDomainsByFlow.
- Support API DescribeVodUserBillPrediction.
- Support API DescribeVodUserQuota.
- Support API DescribeVodUserResourcePackage.
- Support API DescribeVodUserTags.
- Support API DescribeVodUserUsageDetailDataExportTask.
- Support API DisableVodRealtimeLogDelivery.
- Support API DisplayAIAuditSwitch.
- Support API EditAppInfo.
- Support API EditLicense.
- Support API EnableVodRealtimeLogDelivery.
- Support API FaceRegistration.
- Support API GetAICaptionExtractionJobs.
- Support API GetAIService.
- Support API GetAIStatis.
- Support API GetAppPolicies.
- Support API GetAuditResult.
- Support API GetAuditResultDetail.
- Support API GetBucketDeleteTask.
- Support API GetCDNStatis.
- Support API GetCDNStatisSum.
- Support API GetCheckChannel.
- Support API GetClientConfig.
- Support API GetCustomerConfig.
- Support API GetDNADB.
- Support API GetDRMCertInfo.
- Support API GetDRMLicense.
- Support API GetDailyPlayStatis.
- Support API GetIntelligentStrategy.
- Support API GetKMSServiceKey.
- Support API GetLicenseInfo.
- Support API GetLicenseKey.
- Support API GetLicensePurchaseStatus.
- Support API GetLicenses.
- Support API GetMTSStatis.
- Support API GetMediaExportJobs.
- Support API GetMediaLifecycleRule.
- Support API GetMessageCallbackEventList.
- Support API GetMessageCloudMonitorConfig.
- Support API GetMessageCloudMonitorEventList.
- Support API GetOSSFlowStatis.
- Support API GetOSSStatis.
- Support API GetPageByCondAppInfo.
- Support API GetPageByCondLicenseInstance.
- Support API GetPersonalStorageList.
- Support API GetPlanSpecificationForLicense.
- Support API GetPlayConfig.
- Support API GetPlayerConfig.
- Support API GetSdkIntegration.
- Support API GetSdkList.
- Support API GetSpecificationsForLicense.
- Support API GetStorageInfo.
- Support API GetStorageList.
- Support API GetStorageNotifyConfig.
- Support API GetStorageRegionList.
- Support API GetTemplateGroupConsole.
- Support API GetTotalStatis.
- Support API GetUnactivatedLicenseOrder.
- Support API GetUploadProgress.
- Support API GetVideoConfig.
- Support API GetVideoDNAResult.
- Support API GetVideoPlayInfo.
- Support API GetVodServiceRegion.
- Support API GetWatermarkConsole.
- Support API GetWatermarksConsole.
- Support API GetWorkflow.
- Support API HttpRequestVodTestTool.
- Support API InitialTranscodeConfig.
- Support API ListAIASRJob.
- Support API ListAIStatisType.
- Support API ListAIVideoCategoryJob.
- Support API ListAIVideoCensorJob.
- Support API ListAIVideoCoverJob.
- Support API ListAIVideoFaceRecogJob.
- Support API ListAIVideoPornRecogJob.
- Support API ListAIVideoSummaryJob.
- Support API ListAIVideoTagJob.
- Support API ListAIVideoTerrorismRecogJob.
- Support API ListAppPolicy.
- Support API ListBucketRedundancyTransition.
- Support API ListDNADB.
- Support API ListDRMCertInfo.
- Support API ListIntelligentStrategy.
- Support API ListLicenseInfos.
- Support API ListLicenses.
- Support API ListMediaDNADeleteJob.
- Support API ListMediaDNALibs.
- Support API ListMediaExportJobs.
- Support API ListMediaLifecycleRule.
- Support API ListStrategyExecutionRecord.
- Support API ListTagResources.
- Support API ListTemplateGroup.
- Support API ListTemplateGroupConsole.
- Support API ListVodEsTemplateInfo.
- Support API ListVodRealtimeLogDelivery.
- Support API ListVodRealtimeLogDeliveryDomains.
- Support API ListVodRealtimeLogDeliveryInfos.
- Support API ListVodTagResources.
- Support API ListWorkflow.
- Support API ModifyLicenseInfo.
- Support API ModifyVodDomainSchdmByProperty.
- Support API ModifyVodService.
- Support API OpenVodService.
- Support API PreloadPlayDeviceAbility.
- Support API PublishVodStagingConfigToProduction.
- Support API PushObjectCache.
- Support API QueryCssOrderForLicense.
- Support API RefreshObjectCaches.
- Support API RegistDRMCertInfo.
- Support API RenewAppLicense.
- Support API RenewFreeLicense.
- Support API ReportUploadProgress.
- Support API RollbackVodStagingConfig.
- Support API SetAIService.
- Support API SetCheckChannel.
- Support API SetCustomerConfig.
- Support API SetDefaultPlayDomain.
- Support API SetDefaultTemplateGroupConsole.
- Support API SetDefaultUploadStorage.
- Support API SetDefaultVodTemplate.
- Support API SetDefaultWatermarkConsole.
- Support API SetL2OssKeyConfig.
- Support API SetMessageCloudMonitorConfig.
- Support API SetStorageACL.
- Support API SetVodDomainStagingConfig.
- Support API StartVodDomain.
- Support API StopVodDomain.
- Support API SubmitAIASRJob.
- Support API SubmitAICaptionExtractionJob.
- Support API SubmitAIVideoCategoryJob.
- Support API SubmitAIVideoCensorJob.
- Support API SubmitAIVideoCoverJob.
- Support API SubmitAIVideoFaceRecogJob.
- Support API SubmitAIVideoPornRecogJob.
- Support API SubmitAIVideoSummaryJob.
- Support API SubmitAIVideoTagJob.
- Support API SubmitAIVideoTerrorismRecogJob.
- Support API SubmitBucketDeleteTask.
- Support API SubmitBucketRedundancyTransition.
- Support API SubmitDNAInitializationJob.
- Support API SubmitLiveEditing.
- Support API SubmitMediaExportJob.
- Support API SubmitPreprocessJobsConsole.
- Support API SyncUserProdAccountAndBucket.
- Support API TagResources.
- Support API TagVodResources.
- Support API TerminateBucketDeleteTask.
- Support API UnTagVodResources.
- Support API UntagResources.
- Support API UpdateAppPolicy.
- Support API UpdateCustomTemplateAndGroupConsole.
- Support API UpdateDNADB.
- Support API UpdateIntelligentStrategy.
- Support API UpdateMediaLifecycleRule.
- Support API UpdateStreamInfo.
- Support API UpdateWatermarkConsole.
- Support API UpdateWorkflow.
- Support API ValidateCdnUrlAuth.


2025-08-06 Version: 3.8.0
- Support API AddCustomTemplateAndGroupConsole.
- Support API AddFilterConfigs.
- Support API AddFreeLicense.
- Support API AddLicense.
- Support API AddMediaSequences.
- Support API AddStorage.
- Support API AddWatermarkConsole.
- Support API AddWorkflow.
- Support API AssignProductAccountId.
- Support API AssumeExperienceRole.
- Support API AssumeOssRole.
- Support API AssumeSlsRole.
- Support API AssumeSlsRoleV2.
- Support API BlockVodObjectCaches.
- Support API CancelBucketRedundancyTransition.
- Support API CancelMediaExportJobs.
- Support API CheckLicense.
- Support API CheckVodDefaultRole.
- Support API ControlVodAppService.
- Support API CreateAppPolicy.
- Support API CreateDNADB.
- Support API CreateIntelligentStrategy.
- Support API CreateKMSServiceKey.
- Support API CreateLicense.
- Support API CreateMediaDNALib.
- Support API CreateMediaLifecycleRule.
- Support API CreateMultiOrderForLicense.
- Support API CreateOrder.
- Support API CreateOrderForLicense.
- Support API CreateVodRealTimeLogDelivery.
- Support API CreateVodUserUsageDetailDataExportTask.
- Support API DelApp.
- Support API DelFreeLicense.
- Support API DeleteAppLicense.
- Support API DeleteAppPolicy.
- Support API DeleteCustomTemplateConsole.
- Support API DeleteDNADB.
- Support API DeleteDRMCertInfo.
- Support API DeleteFilterConfigs.
- Support API DeleteFreeLicense.
- Support API DeleteIntelligentStrategy.
- Support API DeleteMediaExportJobs.
- Support API DeleteMediaLifecycleRule.
- Support API DeleteMessageCloudMonitorConfig.
- Support API DeleteStorage.
- Support API DeleteTemplateGroupConsole.
- Support API DeleteTranscodeTemplates.
- Support API DeleteVodRealTimeLogLogstore.
- Support API DeleteVodRealtimeLogDelivery.
- Support API DeleteWatermarkConsole.
- Support API DeleteWorkflow.
- Support API DescribeBizUserType.
- Support API DescribeCdnDomainLogs.
- Support API DescribeDailyAsyncJob.
- Support API DescribeDomainBpsData.
- Support API DescribeDomainFlowData.
- Support API DescribeFileIdPlayStatisByEdge.
- Support API DescribeFileIdPlayStatisByOrigin.
- Support API DescribeFilterConfigs.
- Support API DescribeMultiPriceForLicense.
- Support API DescribePlayDetail.
- Support API DescribePlayEventList.
- Support API DescribePlayFirstFrameDurationMetricData.
- Support API DescribePlayList.
- Support API DescribePlayMetricAuth.
- Support API DescribePlayMetricData.
- Support API DescribePlayQoeList.
- Support API DescribePlayQosList.
- Support API DescribeQueryConfigs.
- Support API DescribeRefreshQuota.
- Support API DescribeRefreshTasks.
- Support API DescribeUserVodStatus.
- Support API DescribeVodAppName.
- Support API DescribeVodCertificateDetail.
- Support API DescribeVodCertificateDetailById.
- Support API DescribeVodDomainCname.
- Support API DescribeVodDomainHttpCodeData.
- Support API DescribeVodDomainISPData.
- Support API DescribeVodDomainPvData.
- Support API DescribeVodDomainRealTimeSrcBpsData.
- Support API DescribeVodDomainRealTimeSrcTrafficData.
- Support API DescribeVodDomainRealtimeLogDelivery.
- Support API DescribeVodDomainRegionData.
- Support API DescribeVodDomainStagingConfig.
- Support API DescribeVodDomainTopReferVisit.
- Support API DescribeVodDomainTopUrlVisit.
- Support API DescribeVodDomainUvData.
- Support API DescribeVodDomainsUsageByDay.
- Support API DescribeVodMultiUsageData.
- Support API DescribeVodPlayerCollectData.
- Support API DescribeVodPlayerCollectDataDemo.
- Support API DescribeVodPlayerDimensionData.
- Support API DescribeVodPlayerDimensionDataDemo.
- Support API DescribeVodPlayerMetricData.
- Support API DescribeVodPlayerMetricDataDemo.
- Support API DescribeVodRealtimeDeliveryAcc.
- Support API DescribeVodRealtimeLogAuthorized.
- Support API DescribeVodService.
- Support API DescribeVodStatis.
- Support API DescribeVodTagResources.
- Support API DescribeVodTopDomainsByFlow.
- Support API DescribeVodUserBillPrediction.
- Support API DescribeVodUserQuota.
- Support API DescribeVodUserResourcePackage.
- Support API DescribeVodUserTags.
- Support API DescribeVodUserUsageDetailDataExportTask.
- Support API DisableVodRealtimeLogDelivery.
- Support API DisplayAIAuditSwitch.
- Support API EditAppInfo.
- Support API EditLicense.
- Support API EnableVodRealtimeLogDelivery.
- Support API FaceRegistration.
- Support API GetAICaptionExtractionJobs.
- Support API GetAIService.
- Support API GetAIStatis.
- Support API GetAppPolicies.
- Support API GetAuditResult.
- Support API GetAuditResultDetail.
- Support API GetBucketDeleteTask.
- Support API GetCDNStatis.
- Support API GetCDNStatisSum.
- Support API GetCheckChannel.
- Support API GetClientConfig.
- Support API GetCustomerConfig.
- Support API GetDNADB.
- Support API GetDRMCertInfo.
- Support API GetDRMLicense.
- Support API GetDailyPlayStatis.
- Support API GetIntelligentStrategy.
- Support API GetKMSServiceKey.
- Support API GetLicenseInfo.
- Support API GetLicenseKey.
- Support API GetLicensePurchaseStatus.
- Support API GetLicenses.
- Support API GetMTSStatis.
- Support API GetMediaExportJobs.
- Support API GetMediaLifecycleRule.
- Support API GetMessageCallbackEventList.
- Support API GetMessageCloudMonitorConfig.
- Support API GetMessageCloudMonitorEventList.
- Support API GetOSSFlowStatis.
- Support API GetOSSStatis.
- Support API GetPageByCondAppInfo.
- Support API GetPageByCondLicenseInstance.
- Support API GetPersonalStorageList.
- Support API GetPlanSpecificationForLicense.
- Support API GetPlayConfig.
- Support API GetPlayerConfig.
- Support API GetSdkIntegration.
- Support API GetSdkList.
- Support API GetSpecificationsForLicense.
- Support API GetStorageInfo.
- Support API GetStorageList.
- Support API GetStorageNotifyConfig.
- Support API GetStorageRegionList.
- Support API GetTemplateGroupConsole.
- Support API GetTotalStatis.
- Support API GetUnactivatedLicenseOrder.
- Support API GetUploadProgress.
- Support API GetVideoConfig.
- Support API GetVideoDNAResult.
- Support API GetVideoPlayInfo.
- Support API GetVodServiceRegion.
- Support API GetWatermarkConsole.
- Support API GetWatermarksConsole.
- Support API GetWorkflow.
- Support API HttpRequestVodTestTool.
- Support API InitialTranscodeConfig.
- Support API ListAIASRJob.
- Support API ListAIStatisType.
- Support API ListAIVideoCategoryJob.
- Support API ListAIVideoCensorJob.
- Support API ListAIVideoCoverJob.
- Support API ListAIVideoFaceRecogJob.
- Support API ListAIVideoPornRecogJob.
- Support API ListAIVideoSummaryJob.
- Support API ListAIVideoTagJob.
- Support API ListAIVideoTerrorismRecogJob.
- Support API ListAppPolicy.
- Support API ListBucketRedundancyTransition.
- Support API ListDNADB.
- Support API ListDRMCertInfo.
- Support API ListIntelligentStrategy.
- Support API ListLicenseInfos.
- Support API ListLicenses.
- Support API ListMediaDNADeleteJob.
- Support API ListMediaDNALibs.
- Support API ListMediaExportJobs.
- Support API ListMediaLifecycleRule.
- Support API ListStrategyExecutionRecord.
- Support API ListTagResources.
- Support API ListTemplateGroup.
- Support API ListTemplateGroupConsole.
- Support API ListVodEsTemplateInfo.
- Support API ListVodRealtimeLogDelivery.
- Support API ListVodRealtimeLogDeliveryDomains.
- Support API ListVodRealtimeLogDeliveryInfos.
- Support API ListVodTagResources.
- Support API ListWorkflow.
- Support API ModifyLicenseInfo.
- Support API ModifyVodDomainSchdmByProperty.
- Support API ModifyVodService.
- Support API OpenVodService.
- Support API PreloadPlayDeviceAbility.
- Support API PublishVodStagingConfigToProduction.
- Support API PushObjectCache.
- Support API QueryCssOrderForLicense.
- Support API RefreshObjectCaches.
- Support API RegistDRMCertInfo.
- Support API RenewAppLicense.
- Support API RenewFreeLicense.
- Support API ReportUploadProgress.
- Support API RollbackVodStagingConfig.
- Support API SetAIService.
- Support API SetCheckChannel.
- Support API SetCustomerConfig.
- Support API SetDefaultPlayDomain.
- Support API SetDefaultTemplateGroupConsole.
- Support API SetDefaultUploadStorage.
- Support API SetDefaultVodTemplate.
- Support API SetDefaultWatermarkConsole.
- Support API SetL2OssKeyConfig.
- Support API SetMessageCloudMonitorConfig.
- Support API SetStorageACL.
- Support API SetVodDomainStagingConfig.
- Support API StartVodDomain.
- Support API StopVodDomain.
- Support API SubmitAIASRJob.
- Support API SubmitAICaptionExtractionJob.
- Support API SubmitAIVideoCategoryJob.
- Support API SubmitAIVideoCensorJob.
- Support API SubmitAIVideoCoverJob.
- Support API SubmitAIVideoFaceRecogJob.
- Support API SubmitAIVideoPornRecogJob.
- Support API SubmitAIVideoSummaryJob.
- Support API SubmitAIVideoTagJob.
- Support API SubmitAIVideoTerrorismRecogJob.
- Support API SubmitBucketDeleteTask.
- Support API SubmitBucketRedundancyTransition.
- Support API SubmitDNAInitializationJob.
- Support API SubmitLiveEditing.
- Support API SubmitMediaExportJob.
- Support API SubmitPreprocessJobsConsole.
- Support API SyncUserProdAccountAndBucket.
- Support API TagResources.
- Support API TagVodResources.
- Support API TerminateBucketDeleteTask.
- Support API UnTagVodResources.
- Support API UntagResources.
- Support API UpdateAppPolicy.
- Support API UpdateCustomTemplateAndGroupConsole.
- Support API UpdateDNADB.
- Support API UpdateIntelligentStrategy.
- Support API UpdateMediaLifecycleRule.
- Support API UpdateStreamInfo.
- Support API UpdateWatermarkConsole.
- Support API UpdateWorkflow.
- Support API ValidateCdnUrlAuth.


2025-04-23 Version: 3.7.4
- Update API GetJobDetail: add response parameters Body.WorkflowTaskDetail.


2025-04-17 Version: 3.7.3
- Update API SubmitWorkflowJob: add response parameters Body.TaskId.


2025-03-21 Version: 3.7.2
- Generated python 2017-03-21 for vod.

2025-03-21 Version: 3.7.1
- Generated python 2017-03-21 for vod.

2025-03-21 Version: 3.7.0
- Support API GetDailyPlayRegionStatis.


2025-03-20 Version: 3.6.1
- Update API DescribeVodTieringStorageData: add param AppId.
- Update API DescribeVodTieringStorageRetrievalData: add param AppId.


2025-03-13 Version: 3.6.0
- Support API DescribeVodEditingUsageData.
- Update API GetVideoList: update response param.


2025-03-13 Version: 3.6.0
- Support API DescribeVodEditingUsageData.
- Update API GetVideoList: update response param.


2025-03-13 Version: 3.6.0
- Support API DescribeVodEditingUsageData.
- Update API GetVideoList: update response param.


2025-03-13 Version: 3.6.0
- Support API DescribeVodEditingUsageData.
- Update API GetVideoList: update response param.


2025-01-08 Version: 3.5.1
- Update API BatchGetMediaInfos: update response param.


2024-12-19 Version: 3.5.0
- Support API BatchGetMediaInfos.
- Support API DescribeMediaDistribution.
- Update API DescribeVodDomainUsageData: update param DomainName.
- Update API UploadStreamByURL: add param UploadMetadata.


2024-12-09 Version: 3.4.1
- Update API GetPlayInfo: update response param.


2024-12-06 Version: 3.4.0
- Support API GetJobDetail.
- Support API ListJobInfo.
- Update API GetTranscodeTask: add param JobIds.
- Update API GetTranscodeTask: update param TranscodeTaskId.
- Update API GetTranscodeTask: update response param.


2024-11-29 Version: 3.3.2
- Generated python 2017-03-21 for vod.

2024-11-28 Version: 3.3.1
- Update API GetVideoInfo: update response param.
- Update API GetVideoInfos: update response param.
- Update API SubmitTranscodeJobs: add param SessionId.
- Update API UpdateVideoInfo: add param UserData.


2024-10-11 Version: 3.3.0
- Support API ChangeResourceGroup.
- Update API GetPlayInfo: update response param.


2024-08-21 Version: 3.2.0
- Support API DescribeVodSSLCertificateList.
- Support API SetVodDomainSSLCertificate.
- Update API DescribeVodDomainCertificateInfo: update response param.


2024-08-20 Version: 3.1.0
- Support API DescribeVodDomainMax95BpsData.


2024-08-13 Version: 3.0.1
- Update API CreateAppInfo: add param ResourceGroupId.
- Update API DescribeVodCertificateList: update response param.
- Update API GetAppInfos: update response param.
- Update API GetMezzanineInfo: update response param.
- Update API ListAppInfo: add param ResourceGroupId.
- Update API ListAppInfo: update response param.
- Update API SetMessageCallback: update param CallbackURL.
- Update API SubmitAIMediaAuditJob: update param TemplateId.


2024-07-05 Version: 3.0.0
- Support API DescribeVodDomainQpsData.
- Support API DescribeVodTieringStorageData.
- Support API DescribeVodTieringStorageRetrievalData.
- Update API DescribeVodDomainDetail: update response param.
- Update API DescribeVodDomainRealTimeReqHitRateData: update response param.
- Update API DescribeVodDomainReqHitRateData: update response param.
- Update API DescribeVodMediaPlayData: update response param.
- Update API DescribeVodStorageData: add param AppId.
- Update API GetVideoInfo: update response param.
- Update API GetVideoInfos: update response param.
- Update API PreloadVodObjectCaches: add param Area.
- Update API PreloadVodObjectCaches: add param L2Preload.
- Update API PreloadVodObjectCaches: add param WithHeader.
- Update API UpdateWatermark: update param Name.


2024-04-25 Version: 2.23.0
- Support API DescribeVodDomainRealTimeDetailData.


2024-04-25 Version: 2.22.0
- Support API DescribeVodDomainBpsDataByLayer.
- Support API DescribeVodDomainHitRateData.
- Support API DescribeVodDomainRealTimeBpsData.
- Support API DescribeVodDomainRealTimeByteHitRateData.
- Support API DescribeVodDomainRealTimeHttpCodeData.
- Support API DescribeVodDomainRealTimeQpsData.
- Support API DescribeVodDomainRealTimeReqHitRateData.
- Support API DescribeVodDomainRealTimeTrafficData.
- Support API DescribeVodDomainReqHitRateData.
- Support API DescribeVodRangeDataByLocateAndIspService.


2024-04-11 Version: 2.21.0
- Support API DescribeVodMediaPlayData.
- Update API DeleteAttachedMedia: update param MediaIds.
- Update API DescribeVodStorageData: update param Storage.
- Update API DescribeVodStorageData: update param StorageType.
- Update API DescribeVodTranscodeData: update param Specification.
- Update API DescribeVodTranscodeData: update param Storage.
- Update API RefreshVodObjectCaches: add param Force.
- Update API RestoreMedia: update param MediaIds.


2024-03-26 Version: 2.20.1
- Update API DescribeVodDomainUsageData: update response param.
- Update API DescribeVodTranscodeData: add param AppId.


2024-01-05 Version: 2.20.0
- Generated python 2017-03-21 for vod.

2023-12-15 Version: 2.19.1
- Generated python 2017-03-21 for vod.

2023-12-13 Version: 2.19.0
- Generated python 2017-03-21 for vod.

2023-11-03 Version: 2.18.1
- Generated python 2017-03-21 for vod.

2023-10-18 Version: 2.18.0
- Generated python 2017-03-21 for vod.

2023-08-19 Version: 2.17.0
- Generated python 2017-03-21 for vod.

2023-04-26 Version: 2.16.16
- Api add media storage class.

2023-04-26 Version: 2.16.15
- Api add media storage class.

2023-03-02 Version: 2.16.14
- Api DescribeVodDomainUsageData add parameter Interval.

2022-12-23 Version: 2.16.12
- Support resourcegroup.

2022-10-27 Version: 2.16.11
- Modify DescribeVodUserDomains api.
- Modify CreateUploadImage api.

2022-08-25 Version: 2.16.10
- Add kms apis.

2022-04-11 Version: 2.16.9
- Set multiple apis to public.

2022-02-11 Version: 2.16.8
- Add media entity APIs.

2021-12-22 Version: 2.16.6
- Add return fields to UploadStreamByURL.
- Set DescribeVodDomainSrcTrafficData pulic.

2021-12-20 Version: 2.16.5
- Add return fields to UploadStreamByURL.

2021-11-24 Version: 2.16.4
- Set API DescribeVodDomainSrcBpsData to public.

2021-11-16 Version: 2.16.3
- Add parameter type HDRType.

2021-11-02 Version: 2.16.0
- Add API UploadStreamByURL.

2021-09-16 Version: 2.15.13
- Add copyright invasion detection APIs.

2021-03-31 Version: 2.0.2
- Generated python 2017-03-21 for vod.

2021-03-08 Version: 2.0.1
- Generated python 2017-03-21 for vod.

2020-12-30 Version: 2.0.0
- AMP Version Change.

