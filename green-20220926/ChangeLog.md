2026-12-29 Version: 1.14.2
- Update API GetKeywordLib: add response parameters Body.Data.DistanceEnabled.
- Update API GetKeywordLib: add response parameters Body.Data.DistanceValue.
- Update API GetKeywordLib: add response parameters Body.Data.MatchMode.
- Update API ListKeywordLibs: add response parameters Body.Data.$.DistanceEnabled.
- Update API ListKeywordLibs: add response parameters Body.Data.$.DistanceValue.
- Update API ListKeywordLibs: add response parameters Body.Data.$.MatchMode.
- Update API UpdateKeywordLib: add request parameters DistanceEnabled.
- Update API UpdateKeywordLib: add request parameters DistanceValue.
- Update API UpdateKeywordLib: add request parameters MatchMode.


2026-12-26 Version: 1.14.1
- Update API GetScanResult: add response parameters Body.Data.Items.$.CoverLabels.
- Update API GetScanResult: add response parameters Body.Data.Items.$.CoverRiskLevel.
- Update API GetScanResult: add response parameters Body.Data.Items.$.TitleLabels.
- Update API GetScanResult: add response parameters Body.Data.Items.$.TitleRiskLevel.


2026-12-21 Version: 1.14.0
- Support API ListGuardAccess.


2026-12-15 Version: 1.13.7
- Update API ExportScanResult: add request parameters ExportMode.
- Update API ExportScanResult: add request parameters ExportName.
- Update API ExportScanResult: add request parameters Scene.


2026-11-19 Version: 1.13.6
- Update API GetAiAppDetail: add request parameters EndTime.
- Update API GetAiAppDetail: add request parameters StartTime.
- Update API GetAiAppDetail: add response parameters Body.Channel.
- Update API GetAiAppDetail: add response parameters Body.Property.
- Update API GetAiAppDetail: add response parameters Body.RiskStats.
- Update API GetRiskStats: add request parameters Channel.
- Update API ListAiAppByPage: add response parameters Body.Items.$.RiskStats.


2026-10-15 Version: 1.13.5
- Update API GetKeywordLib: add request parameters ServiceCode.
- Update API GetKeywordLib: add response parameters Body.Data.PreprocessList.
- Update API ListKeywordLibs: add request parameters ServiceCode.
- Update API ListKeywordLibs: add response parameters Body.Data.$.PreprocessList.
- Update API UpdateServiceConfig: add request parameters KeywordLibProcessConf.


2026-09-22 Version: 1.13.4
- Update API ExportCipStats: add request parameters Query.


2026-08-07 Version: 1.12.0
- Support API GetGuardLogStats.
- Support API GetUploadContent.


2026-07-24 Version: 1.10.0
- Support API ConfirmAiAppScan.
- Update API GetScanResult: add response parameters Body.Data.Items.$.BailianRequestId.
- Update API GetScanResult: add response parameters Body.Data.Items.$.Ext.
- Update API GetUploadInfo: add response parameters Body.SecurityToken.
- Update API ListOssCheckResult: add response parameters Body.Items.$.LabelDetails.
- Update API ListOssCheckResult: add response parameters Body.Items.$.LabelDetails2.


2026-06-16 Version: 1.9.1
- Update API AddKeywordLib: add request parameters Properties.
- Update API AddKeywordLib: add request parameters TenantCode.
- Update API AddKeywords: add request parameters TenantCode.
- Update API AddKeywordsToLib: add request parameters Properties.
- Update API AddKeywordsToLib: add request parameters TenantCode.
- Update API DeleteKeyword: add request parameters TenantCode.
- Update API DeleteKeywordLib: add request parameters TenantCode.
- Update API ExportKeyword: add request parameters TenantCode.
- Update API GetKeywordLib: add request parameters TenantCode.
- Update API ListImageLib: add request parameters ServiceCode.
- Update API ListImageLib: add response parameters Body.MaxLibCount.
- Update API ListKeywordLibs: add request parameters TenantCode.
- Update API ListKeywords: add request parameters TenantCode.
- Update API ListKeywords: add response parameters Body.Data.Items.$.Properties.
- Update API UpdateImageLibFreeInspection: add request parameters ServiceCode.
- Update API UpdateKeywordLib: add request parameters TenantCode.


2026-06-15 Version: 1.9.0
- Support API GetTuneProposalById.
- Update API GetPromptTestResult: add response parameters Body.Result.$.LabelDetails.$.Reason.


2026-05-20 Version: 1.8.0
- Support API CreateImageLib.


2026-04-22 Version: 1.7.0
- Support API DescribeOssV2Result.
- Support API MarkOssV2Result.
- Update API ListServiceConfigs: add response parameters Body.Data.$.SceneType.


2026-02-26 Version: 1.6.0
- Support API GetPromptTestResult.


2026-02-09 Version: 1.5.7
- Update API GetCipStats: add request parameters Query.


2026-02-09 Version: 1.5.7
- Update API GetCipStats: add request parameters Query.


2025-12-23 Version: 1.5.4
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.AccountId.
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.DataId.


2025-12-23 Version: 1.5.4
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.AccountId.
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.DataId.


2025-12-23 Version: 1.5.4
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.AccountId.
- Update API GetTextScanResult: add response parameters Body.Data.Items.$.DataId.


2025-12-19 Version: 1.5.3
- Update API GetScanResult: add response parameters Body.Data.Items.$.AccountId.
- Update API GetScanResult: add response parameters Body.Data.Items.$.LiveId.


2025-12-02 Version: 1.5.2
- Update API GetUserBuyStatus: add response parameters Body.Data.InstanceId.


2025-08-12 Version: 1.5.1
- Update API LlmStreamChat: add request parameters Type.


