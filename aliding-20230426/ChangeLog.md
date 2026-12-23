2026-12-23 Version: 2.62.0
- Support API QueryUserMinutesPermission.


2026-12-22 Version: 2.61.0
- Support API GetDwsEventSubscription.
- Support API ListDwsEventSubscriptions.
- Support API SubscribeDwsEvent.
- Support API UnsubscribeDwsEvent.


2026-12-03 Version: 2.60.0
- Support API InvokeDesktopService.
- Update API InvokeSkill: add request parameters Agent-Identity-Token.
- Update API InvokeSkill: add request parameters Agent-Proof-Token.


2026-11-25 Version: 2.59.0
- Support API AddRobotToScenegroup.


2026-10-08 Version: 2.58.0
- Support API InvokePage.
- Support API ListUserAuthorizedResources.
- Update API InvokeAssistant: add request parameters body.messages.$.content.extensions.
- Update API InvokeAssistant: add request parameters body.messages.$.content.metadata.
- Update API InvokeAssistant: add request parameters body.messages.$.content.parts.


2026-09-21 Version: 2.57.0
- Support API InvokeContainer.
- Update API InvokeAssistant: add response parameters Body.messages.$.content.a2uiMessages.


2026-08-07 Version: 2.57.0
- Support API GenerateAuthCode.
- Support API GetUserDocumentPermission.


2026-07-16 Version: 2.56.0
- Support API EnableSceneGroupTemplate.


2026-07-06 Version: 2.55.0
- Support API SignOutOrgAccount.


2026-07-03 Version: 2.54.1
- Generated python 2023-04-26 for aliding.

2026-06-30 Version: 2.54.0
- Support API DisableSceneGroupTemplate.


2026-06-04 Version: 2.53.2
- Generated python 2023-04-26 for aliding.

2026-06-04 Version: 2.53.1
- Generated python 2023-04-26 for aliding.

2026-06-02 Version: 2.53.0
- Support API MeetingFlashMinutesText.


2026-05-27 Version: 2.52.0
- Support API BatchGetUserIdByOpenDingtalkId.


2026-05-22 Version: 2.51.3
- Generated python 2023-04-26 for aliding.

2026-05-15 Version: 2.51.1
- Generated python 2023-04-26 for aliding.

2026-05-15 Version: 2.51.0
- Support API MeetingFlashMinutes.
- Support API MuteAll.
- Support API MuteMembers.
- Update API InvokeAssistant: add response parameters Body.messages.$.content.aguiContent.


2026-04-15 Version: 2.50.0
- Support API BatchQueryGroupMember.
- Support API GetScencegroupFileDownloadurl.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.AiAgentSummarySetting.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.MoziConfOpenRecordSetting.RestrictShareMinutesSummaryOnly.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.MoziConfVirtualExtraSetting.HiddenOwnerNick.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.MoziConfVirtualExtraSetting.MinutesSummaryDiyTemplateVersion.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.MoziConfVirtualExtraSetting.MinutesSummaryTemplateId.
- Update API CreateScheduleConference: add request parameters ScheduleConfSettingModel.MoziConfVirtualExtraSetting.MinutesSummaryTemplateType.
- Update API CreateScheduleConference: add response parameters Body.vendorRequestId.
- Update API CreateScheduleConference: add response parameters Body.vendorType.


2026-04-14 Version: 2.49.0
- Support API GetScenegroup.


2026-03-17 Version: 2.48.3
- Update API CreateMessage: add request parameters body.sourceIdOfAssistantId.
- Update API CreateMessage: add request parameters body.sourceTypeOfAssistantId.
- Update API CreateRun: add request parameters body.sourceIdOfAssistantId.
- Update API CreateRun: add request parameters body.sourceTypeOfAssistantId.
- Update API CreateRun: add response parameters Body.messages.$.contentStruct.parts.$.infoPart.
- Update API CreateThread: add request parameters body.sourceIdOfAssistantId.
- Update API CreateThread: add request parameters body.sourceTypeOfAssistantId.
- Update API GetAssistantCapability: add request parameters aiLogContextJson.
- Update API GetAssistantCapability: add response parameters Body.thread.
- Update API InvokeAssistant: add request parameters aiLogContextJson.
- Update API InvokeAssistant: add request parameters body.allowStructViewContent.
- Update API InvokeAssistant: add request parameters body.sourceIdOfAssistantId.
- Update API InvokeAssistant: add request parameters body.sourceTypeOfAssistantId.
- Update API InvokeAssistant: add response parameters Body.messages.$.contentStruct.
- Update API InvokeAssistant: add response parameters Body.messages.$.id.


