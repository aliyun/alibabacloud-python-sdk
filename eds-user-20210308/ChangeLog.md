2026-12-24 Version: 2.6.1
- Update API AuthorizeSase: add request parameters BusinessChannel.


2026-12-20 Version: 2.6.0
- Support API PrepareMcpAuthorization.


2026-12-07 Version: 2.5.0
- Support API BatchDeleteUserProperties.
- Support API BatchSetUserProperties.
- Support API CancelSaseTasks.
- Support API DescribeKeyContent.
- Support API DescribeUsersBasicInfo.
- Support API DescribeUsersBasicInfoByWyId.
- Support API FileImportUsers.
- Support API ListAdOfficeSites.
- Support API ModifyUserPasswordExpireDays.
- Support API OperateThirdAppSecrets.
- Support API SetUserProperties.
- Support API StopSync.
- Support API TransferUserResources.


2026-12-03 Version: 2.4.0
- Generated python 2021-03-08 for eds-user.

2026-11-11 Version: 2.3.0
- Generated python 2021-03-08 for eds-user.

2026-10-28 Version: 2.2.1
- Generated python 2021-03-08 for eds-user.

2026-09-07 Version: 2.2.0
- Support API GetAdUsersCount.
- Support API GetUsersCount.
- Update API DescribeGroups: add response parameters Body.Groups.$.DownloadNeedApproval.
- Update API DescribeGroups: add response parameters Body.Groups.$.UploadNeedApproval.


2026-06-26 Version: 2.1.1
- Update API CreateResourceGroup: add request parameters AgentType.
- Update API DescribeResourceGroups: add request parameters AgentType.
- Update API DescribeResourceGroups: add response parameters Body.ResourceGroup.$.AgentType.


2026-06-18 Version: 2.1.0
- Support API TransferResourcesIntoGroup.
- Support API TransferResourcesOutofGroup.


2026-05-11 Version: 2.0.4
- Update API CreateResourceGroup: add request parameters ResourceClassification.
- Update API DescribeResourceGroups: add request parameters ResourceClassification.


2026-05-03 Version: 2.0.3
- Update API DescribeUser: add response parameters Body.User.NickName.


2026-03-19 Version: 2.0.1
- Update API CreateResourceGroup: add request parameters EnableAliyunResourceGroup.


2026-03-16 Version: 2.0.0
- Update API BatchSetDesktopManager: add request parameters BusinessChannel.
- Update API ChangeUserPassword: add request parameters BusinessChannel.
- Update API CheckUsedProperty: add request parameters BusinessChannel.
- Update API CheckUsedPropertyValue: add request parameters BusinessChannel.
- Update API CreateGroup: add request parameters BusinessChannel.
- Update API CreateOrg: add request parameters BusinessChannel.
- Update API CreateProperty: add request parameters BusinessChannel.
- Update API CreateResourceGroup: add request parameters BusinessChannel.
- Update API CreateUsers: add request parameters BusinessChannel.
- Update API DeleteResourceGroup: add request parameters BusinessChannel.
- Update API DeleteUserPropertyValue: add request parameters BusinessChannel.
- Update API DescribeGroupUser: add request parameters BusinessChannel.
- Update API DescribeGroups: add request parameters BusinessChannel.
- Update API DescribeMfaDevices: add request parameters BusinessChannel.
- Update API DescribeOrgByLayer: add request parameters BusinessChannel.
- Update API DescribeOrgs: add request parameters BusinessChannel.
- Update API DescribeResourceGroups: add request parameters AliyunResourceGroupIds.
- Update API DescribeResourceGroups: add request parameters BusinessChannel.
- Update API DescribeResourceGroups: add response parameters Body.ResourceGroup.$.AliyunResourceGroupId.
- Update API DescribeUsers: add request parameters BusinessChannel.
- Update API DescribeUsers: add request parameters FilterMap.
- Update API FilterUsers: add request parameters BusinessChannel.
- Update API FilterUsers: add request parameters FilterMap.
- Update API FilterUsers: add request parameters IncludeEndUserIds.
- Update API InitTenantAlias: add request parameters BusinessChannel.
- Update API InitTenantAlias: add request The number of query or body parameters has changed from zero to many.
- Update API ListProperty: add request parameters BusinessChannel.
- Update API ListProperty: add request The number of query or body parameters has changed from zero to many.
- Update API ListPropertyValue: add request parameters BusinessChannel.
- Update API LockMfaDevice: add request parameters BusinessChannel.
- Update API LockUsers: add request parameters BusinessChannel.
- Update API ModifyGroup: add request parameters BusinessChannel.
- Update API ModifyOrg: add request parameters BusinessChannel.
- Update API ModifyUser: add request parameters BusinessChannel.
- Update API MoveOrg: add request parameters BusinessChannel.
- Update API MoveUserOrg: add request parameters BusinessChannel.
- Update API QuerySyncStatusByAliUid: add request parameters BusinessChannel.
- Update API QuerySyncStatusByAliUid: add request The number of query or body parameters has changed from zero to many.
- Update API RemoveGroup: add request parameters BusinessChannel.
- Update API RemoveMfaDevice: add request parameters BusinessChannel.
- Update API RemoveOrg: add request parameters BusinessChannel.
- Update API RemoveProperty: add request parameters BusinessChannel.
- Update API RemoveUsers: add request parameters BusinessChannel.
- Update API ResetUserPassword: add request parameters BusinessChannel.
- Update API SetUserPropertyValue: add request parameters BusinessChannel.
- Update API UnlockMfaDevice: add request parameters BusinessChannel.
- Update API UnlockUsers: add request parameters BusinessChannel.
- Update API UpdateProperty: add request parameters BusinessChannel.
- Update API UserBatchJoinGroup: add request parameters BusinessChannel.
- Update API UserBatchQuitGroup: add request parameters BusinessChannel.


