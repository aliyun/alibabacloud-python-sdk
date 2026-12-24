2026-12-24 Version: 3.6.2
- Update API SetLoginConfig: add request parameters HideOrgIdPage.


2026-12-21 Version: 3.6.1
- Update API CreateUserInvitationCode: add request parameters AdDomain.
- Update API CreateUserInvitationCode: add request parameters UserType.
- Update API CreateUserInvitationCode: add response parameters Body.Data.$.AdDomain.
- Update API CreateUserInvitationCode: add response parameters Body.Data.$.UserType.
- Update API ListUserInvitationCodes: add request parameters AdDomain.
- Update API ListUserInvitationCodes: add request parameters UserType.
- Update API ListUserInvitationCodes: add response parameters Body.Data.$.AdDomain.
- Update API ListUserInvitationCodes: add response parameters Body.Data.$.UserType.


2026-12-16 Version: 3.6.0
- Support API ModifyP2pDesktopEgressMode.


2026-12-14 Version: 3.5.0
- Support API ListUserInvitationCodes.


2026-12-07 Version: 3.4.0
- Support API AutoUpgradeInOneGroup.
- Support API BatchAddRgToSdn.
- Support API BatchUnbindDevices.
- Support API CheckCustomDomainCnameBind.
- Support API CheckSdnInEffect.
- Support API CheckTenantCustomDomain.
- Support API DeleteCustomProxyServer.
- Support API DeleteEnvTestReport.
- Support API DeleteInvitationCode.
- Support API DownloadBindDevicesTemplate.
- Support API GetOfficeSiteBindAdmin.
- Support API GetOrCreateAgwBindToken.
- Support API GetRightsDashboard.
- Support API ListBindAccountLessLoginUser.
- Support API ListIpGeolocation.
- Support API ListUserBindInfos.
- Support API ModifySdnName.
- Support API SetLoginConfig.
- Support API UnbindSdnDevice.


2026-12-03 Version: 3.3.0
- Generated python 2021-04-20 for wyota.

2026-10-15 Version: 3.2.0
- Support API CreateUserInvitationCode.


2026-08-25 Version: 3.1.0
- Support API GetCustomResourceStats.
- Support API GetTerminalCount.
- Support API ListVersionDistribution.
- Update API SendOpsMessageToTerminals: add request parameters OpDomain.


2026-06-02 Version: 3.0.0
- Support API DeleteClients.
- Support API DescribeClients.
- Support API GetOrCreateInvitationCode.
- Delete API DescribeDeviceSeats.
- Delete API UnbindDeviceSeats.


2026-02-27 Version: 2.0.0
- Delete API ActivateDevice.
- Delete API AddDeviceFromSN.
- Delete API AddDeviceSeatsAndLabels.
- Delete API AddDevicesFromCSV.
- Delete API AddLabels.
- Delete API AddOrUpdateDeviceSeats.
- Delete API AttachEndUsers.
- Delete API AttachLabel.
- Delete API AttachLabels.
- Delete API CheckUuidValid.
- Delete API CreateAppOtaTask.
- Delete API CreateAppOtaVersion.
- Delete API DeleteAppOtaVersions.
- Delete API DeleteDevices.
- Delete API DeleteLabel.
- Delete API DescribeAppOtaVersion.
- Delete API DescribeDeviceVersionDetail.
- Delete API DescribeSnLabelCounts.
- Delete API DescribeWorkZones.
- Delete API DetachEndUsers.
- Delete API DetachLabel.
- Delete API DetachLabels.
- Delete API GenerateOssUrl.
- Delete API GetAppOtaLatestVersion.
- Delete API GetDeviceConfigs.
- Delete API GetDeviceOtaAutoStatus.
- Delete API GetDeviceOtaInfo.
- Delete API GetDeviceOtaInfoTest.
- Delete API GetDeviceOtaTaskVersionInfo.
- Delete API GetDeviceUpgradeStatus.
- Delete API GetExportDeviceInfoOssUrl.
- Delete API GetFbOssConfig.
- Delete API GetOssConfig.
- Delete API GetVersionDownloadUrl.
- Delete API ListBoundDevices.
- Delete API ListDeviceOtaTaskByTenant.
- Delete API ListDeviceSeats.
- Delete API ListDevices.
- Delete API ListFbIssueLabels.
- Delete API ListFbIssueLabelsByLC.
- Delete API ListLabels.
- Delete API ListTenantDeviceOtaInfo.
- Delete API ListTerminals.
- Delete API ListTrustDevices.
- Delete API ListUnbindDevices.
- Delete API ListUserFbAcIssues.
- Delete API ListUserFbIssues.
- Delete API ModifyDevicesSecureNetworkType.
- Delete API ModifySecureNetworkType.
- Delete API RegisterDevice.
- Delete API ReportAppOtaInfo.
- Delete API ReportDeviceOtaInfo.
- Delete API ReportUserFbAcIssue.
- Delete API ReportUserFbIssue.
- Delete API SetDeviceOtaAutoStatus.
- Delete API SetDeviceOtaTaskStatus.
- Delete API UpdateAlias.
- Delete API UpdateDeviceBindedEndUser.
- Delete API UpdateLabel.
- Delete API UpdateTerminalPolicy.


