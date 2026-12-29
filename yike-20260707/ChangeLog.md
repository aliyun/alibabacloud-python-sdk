2026-12-29 Version: 3.3.0
- Support API GetMontageJob.
- Support API SubmitMontageJob.
- Update API BatchGetMedias: add request parameters IsPublicAsset.
- Update API BatchGetMedias: add request parameters ProjectId.
- Update API BatchGetMedias: add request parameters ReferenceIds.
- Update API BatchGetMedias: add response parameters Body.MediaInfos.$.MediaBasicInfo.ReferenceId.
- Update API CreateUploadMedia: add request parameters BizConfig.
- Update API GetAIAppJob: add response parameters Body.AIAppJob.ExecutionScope.
- Update API GetAIAppJob: add response parameters Body.AIAppJob.NodeRuns.
- Update API GetAIAppJob: add response parameters Body.AIAppJob.RunId.
- Update API GetImageGenerationJob: add response parameters Body.ImageGenerationJob.ExtendData.
- Update API GetMedia: add request parameters IsPublicAsset.
- Update API GetMedia: add request parameters ProjectId.
- Update API GetMedia: add request parameters ReferenceId.
- Update API GetMedia: add response parameters Body.MediaInfo.MediaBasicInfo.ReferenceId.
- Update API GetVideoGenerationJob: add response parameters Body.VideoGenerationJob.ExtendData.
- Update API ImportMedia: add request parameters ReferenceId.
- Update API SearchMedia: add request parameters IsPublicAsset.
- Update API SubmitAIAppJob: add response parameters Body.HistoryPending.
- Update API SubmitAIAppJob: add response parameters Body.RunId.


2026-12-16 Version: 3.2.0
- Support API GetStoryboard.
- Support API SubmitStoryboardCompose.
- Support API SubmitStoryboardMaterialGenerate.
- Support API SubmitStoryboardShotGenerate.
- Support API UpdateStoryboardMaterial.
- Support API UpdateStoryboardShot.


2026-12-16 Version: 3.1.0
- Support API GetVideoEnhanceJob.
- Support API SubmitVideoEnhanceJob.
- Update API SubmitVideoGenerationJob: add request parameters MediaProcessing.


2026-12-03 Version: 3.0.0
- Support API CreateStoryboard.
- Support API GetStoryboardTaskStatus.
- Support API GetVideoRemakeRenderJob.
- Support API SubmitStoryboardScriptGenerate.
- Support API SubmitVideoRemakeRenderJob.
- Delete API GetRemakeScriptJob.
- Delete API GetVideoRemakeJob.
- Delete API GetVideoRenderJob.
- Delete API SubmitRemakeScriptJob.
- Delete API SubmitVideoRemakeJob.
- Delete API SubmitVideoRenderJob.
- Update API GetAIAppJob: add response parameters Body.AIAppJob.Usage.
- Update API SubmitAIAppJob: add request parameters AppVersion.


2026-11-25 Version: 2.9.0
- Generated python 2026-07-07 for Yike.

2026-11-18 Version: 2.8.1
- Generated python 2026-07-07 for Yike.

2026-11-18 Version: 2.8.0
- Support API CreateOssUpload.
- Support API CreateUploadMedia.
- Support API ListMediaFolders.


2026-11-18 Version: 2.7.3
- Generated python 2026-07-07 for Yike.

2026-11-16 Version: 2.7.2
- Generated python 2026-07-07 for Yike.

2026-11-16 Version: 2.8.0
- Support API AddProjectMembers.
- Support API BatchGetVideoCharacterReplaceJobs.
- Support API CreateProject.
- Support API CreateWorkspace.
- Support API DeleteProject.
- Support API GetProject.
- Support API GetVideoCharacterReplaceJob.
- Support API GetVideoRemakeJob.
- Support API ListProjects.
- Support API ListWorkspaces.
- Support API PrecheckVideoCharacterReplaceJob.
- Support API SubmitVideoCharacterReplaceJob.
- Support API SubmitVideoRemakeJob.
- Support API UpdateProject.
- Update API BatchGetMedias: add response parameters Body.MediaInfos.$.ProjectId.
- Update API CreateInfiniteCanvas: add request parameters ProjectId.
- Update API GetMedia: add response parameters Body.MediaInfo.ProjectId.
- Update API ImportMedia: add request parameters ProjectId.
- Update API SearchMedia: add request parameters ProjectId.