2026-03-02 Version: 2.48.2
- Update API CreateRun: add response parameters Body.thread.
- Update API InvokeAssistant: add response parameters Body.sessionStatus.


2026-02-26 Version: 2.48.1
- Update API InvokeAssistant: add request parameters alidingSsoTicket.
- Update API InvokeSkill: add request parameters AccountContext.alidingSsoTicket.


2026-02-06 Version: 2.48.0
- Support API GetSkillDetail.
- Support API GetSkills.
- Update API AuthorizeSkill: add request parameters SourceIdOfAssistantId.


2026-01-22 Version: 2.47.2
- Generated python 2023-04-26 for aliding.

2026-01-21 Version: 2.47.1
- Update API CreateEvent: add response parameters Body.encryptedId.
- Update API GetDingtalkMeetingMemberEvent: add response parameters Body.data.$.confModule.


2026-01-06 Version: 2.47.0
- Support API GetDingtalkMeetingInfo.
- Support API GetDingtalkMeetingList.
- Support API GetDingtalkMeetingMemberEvent.
- Support API GetDingtalkMeetingMemberList.
- Support API GetDingtalkMeetingMetricData.
- Support API GetDingtalkProjectionInfo.
- Support API GetDingtalkProjectionList.
- Support API QueryRobotUnsubscription.


2025-12-23 Version: 2.46.2
- Update API CreateThread: add request parameters body.clientEnum.
- Update API InvokeAssistant: add request parameters body.clientEnum.
- Update API PatchEvent: add request parameters categories.
- Update API PatchEvent: add request parameters freeBusyStatus.
- Update API PatchEvent: add request parameters onlineMeetingInfo.
- Update API PatchEvent: add request parameters richTextDescription.
- Update API PatchEvent: add request parameters uiConfigs.
- Update API PatchEvent: add response parameters Body.cardInstances.
- Update API PatchEvent: add response parameters Body.categories.
- Update API PatchEvent: add response parameters Body.freeBusyStatus.
- Update API PatchEvent: add response parameters Body.onlineMeetingInfo.
- Update API PatchEvent: add response parameters Body.richTextDescription.
- Update API PatchEvent: add response parameters Body.uiConfigs.


2025-12-04 Version: 2.46.1
- Update API CreateMessage: add request parameters body.extLoginUser.
- Update API CreateRun: add request parameters body.extLoginUser.
- Update API CreateThread: add request parameters body.extLoginUser.
- Update API GetAssistantCapability: add request parameters body.extLoginUser.
- Update API InvokeAssistant: add request parameters body.extLoginUser.
- Update API ListMessage: add request parameters body.extLoginUser.
- Update API RetrieveRun: add request parameters body.extLoginUser.


2025-11-20 Version: 2.46.0
- Support API CopyDentryByNodeId.


2025-11-20 Version: 2.45.2
- Generated python 2023-04-26 for aliding.

2025-11-20 Version: 2.45.1
- Update API InvokeSkill: add request parameters sourceIdOfAssistantId.
- Update API InvokeSkill: add request parameters AccountContext.ssoTicket.


2025-10-14 Version: 2.45.0
- Support API DocBlocksDelete.
- Support API DocBlocksModify.


2025-10-14 Version: 2.44.4
- Generated python 2023-04-26 for aliding.

2025-08-20 Version: 2.44.3
- Update API GetOrgLiveList: add response parameters Body.result.NewLive.LiveList.$.AnchorUnionIdInAlibaba.
- Update API GetOrgLiveList: add response parameters Body.result.UpdateLive.LiveList.$.AnchorUnionIdInAlibaba.


2025-08-15 Version: 2.44.2
- Generated python 2023-04-26 for aliding.

2025-08-06 Version: 2.44.1
- Generated python 2023-04-26 for aliding.

2025-08-06 Version: 2.44.0
- Support API GetCardTemplate.
- Update API CreateTodoTask: add request parameters remindNotifyConfigs.
- Update API CreateTodoTask: add request parameters reminderTimeStamp.
- Update API CreateTodoTask: add request parameters notifyConfigs.sendAssistantChat.
- Update API CreateTodoTask: add request parameters notifyConfigs.sendTodoApn.


2025-07-16 Version: 2.43.0
- Support API ChangeDingTalkId.