2025-11-27 Version: 1.6.5
- Update API CreateUsers: add request parameters Users.$.GroupIdList.
- Update API DescribeGroups: add request parameters IdpId.
- Update API DescribeUsers: add response parameters Body.Users.$.PasswordExpireDays.
- Update API DescribeUsers: add response parameters Body.Users.$.PasswordExpireRestDays.
- Update API FilterUsers: add response parameters Body.Users.$.Groups.


2025-08-25 Version: 1.6.3
- Update API DescribeMfaDevices: add request parameters Filter.
- Update API DescribeMfaDevices: add response parameters Body.MfaDevices.$.AdUser.


2025-08-12 Version: 1.6.2
- Update API DescribeOrgs: add request parameters ShowExtras.
- Update API DescribeOrgs: add response parameters Body.Orgs.$.OrgNamePath.


2025-07-30 Version: 1.6.1
- Update API CreateGroup: add request parameters Description.
- Update API DescribeGroupUser: add request parameters Filter.
- Update API DescribeGroupUser: add request parameters MaxResults.
- Update API DescribeGroupUser: add request parameters NextToken.
- Update API DescribeGroupUser: add response parameters Body.NextToken.
- Update API DescribeGroupUser: add response parameters Body.Users.$.Remark.
- Update API DescribeGroups: add request parameters PageNumber.
- Update API DescribeGroups: add request parameters PageSize.
- Update API DescribeGroups: add request parameters TransferFileNeedApproval.
- Update API DescribeGroups: add response parameters Body.Count.
- Update API DescribeGroups: add response parameters Body.Groups.$.AuthedResources.
- Update API DescribeGroups: add response parameters Body.Groups.$.CreateTime.
- Update API DescribeGroups: add response parameters Body.Groups.$.Description.
- Update API DescribeGroups: add response parameters Body.Groups.$.TransferFileNeedApproval.
- Update API DescribeGroups: add response parameters Body.Groups.$.UserCount.
- Update API DescribeUsers: add request parameters ExcludeGroupId.
- Update API DescribeUsers: add response parameters Body.Users.$.EnableAdminAccess.
- Update API ModifyGroup: add request parameters Description.
- Update API RemoveGroup: add request parameters GroupIds.


2025-07-02 Version: 1.6.0
- Support API CreateGroup.
- Support API DescribeGroupUser.
- Support API DescribeGroups.
- Support API ModifyGroup.
- Support API MoveUserOrg.
- Support API RemoveGroup.
- Support API UserBatchJoinGroup.
- Support API UserBatchQuitGroup.


2025-06-07 Version: 1.5.2
- Update API DescribeUsers: add request parameters Status.
- Update API DescribeUsers: add response parameters Body.Users.$.Orgs.$.OrgNamePath.
- Update API FilterUsers: add response parameters Body.Users.$.OrgList.$.OrgNamePath.


2025-05-22 Version: 1.5.1
- Update API DescribeResourceGroups: add response parameters Body.ResourceGroup.$.AppRules.
- Update API DescribeResourceGroups: add response parameters Body.ResourceGroup.$.Timers.$.BindStatus.
- Update API DescribeResourceGroups: add response parameters Body.ResourceGroup.$.Timers.$.TimerStatus.


2025-04-27 Version: 1.5.0
- Support API CreateResourceGroup.
- Support API DeleteResourceGroup.
- Support API DescribeResourceGroups.


2025-04-25 Version: 1.4.1
- Update API CreateUsers: add response parameters Body.AllSucceed.


2025-04-23 Version: 1.4.0
- Support API CreateOrg.
- Support API DescribeOrgByLayer.
- Support API InitTenantAlias.
- Support API ModifyOrg.
- Support API MoveOrg.
- Support API RemoveOrg.


2025-03-25 Version: 1.3.3
- Update API DescribeUsers: add param FilterWithAssignedResource.
- Update API DescribeUsers: add param IsQueryAllSubOrgs.
- Update API DescribeUsers: update response param.
- Update API FilterUsers: add param IncludeOrgInfo.
- Update API FilterUsers: add param IncludeSupportIdps.
- Update API FilterUsers: update response param.


2024-12-11 Version: 1.3.2
- Update API CreateUsers: update param Users.
- Update API FilterUsers: add param IsQueryAllSubOrgs.


2024-11-07 Version: 1.3.1
- Generated python 2021-03-08 for eds-user.

2024-11-06 Version: 1.3.0
- Support API ChangeUserPassword.
- Update API LockUsers: add param LogoutSession.


2024-09-24 Version: 1.2.0
- Support API BatchSetDesktopManager.
- Support API DescribeOrgs.
- Update API CreateUsers: add param IsLocalAdmin.
- Update API CreateUsers: add param PasswordExpireDays.
- Update API DescribeUsers: add param FilterWithAssignedResources.
- Update API DescribeUsers: add param ShowExtras.
- Update API DescribeUsers: update param BizType.
- Update API DescribeUsers: update param SolutionId.
- Update API DescribeUsers: update response param.
- Update API FilterUsers: add param Status.
- Update API FilterUsers: update response param.


2024-01-16 Version: 1.1.1
- Generated python 2021-03-08 for eds-user.

2023-09-25 Version: 1.1.0
- Generated python 2021-03-08 for eds-user.

2023-08-31 Version: 1.0.2
- Generated python 2021-03-08 for eds-user.

2023-08-22 Version: 1.0.1
- Generated python 2021-03-08 for eds-user.

2023-05-17 Version: 1.0.0
- Org.