2026-11-09 Version: 2.7.0
- Support API GetVideoCreativeGenerationJob.
- Support API SubmitVideoCreativeGenerationJob.


2026-09-15 Version: 2.6.0
- Support API CancelGenerationJob.


2026-09-08 Version: 2.5.0
- Support API GetAgentJob.
- Support API SubmitAgentJob.


2026-09-07 Version: 2.4.0
- Support API GetVideoDetextJob.
- Support API SubmitVideoDetextJob.


2026-09-07 Version: 2.3.3
- Update API BatchGetMedias: add request parameters BizConfig.
- Update API BatchGetMedias: add request parameters ReturnDynamicMeta.
- Update API DeleteMedias: add request parameters BizConfig.
- Update API GetMedia: add request parameters BizConfig.
- Update API ImportMedia: add request parameters BizConfig.
- Update API ImportMedia: add request parameters YikeAssetConfig.
- Update API SearchMedia: add request parameters BizConfig.
- Update API UpdateMedia: add request parameters BizConfig.


2026-08-11 Version: 2.3.2
- Update API ListInfiniteCanvases: add request parameters ProductionId.
- Update API ListInfiniteCanvases: add request parameters WorkspaceId.


2026-08-10 Version: 2.3.1
- Generated python 2026-07-07 for Yike.

2026-08-10 Version: 2.3.0
- Support API CreateInfiniteCanvas.
- Support API DeleteInfiniteCanvas.
- Support API GenerateYikeLoginToken.
- Support API GetInfiniteCanvas.
- Support API ListInfiniteCanvases.
- Support API UpdateInfiniteCanvas.
- Update API SubmitVideoGenerationJob: add request parameters Output.


2026-07-30 Version: 2.1.0
- Support API GetRemakeScriptJob.
- Support API GetVideoRenderJob.
- Support API SubmitRemakeScriptJob.
- Support API SubmitVideoRenderJob.


2026-07-29 Version: 2.0.1
- Update API GetMediaComprehensionJob: add response parameters Body.Job.
- Update API SubmitMediaComprehensionJob: add request parameters Input.
- Update API SubmitMediaComprehensionJob: add request parameters JobType.


2026-07-29 Version: 2.0.0
- Support API GetYikeAccountCredit.
- Support API GetYikeJobCredit.
- Support API SubmitVideoTranslationJob.
- Update API ListAssetCategories: update response parameters Body.Total' type has changed.
- Update API ListAssetCategories: update response parameters Body.Total' format has changed.
- Update API SearchMedia: delete request parameters EntityId.
- Update API SearchMedia: delete request parameters SearchLibName.
- Update API SearchMedia: delete response parameters Body.MediaInfoList.$.CustomFields.
- Update API SearchMedia: delete response parameters Body.MediaInfoList.$.MediaDynamicInfo.DynamicMetaData.Type.
- Update API SearchMedia: delete response parameters Body.MediaInfoList.$.MediaDynamicInfo.MediaExtraInfo.


2026-07-22 Version: 1.2.0
- Support API CreateAssetCategory.
- Support API DeleteAssetCategory.
- Support API GetAssetCategory.
- Support API ListAssetCategories.
- Support API SearchMedia.
- Support API UpdateAssetCategory.
- Update API BatchGetMedias: add response parameters Body.MediaInfos.$.MediaBasicInfo.CategoryId.
- Update API BatchGetMedias: add response parameters Body.MediaInfos.$.MediaBasicInfo.CategoryName.
- Update API GetMedia: add response parameters Body.MediaInfo.MediaBasicInfo.CategoryId.
- Update API GetMedia: add response parameters Body.MediaInfo.MediaBasicInfo.CategoryName.
- Update API ImportMedia: add request parameters CategoryId.
- Update API UpdateMedia: add request parameters CategoryId.


2026-07-15 Version: 1.1.0
- Support API BatchGetMedias.
- Support API DeleteMedias.
- Support API GetImageGenerationJob.
- Support API GetMedia.
- Support API GetVideoGenerationJob.
- Support API ImportMedia.
- Support API SubmitImageGenerationJob.
- Support API SubmitVideoGenerationJob.
- Support API UpdateMedia.


2026-07-14 Version: 1.0.0
- Generated python 2026-07-07 for Yike.