2025-07-10 Version: 2.42.0
- Support API CreateAlidingAssistant.
- Support API DeleteAlidingAssistant.
- Support API GetAlidingAssistantInfo.
- Support API UpdateAlidingAssistant.


2025-07-09 Version: 2.41.1
- Generated python 2023-04-26 for aliding.

2025-07-02 Version: 2.41.0
- Support API InsertDropDownList.
- Update API CreateReport: add response parameters Body.result.
- Update API SaveContent: add response parameters Body.result.


2025-06-19 Version: 2.40.1
- Update API CreateRun: add request parameters body.allowStructViewContent.
- Update API CreateRun: add response parameters Body.messages.$.contentStruct.


2025-06-10 Version: 2.40.0
- Support API UpdateConvExtension.


2025-06-05 Version: 2.39.0
- Support API AuthorizeSkill.
- Support API ListSkill.
- Update API InvokeSkill: add request parameters Stream.
- Update API InvokeSkill: add response parameters Body.Data.
- Update API InvokeSkill: add response parameters Body.ErrorCode.
- Update API InvokeSkill: add response parameters Body.ErrorMsg.
- Update API InvokeSkill: add response parameters Body.Finished.
- Update API InvokeSkill: add response parameters Body.Metadata.
- Update API InvokeSkill: add response parameters Body.Success.


2025-06-03 Version: 2.38.1
- Update API CreateMessage: add request parameters body.messages.
- Update API CreateMessage: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API CreateMessage: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API CreateMessage: add response parameters Body.messages.
- Update API CreateRun: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API CreateRun: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API CreateRun: add response parameters Body.messages.
- Update API CreateRun: add response parameters Body.run.
- Update API CreateThread: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API CreateThread: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API CreateThread: add response parameters Body.thread.
- Update API GetAssistantCapability: add request parameters body.messages.
- Update API GetAssistantCapability: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API GetAssistantCapability: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API InvokeAssistant: add request parameters body.messages.
- Update API InvokeAssistant: add request parameters body.originalAssistantId.
- Update API InvokeAssistant: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API InvokeAssistant: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API InvokeAssistant: add response parameters Body.messages.
- Update API ListMessage: add request parameters body.originalAssistantId.
- Update API ListMessage: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API ListMessage: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API ListMessage: add response parameters Body.messages.
- Update API RetrieveRun: add request parameters body.sourceIdOfOriginalAssistantId.
- Update API RetrieveRun: add request parameters body.sourceTypeOfOriginalAssistantId.
- Update API RetrieveRun: add response parameters Body.run.


2025-05-20 Version: 2.38.0
- Support API InsertContentWithOptions.
- Support API QueryDentriesInfo.


2025-05-14 Version: 2.37.0
- Support API AddMultiDimTable.
- Support API CreateMultiDimTableField.
- Support API DeleteMultiDimTableField.
- Support API DeleteMultiDimTableRecords.
- Support API DocBlocksQuery.
- Support API InsertMultiDimTableRecord.
- Support API UpdateMultiDimTable.
- Support API UpdateMultiDimTableField.
- Support API UpdateMultiDimTableRecords.


2025-04-28 Version: 2.36.1
- Update API CreateRun: add response parameters Body.data.
- Update API GetRange: add response parameters Body.hyperlinks.


2025-04-22 Version: 2.36.0
- Support API SwitchMainOrg.


2025-04-16 Version: 2.35.0
- Support API AddFolder.
- Support API AddPermission.
- Support API DeleteDentry.
- Support API DeletePermission.
- Support API DocUpdateContent.
- Support API ListPermissions.
- Support API UpdatePermission.


2025-04-11 Version: 2.34.0
- Support API GetAssistantCapability.


2025-04-02 Version: 2.33.1
- Update API CreateWorkspaceDoc: add response parameters Body.dentryUuid.
- Update API CreateWorkspaceDoc: add response parameters Body.vendorRequestId.
- Update API CreateWorkspaceDoc: add response parameters Body.vendorType.


2025-02-28 Version: 2.33.0
- Support API CreateMessage.
- Support API CreateRun.
- Support API CreateThread.
- Support API ListMessage.
- Support API RetrieveRun.


2025-02-28 Version: 2.32.0
- Support API CreateMessage.
- Support API CreateRun.
- Support API CreateThread.
- Support API ListMessage.
- Support API RetrieveRun.


2025-02-20 Version: 2.31.0
- Support API InvokeAssistant.
- Support API InvokeSkill.
- Support API SubscribeEvent.
- Support API UnsubscribeEvent.
- Update API CreateTodoTask: add param actionList.