2025-07-31 Version: 1.5.0
- Support API CreateOnlineTest.
- Support API DeleteOnlineTest.
- Support API DescribeOnlineTestResult.
- Support API GetOssCheckFreezeResult.
- Support API GetOssCheckResultDetail.
- Support API GetOssCheckTaskInfo.
- Support API GetUploadLink.
- Support API OssCheckResultList.
- Support API StopOnlineTest.
- Support API UpdateOssCheckResultsBatchFeedback.
- Support API UpdateOssCheckResultsFeedBack.
- Support API UpdateOssCheckResultsFreeze.
- Support API UpdateOssCheckResultsUnfreeze.
- Update API CreatStockOssCheckTask: add request parameters FreezeRestorePath.
- Update API CreatStockOssCheckTask: add request parameters Referer.
- Update API ExportResult: add request parameters Source.
- Update API GetFeatureConfig: add request parameters Query.
- Update API GetStockOssCheckTasksList: add response parameters Body.Items.$.Config.FreezeRestorePath.
- Update API GetStockOssCheckTasksList: add response parameters Body.Items.$.Config.Referer.
- Update API GetStockOssCheckTasksList: add response parameters Body.Items.$.Config.UserFreezeConfig.


2025-06-27 Version: 1.4.0
- Support API LlmStreamChat.
- Update API GetScanResult: add response parameters Body.Data.Items.$.GuardFileUrls.
- Update API GetScanResult: add response parameters Body.Data.Items.$.GuardImageUrls.
- Update API GetScanResult: add response parameters Body.Data.Items.$.MaliciousFileLevel.
- Update API GetScanResult: add response parameters Body.Data.Items.$.MaliciousUrlLevel.
- Update API GetServiceConf: add response parameters Body.ServiceType.
- Update API UpdateServiceConfig: add request parameters ServiceConfig.


2025-06-13 Version: 1.3.3
- Update API GetScanResult: add response parameters Body.Data.Items.$.ApiLabels.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ApiRequestTime.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ApiRiskLevel.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ApiService.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ApiTaskId.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ManualOnly.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ResourceType.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ReviewLabels.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ReviewRiskLevel.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ReviewTime.
- Update API GetScanResult: add response parameters Body.Data.Items.$.ReviewUid.
- Update API GetScanResult: add response parameters Body.Data.Items.$.Reviewed.
- Update API GetServiceConfig: add response parameters Body.Data.CustomServiceConf.ManualMachineConfig.
- Update API UpdateScanResultFeedback: add request parameters Labels.
- Update API UpdateScanResultFeedback: add request parameters RiskLevel.
- Update API UpdateServiceConfig: add request parameters ManualMachineConfig.


2025-05-07 Version: 1.3.2
- Generated python 2022-09-26 for Green.

2025-03-31 Version: 1.3.0
- Support API DeleteFeatureConfig.
- Support API GetFeatureConfig.
- Support API ModifyFeatureConfig.
- Update API GetScanResult: add response parameters Body.Data.Items.$.AttackLevel.
- Update API GetScanResult: add response parameters Body.Data.Items.$.RequestFrom.
- Update API GetScanResult: add response parameters Body.Data.Items.$.SensitiveLevel.


2025-03-20 Version: 1.1.1
- Update API ExportCipStats: add param ExportType.
- Update API ExportCipStats: add param ServiceCode.
- Update API ExportCipStats: add param Type.
- Update API GetCipStats: add param ServiceCode.
- Update API GetCipStats: add param Type.
- Update API GetCipStats: update response param.
- Update API GetUserBuyStatus: add param CommodityCode.
- Update API ListKeywordLibs: update response param.


2024-10-22 Version: 1.2.0
- Support API ExportOssCheckStat.
- Support API GetOssCheckStat.
- Update API DeleteKeyword: add param KeywordIdList.
- Update API GetBackupConfig: update response param.


2024-10-18 Version: 1.1.0
- Support API ExportOssCheckStat.
- Support API GetOssCheckStat.
- Update API GetBackupConfig: update response param.


2024-08-29 Version: 1.0.1
- Generated python 2022-09-26 for Green.

2024-08-19 Version: 1.0.0
- Support API AddImageLib.
- Support API AddKeywordLib.
- Support API AddKeywords.
- Support API AddKeywordsToLib.
- Support API CancelStockOssCheckTask.
- Support API CopyServiceConfig.
- Support API CreatStockOssCheckTask.
- Support API CreatePreCheck.
- Support API DeleteKeyword.
- Support API DeleteKeywordLib.
- Support API ExportCipStats.
- Support API ExportKeyword.
- Support API ExportResult.
- Support API ExportScanResult.
- Support API ExportTextScanResult.
- Support API GetBackupBucketsList.
- Support API GetBackupConfig.
- Support API GetBackupStatus.
- Support API GetBucketsList.
- Support API GetCipStats.
- Support API GetExecuteTime.
- Support API GetImageSceneLabelListConf.
- Support API GetJobNameList.
- Support API GetKeywordImportResult.
- Support API GetOssCheckStatus.
- Support API GetScanNum.
- Support API GetScanResult.
- Support API GetServiceConf.
- Support API GetServiceConfig.
- Support API GetServiceLabelConfig.
- Support API GetStockOssCheckTasksList.
- Support API GetTextScanResult.
- Support API GetUserBuyStatus.
- Support API ListImageLib.
- Support API ListKeywordLibs.
- Support API ListKeywords.
- Support API ListOssCheckResult.
- Support API ListServiceConfigs.
- Support API ModifyServiceInfo.
- Support API UpdateBackupConfig.
- Support API UpdateImageLib.
- Support API UpdateImageLibFreeInspection.
- Support API UpdateKeywordLib.
- Support API UpdateScanResultFeedback.
- Support API UpdateServiceConfig.