2025-07-21 Version: 1.4.1
- Update API CheckUuidValid: add request parameters HostOsInfo.
- Update API GetFbOssConfig: add request parameters AreaSite.
- Update API ReportUserFbIssue: add request parameters IsSubstituteReport.
- Update API ReportUserFbIssue: add request parameters LoginRegionId.
- Update API ReportUserFbIssue: add request parameters LoginToken.
- Update API ReportUserFbIssue: add request parameters SessionId.


2025-07-02 Version: 1.4.0
- Support API ListBoundDevices.
- Support API ListUnbindDevices.
- Update API AddTerminal: add request parameters ClientType.
- Update API AddTerminal: add request parameters MainBizType.
- Update API AddTerminal: add request parameters Uuid.
- Update API AddTerminals: add request parameters MainBizType.
- Update API BindPasswordFreeLoginUser: add request parameters MainBizType.
- Update API CheckUuidValid: add request parameters ClientVersion.
- Update API CheckUuidValid: add request parameters LoginRegionId.
- Update API CheckUuidValid: add request parameters LoginToken.
- Update API CheckUuidValid: add request parameters SessionId.
- Update API CreateAppOtaTask: add request parameters TenantIdList.
- Update API CreateAppOtaVersion: add request parameters RelationVersionUids.
- Update API DescribeAppOtaVersion: add request parameters NullChannel.
- Update API DescribeAppOtaVersion: add request parameters OtaType.
- Update API GetDeviceOtaInfo: add response parameters Body.Data.Version.WyForceUpgrade.
- Update API ListDevices: add request parameters LastLoginUser.
- Update API ListTerminals: add request parameters MainBizType.
- Update API RegisterDevice: add response parameters Body.Data.NewUpgrade.
- Update API ReportUserFbIssue: add request parameters ClientAppVersion.
- Update API SendOpsMessageToTerminals: add response parameters Body.Data.
- Update API UnbindPasswordFreeLoginUser: add request parameters MainBizType.
- Update API UpdateTerminalPolicy: add request parameters AllowManualLockScreen.
- Update API UpdateTerminalPolicy: add request parameters CustomScreenCastRes.
- Update API UpdateTerminalPolicy: add request parameters EnableControlPanel.
- Update API UpdateTerminalPolicy: add request parameters EnableImmersiveMode.
- Update API UpdateTerminalPolicy: add request parameters EnableLockScreenHotKey.
- Update API UpdateTerminalPolicy: add request parameters EnableScanLogin.
- Update API UpdateTerminalPolicy: add request parameters EnableSmsLogin.
- Update API UpdateTerminalPolicy: add request parameters FollowCloudReboot.
- Update API UpdateTerminalPolicy: add request parameters FollowCloudShutdown.
- Update API UpdateTerminalPolicy: add request parameters FollowTerminalReboot.
- Update API UpdateTerminalPolicy: add request parameters FollowTerminalShutdown.
- Update API UpdateTerminalPolicy: add request parameters ForceSetPinCode.
- Update API UpdateTerminalPolicy: add request parameters LockScreenPasswordRequired.
- Update API UpdateTerminalPolicy: add request parameters LockScreenTimeout.
- Update API UpdateTerminalPolicy: add request parameters MainBizType.
- Update API UpdateTerminalPolicy: add request parameters RunningMode.
- Update API UpdateTerminalPolicy: add request parameters ScreenCastResPaths.
- Update API UpdateTerminalPolicy: add request parameters UnlockMethod.


2024-10-08 Version: 1.3.0
- Support API AddTerminals.


2024-10-08 Version: 1.2.1
- Update API CheckUuidValid: add param WosAppVersion.
- Update API CheckUuidValid: update response param.
- Update API ListTerminals: add param InManage.
- Update API ListTerminals: add param PasswordFreeLoginUser.
- Update API ListTerminals: add param WithBindUser.
- Update API ListTerminals: update param SerialNumbers.
- Update API ListTerminals: update param Uuids.
- Update API ListTerminals: update response param.


2024-09-11 Version: 1.2.0
- Support API UnbindPasswordFreeLoginUser.


2024-09-11 Version: 1.1.0
- Support API BindPasswordFreeLoginUser.


2024-08-30 Version: 1.0.4
- Update API DescribeAppOtaVersion: update response param.
- Update API UpdateTerminalPolicy: add param BackgroundModeTitle.
- Update API UpdateTerminalPolicy: add param EnableBackgroundMode.
- Update API UpdateTerminalPolicy: add param EnableScheduledReboot.
- Update API UpdateTerminalPolicy: add param ScheduledReboot.


2024-08-27 Version: 1.0.3
- Update API ListTerminals: update response param.


2024-08-13 Version: 1.0.2
- Update API ListTerminals: add param SerialNumbers.
- Update API ListTerminals: add param Uuids.


2024-08-13 Version: 1.0.1
- Update API SendOpsMessageToTerminals: add param Delay.


2024-08-12 Version: 1.0.0
- Generated python 2021-04-20 for wyota.