2025-02-13 Version: 2.30.0
- Support API InvokeAssistant.
- Support API InvokeSkill.


2025-01-07 Version: 2.29.1
- Update API GetOrgOrWebOpenDocContentTaskId: add param ScopeType.


2024-12-24 Version: 2.29.0
- Support API GetOrgOrWebOpenDocContentTaskId.
- Support API QueryConferenceInfoByRoomCode.
- Update API CreateScheduleConference: add param ScheduleConfSettingModel.
- Update API GetOrgLiveList: update response param.
- Update API UpdateScheduleConfSettings: update param ScheduleConfSettingModel.


2024-12-03 Version: 2.28.1
- Update API CreatePersonalTodoTask: add param ReminderTimeStamp.


2024-11-19 Version: 2.28.0
- Support API CopyDentry.
- Support API GetDeptNo.
- Support API GetOrgLiveList.
- Support API SetConferenceHosts.
- Update API GetUser: update response param.
- Update API QueryMeetingRoom: update response param.


2024-11-11 Version: 2.27.0
- Support API CreateTicket.


2024-11-07 Version: 2.26.2
- Update API QueryGroupLiveInfo: update response param.


2024-10-23 Version: 2.26.1
- Update API QueryGroupLiveInfo: update param AccountContext.
- Update API QueryGroupLiveInfo: update param AnchorUnionId.
- Update API QueryGroupLiveInfo: update param AnchorUnionId.
- Update API QueryGroupLiveInfo: update param LiveUuid.
- Update API QueryGroupLiveInfo: update param LiveUuid.
- Update API QueryGroupLiveInfo: update param TenantContext.
- Update API QueryGroupLiveInfo: update response param.


2024-10-18 Version: 2.26.0
- Support API AddTicketMemo.
- Support API AssignTicket.
- Support API FinishTicket.
- Support API GetGroupLiveList.
- Support API GetMultiDimTableAllFields.
- Support API GetMultiDimTableAllSheets.
- Support API GetMultiDimTableRecord.
- Support API GetMultiDimTableSheet.
- Support API GetTicket.
- Support API ListMultiDimTableRecords.
- Support API ListTicketOperateRecord.
- Support API QueryGroupLiveInfo.
- Support API RespondEvent.
- Support API TransferTicket.


2024-09-18 Version: 2.25.0
- Support API AddRecordPermission.
- Support API GetTodoTask.
- Support API GetUserIdByOrgIdAndStaffId.
- Support API ListTemplate.
- Support API QueryRecordMinutesUrl.


2024-09-13 Version: 2.24.0
- Support API AddRecordPermission.
- Support API GetUserIdByOrgIdAndStaffId.
- Support API ListTemplate.
- Support API QueryRecordMinutesUrl.


2024-09-05 Version: 2.23.0
- Support API GetSheetContentJobId.
- Support API GetUserId.
- Update API CreateEvent: add param CardInstances.
- Update API PatchEvent: add param CardInstances.


2024-08-08 Version: 2.22.0
- Support API CommitFile.
- Support API GetFileUploadInfo.
- Support API GetMultipartFileUploadInfos.
- Support API GetSchedule.
- Support API InitMultipartFileUpload.
- Update API GetDocContentTakId: add param GenerateCp.
- Update API InviteUsers: update param phoneInviteeList.
- Update API InviteUsers: update response param.


2024-07-24 Version: 2.21.4
- Generated python 2023-04-26 for aliding.

2024-07-22 Version: 2.21.3
- Generated python 2023-04-26 for aliding.

2024-07-19 Version: 2.21.2
- Generated python 2023-04-26 for aliding.

2024-07-18 Version: 2.21.1
- Generated python 2023-04-26 for aliding.

2024-07-18 Version: 2.21.0
- Support API CheckAlibabaStaff.
- Support API UpdateVideoConferenceSetting.


2024-06-20 Version: 2.20.0
- Support API QueryMinutes.
- Support API StartMinutes.
- Support API StopMinutes.


2024-06-18 Version: 2.19.0
- Support API CloseVideoConference.
- Support API QueryMinutesSummary.
- Support API QueryMinutesText.


2024-05-29 Version: 2.18.0
- Support API QueryReportDetail.
- Update API UpdateScheduleConfSettings: update param ScheduleConfSettingModel.


2024-05-20 Version: 2.17.1
- Update API CreateSubscribedCalendar: update param SubscribeScope.


2024-05-15 Version: 2.17.0
- Support API QueryScheduleConferenceInfo.


