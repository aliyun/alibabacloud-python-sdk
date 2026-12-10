2026-12-10 Version: 5.4.5
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.ExperimentGroupName.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.ExperimentName.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.HangupConfig.
- Update API QueryAiVoiceAgentDetailNew: add response parameters Body.Data.AgentCallConfig.HangupConfig.


2026-09-24 Version: 5.4.3
- Update API PageQueryAgentListNew: add request parameters InboundConfigurableOnly.
- Update API PageQueryAgentListNew: add request parameters ServiceDirection.
- Update API PageQueryAgentListNew: add request parameters TemplateId.
- Update API PageQueryAgentListNew: add response parameters Body.Data.List.$.ServiceDirection.
- Update API PageQueryAgentListNew: add response parameters Body.Data.List.$.TemplateId.
- Update API PageQueryAgentListNew: add response parameters Body.Data.List.$.TemplateName.
- Update API QueryAiVoiceAgentDetailNew: add response parameters Body.Data.ServiceDirection.


2026-07-02 Version: 5.4.1
- Generated python 2019-10-15 for aiccs.

2026-06-18 Version: 5.4.0
- Support API GetAudioNoteUploadUrl.
- Support API SubmitAudioNote.
- Update API UpdateModelApplication: add request parameters DtmfSendMaxCount.
- Update API UpdateModelApplication: add request parameters DtmfSendWaitTimeout.
- Update API UpdateModelApplication: add request parameters EnableDtmfSend.
- Update API UpdateModelApplication: add request parameters MutePushMode.


2026-05-29 Version: 5.3.1
- Update API ListAvailableTts: add request parameters VoiceType.
- Update API ListAvailableTts: add response parameters Body.Data.$.VoiceType.


2026-05-28 Version: 5.3.0
- Support API AddModelApplication.
- Support API UpdateModelApplication.


2026-05-27 Version: 5.2.0
- Support API AddInboundNumber.
- Support API AddLargeModel.
- Support API TestLargeModel.
- Support API UpdateLargeModel.


2026-05-25 Version: 5.1.0
- Support API LlmFullDuplexCallOperate.
- Support API LlmSmartCallFullDuplex.


2026-05-18 Version: 5.0.0
- Update API PageQueryAgentListNew: update request parameters AgentId' type has changed.
- Update API PageQueryAgentListNew: update request parameters AgentId' format has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters AgentId' type has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters AgentId' format has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters BranchId' type has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters BranchId' format has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters VersionId' type has changed.
- Update API QueryAiVoiceAgentDetailNew: update request parameters VersionId' format has changed.
- Update API QueryAiVoiceAgentDetailNew: delete response parameters Body.Data.SummaryConfig.CallResultTagConfig.MappingTag.


2026-05-15 Version: 4.0.0
- Support API PageQueryAgentListNew.
- Support API QueryAiVoiceAgentDetailNew.
- Update API CreateAiCallTask: delete request parameters ApplicationName.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.BranchName.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.VersionName.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.VersionNo.


2026-02-04 Version: 3.4.2
- Update API CancelAiCallDetails: add request parameters EncryptionType.
- Update API CreateAiCallTask: add request parameters ApplicationCode.
- Update API CreateAiCallTask: add request parameters ApplicationName.
- Update API CreateAiCallTask: add request parameters LineEncoding.
- Update API CreateAiCallTask: add request parameters LinePhoneNum.
- Update API CreateAiCallTask: add request parameters PhoneType.
- Update API CreateAiCallTask: add request parameters Source.
- Update API ImportOneTaskPhoneNumber: add request parameters EncryptionType.
- Update API ImportTaskNumberDatas: add request parameters EncryptionType.
- Update API QueryAiCallDetailPage: add request parameters EncryptionType.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.BranchId.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.BranchVersionId.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.EncryptionType.
- Update API QueryAiCallTaskDetail: add response parameters Body.Data.ApplicationCode.
- Update API QueryAiCallTaskDetail: add response parameters Body.Data.ApplicationName.
- Update API QueryAiCallTaskDetail: add response parameters Body.Data.LineEncoding.
- Update API QueryAiCallTaskDetail: add response parameters Body.Data.LinePhoneNum.
- Update API QueryAiCallTaskDetail: add response parameters Body.Data.PhoneType.
- Update API QueryAiCallTaskPage: add request parameters ApplicationCode.
- Update API QueryAiCallTaskPage: add request parameters Source.
- Update API QueryAiCallTaskPage: add response parameters Body.Data.List.$.ApplicationCode.
- Update API QueryAiCallTaskPage: add response parameters Body.Data.List.$.ApplicationName.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.EncryptionType.
- Update API QueryConversationDetailInfoNew: add response parameters Body.Data.EncryptionType.
- Update API UpdateAiCallTask: add request parameters LineEncoding.
- Update API UpdateAiCallTask: add request parameters LinePhoneNum.
- Update API UpdateAiCallTask: add request parameters PhoneType.
- Update API UpdateAiCallTask: add request parameters Source.