2024-05-15 Version: 2.16.0
- Support API AddDriveSpace.
- Support API CreateDingtalkPersonalTodoTask.
- Support API DeleteDriveSpace.
- Support API ListDriveSpaces.
- Update API CreateEvent: update param Reminders.
- Update API PatchEvent: update param Reminders.


2024-05-10 Version: 2.15.0
- Support API GetDocContentTakId.


2024-05-08 Version: 2.14.1
- Update API SyncDingType: add param IsDimission.


2024-04-25 Version: 2.14.0
- Support API GetUserLatestPlan.
- Support API SyncDingType.


2024-04-24 Version: 2.13.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API CreateEvent: add param RichTextDescription.
- Update API CreateEvent: update response param.
- Update API CreatePersonalTodoTask: update param AccountContext.
- Update API GetDocContent: add param userToken.
- Update API GetDocContent: update param AccountContext.
- Update API InviteUsers: add param phoneInviteeList.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.
- Update API StartInstance: add param ProcessData.


2024-03-11 Version: 2.12.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API CreateEvent: add param RichTextDescription.
- Update API CreateEvent: update response param.
- Update API CreatePersonalTodoTask: update param AccountContext.
- Update API GetDocContent: add param userToken.
- Update API GetDocContent: update param AccountContext.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-03-07 Version: 2.11.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API CreateEvent: add param RichTextDescription.
- Update API CreateEvent: update response param.
- Update API GetDocContent: add param userToken.
- Update API GetDocContent: update param AccountContext.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-03-01 Version: 2.10.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API CreateEvent: add param RichTextDescription.
- Update API CreateEvent: update response param.
- Update API GetDocContent: add param userToken.
- Update API GetDocContent: update param AccountContext.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-02-27 Version: 2.9.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-02-26 Version: 2.8.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-02-26 Version: 2.7.0
- Support API CheckUserIsGroupMember.
- Support API ExpandGroupCapacity.
- Support API GetConversaionSpace.
- Support API GetFileDownloadInfo.
- Support API GetInnerGroupMembers.
- Support API GetNewestInnerGroups.
- Support API GetRelatedWorkspaces.
- Support API ListDentries.
- Support API SearchInnerGroups.
- Support API UpdateScheduleConfSettings.
- Update API QueryScheduleConference: add param scheduleConferenceId.
- Update API QueryScheduleConference: update param AccountContext.


2024-02-05 Version: 2.6.0
- Support API CreateSearchDome.
- Support API CreateSearchKeyword.
- Support API GetDocContent.
- Support API GetLiveReplayUrl.


2024-01-23 Version: 2.5.0
- Generated python 2023-04-26 for aliding.

2024-01-17 Version: 2.4.2
- Generated python 2023-04-26 for aliding.

2024-01-17 Version: 2.4.1
- Generated python 2023-04-26 for aliding.

2024-01-17 Version: 2.4.0
- Generated python 2023-04-26 for aliding.

2024-01-16 Version: 2.3.6
- Generated python 2023-04-26 for aliding.

2024-01-10 Version: 2.3.5
- Generated python 2023-04-26 for aliding.

2023-12-27 Version: 2.3.4
- Generated python 2023-04-26 for aliding.

2023-12-25 Version: 2.3.3
- Generated python 2023-04-26 for aliding.

2023-12-21 Version: 2.3.2
- Generated python 2023-04-26 for aliding.

2023-12-21 Version: 2.3.1
- Generated python 2023-04-26 for aliding.

2023-12-14 Version: 2.3.0
- Generated python 2023-04-26 for aliding.

2023-11-08 Version: 2.2.0
- Generated python 2023-04-26 for aliding.

2023-10-23 Version: 2.1.1
- Generated python 2023-04-26 for aliding.

2023-10-11 Version: 2.1.0
- Generated python 2023-04-26 for aliding.

2023-10-11 Version: 2.0.0
- Generated python 2023-04-26 for aliding.

2023-09-14 Version: 1.4.1
- Generated python 2023-04-26 for aliding.

2023-09-06 Version: 1.4.0
- Generated python 2023-04-26 for aliding.

2023-08-28 Version: 1.3.0
- Generated python 2023-04-26 for aliding.

2023-08-22 Version: 1.2.0
- Generated python 2023-04-26 for aliding.

2023-08-10 Version: 1.1.0
- Generated python 2023-04-26 for aliding.

2023-07-24 Version: 1.0.0
- Generated python 2023-04-26 for aliding.