2026-01-13 Version: 3.4.0
- Support API QueryInboundCallId.


2026-01-09 Version: 3.3.2
- Update API PageQueryAgentList: add response parameters Body.Data.List.$.WithActivePrompt.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.OutId.


2025-12-03 Version: 3.3.1
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.BackgroundEnabled.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.BackgroundSound.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.BackgroundVolume.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.MixingEnabled.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.MixingTemplate.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.VoiceCode.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentCallConfig.TtsConfig.VoiceType.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentModelConfig.RecordingFile.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentModelConfig.StartWordType.
- Update API QueryAiVoiceAgentDetail: add response parameters Body.Data.AiVoiceAgentModelConfig.PhoneTagConfig.$.PhoneTagSource.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.Variables.$.Source.


2025-11-05 Version: 3.3.0
- Support API ImportOneTaskPhoneNumber.
- Update API QueryAiCallDetailPage: add request parameters DetailIds.
- Update API UpdateAiCallTask: add request parameters TaskCps.


2025-10-29 Version: 3.2.0
- Support API PageQueryAgentList.
- Support API QueryAiVoiceAgentDetail.


2025-10-22 Version: 3.1.1
- Update API QueryAiCallDetailPage: add request parameters OutId.
- Update API QueryAiCallDetailPage: add response parameters Body.Data.List.$.Status.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.CallId.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.CallResult.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.CalledPhone.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.CallerPhone.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.Duration.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.FailedReason.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.HangupDirection.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.MajorIntent.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.OutId.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.ReleaseTime.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.StartCallTime.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.StatusCode.
- Update API QueryConversationDetailInfo: add response parameters Body.Data.StatusMsg.


2025-08-19 Version: 3.1.0
- Support API GetCallDialogContent.


2025-08-08 Version: 3.0.0
- Support API CancelAiCallDetails.
- Support API CreateAiCallTask.
- Support API ImportTaskNumberDatas.
- Support API ListAvailableTts.
- Support API LlmSmartCallEncrypt.
- Support API QueryAiCallDetailPage.
- Support API QueryAiCallTaskDetail.
- Support API QueryAiCallTaskPage.
- Support API QueryConversationDetailInfo.
- Support API StartAiCallTask.
- Support API StopAiCallTask.
- Support API UpdateAiCallTask.
- Update API LlmSmartCall: add request parameters BizParam.
- Update API LlmSmartCall: add request parameters CustomerLineCode.
- Update API LlmSmartCall: add request parameters Extension.
- Update API LlmSmartCall: add request parameters SessionTimeout.
- Update API LlmSmartCall: add request parameters TtsSpeed.
- Update API LlmSmartCall: add request parameters TtsVoiceCode.
- Update API LlmSmartCall: add request parameters TtsVolume.


2025-02-11 Version: 2.1.0
- Support API HangupOperate.


2024-12-20 Version: 2.0.0
- Support API LlmSmartCall.
- Delete API ListOuterOrderedNumbers.


2023-02-07 Version: 1.0.3
- Upgrade SDK.

2021-08-31 Version: 1.0.2
- AMP version.

2021-07-15 Version: 1.0.1
- Generated python 2019-10-15 for aiccs.

2021-05-18 Version: 1.0.0
- Publish multi language sdk.

