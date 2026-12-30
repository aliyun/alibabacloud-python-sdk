2026-12-30 Version: 1.26.6
- Update API ListPrivateAccessApplicationL7Switches: add response parameters Body.L7Switches.$.UrlAccessMode.
- Update API ListPrivateAccessApplicationL7Switches: add response parameters Body.L7Switches.$.UrlAccessPathLimit.
- Update API UpdatePrivateAccessApplicationL7Switch: add request parameters UrlAccessMode.
- Update API UpdatePrivateAccessApplicationL7Switch: add request parameters UrlAccessPathsV2.
- Update API UpdatePrivateAccessApplicationL7Switch: add response parameters Body.L7Switch.UrlAccessMode.
- Update API UpdatePrivateAccessApplicationL7Switch: add response parameters Body.L7Switch.UrlAccessPathLimit.


2026-12-28 Version: 1.26.5
- Update API GetUserDevice: add response parameters Body.Device.GraphicsAdapterInfo.
- Update API GetUserDevice: add response parameters Body.Device.TunnelDisabledUntil.
- Update API GetUserDevice: add response parameters Body.Device.TunnelStatus.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.IP.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.InterfaceName.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.IsPrimary.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.Model.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.Status.
- Update API GetUserDevice: add response parameters Body.Device.NetInterfaceInfo.$.Type.
- Update API ListUserDevices: add request parameters TunnelStatuses.
- Update API ListUserDevices: add response parameters Body.Devices.$.GraphicsAdapterInfo.
- Update API ListUserDevices: add response parameters Body.Devices.$.TunnelDisabledUntil.
- Update API ListUserDevices: add response parameters Body.Devices.$.TunnelStatus.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.IP.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.InterfaceName.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.IsPrimary.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.Model.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.Status.
- Update API ListUserDevices: add response parameters Body.Devices.$.NetInterfaceInfo.$.Type.


2026-12-25 Version: 1.26.4
- Update API GetPrivateAccessApplication: add response parameters Body.Application.DownloadControlPolicyIds.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.DownloadControlPolicyIds.
- Update API ListPrivateAccessTags: add response parameters Body.Tags.$.DownloadControlPolicyIds.


2026-12-11 Version: 1.26.3
- Update API GetDeviceOnlineHeatmap: add response parameters Body.DeviceOnlineDetails.


2026-12-08 Version: 1.26.2
- Update API CreateBackendReport: add request parameters ReportObjects.$.ChannelId.
- Update API CreatePrivateAccessApplication: add request parameters PortalDisplay.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.PortalDisplay.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.PortalDisplay.
- Update API UpdatePrivateAccessApplication: add request parameters PortalDisplay.


2026-11-26 Version: 1.26.1
- Update API ListDeviceBelongIdentifiers: add request parameters IdentifierValues.


2026-11-25 Version: 1.26.0
- Support API AddDeviceBelongIdentifiers.
- Support API ListDeviceBelongIdentifiers.
- Support API RemoveDeviceBelongIdentifiers.


2026-11-25 Version: 1.25.1
- Generated python 2023-01-20 for csas.

2026-10-14 Version: 1.25.0
- Support API DescribeApplicationHealthCheckReports.
- Update API CreatePrivateAccessApplication: add request parameters HealthCheckConfig.
- Update API CreatePrivateAccessApplication: add request parameters HealthCheckMode.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.HealthCheckConfig.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.HealthCheckMode.
- Update API ListPrivateAccessApplications: add request parameters HealthCheckStatus.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.HealthCheckConfig.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.HealthCheckMode.
- Update API UpdatePrivateAccessApplication: add request parameters HealthCheckConfig.
- Update API UpdatePrivateAccessApplication: add request parameters HealthCheckMode.


2026-09-11 Version: 1.24.1
- Update API UpdateDeviceGroup: add request parameters DynamicRule.


2026-09-07 Version: 1.24.0
- Support API CreateBackendReport.
- Support API InvalidateApproval.


2026-08-30 Version: 1.22.0
- Support API BindSaseUserTag.
- Support API CreateSaseUserTag.
- Support API DeleteSaseUserTag.
- Support API GetSaseUserTag.
- Support API ListDlpOutboundLogs.
- Support API ListDomainAccessLogs.
- Support API UnbindSaseUserTag.
- Support API UpdateSaseUserTag.


2026-08-26 Version: 1.21.0
- Support API ListSaseUserTags.
- Update API ListSoftwarelibSoftware: add response parameters Body.DataList.$.RunAsAccount.


2026-08-25 Version: 1.20.0
- Support API CreateSoftwarelibDistributeTask.
- Support API CreateSoftwarelibVersion.
- Support API ListOperationAuditLogs.
- Support API ListSoftwarelibSoftware.


2026-08-24 Version: 1.19.0
- Support API AddVirusScanAdditionalLists.
- Support API CancelVirusScanTasks.
- Support API CancelVulScanTasks.
- Support API CreateVirusScanScheduledStrategy.
- Support API CreateVirusScanTask.
- Support API CreateVulScanScheduledStrategy.
- Support API CreateVulScanTask.
- Support API CreateVulnerabilityFixTask.
- Support API DeleteDevicesVulnerability.
- Support API DeleteVirusFile.
- Support API DeleteVirusScanScheduledStrategies.
- Support API DeleteVulScanScheduledStrategy.
- Support API GetAntiVirusRealTimeDefenceStrategy.
- Support API GetVirusScanGlobalConfig.
- Support API GetVirusScanScheduledStrategy.
- Support API GetVulScanGlobalConfig.
- Support API GetVulScanScheduledStrategy.
- Support API GetVulnerability.
- Support API ListDevicesForVulnerability.
- Support API ListVirusFileStatuses.
- Support API ListVirusScanAdditionalLists.
- Support API ListVirusScanScheduledStrategies.
- Support API ListVirusScanTaskStatuses.
- Support API ListVirusScanTaskSummary.
- Support API ListVirusScanTasks.
- Support API ListVulScanScheduledStrategies.
- Support API ListVulScanTasks.
- Support API ListVulnerabilities.
- Support API RemoveVirusScanAdditionalLists.
- Support API UpdateAntiVirusRealTimeDefenceStrategy.
- Support API UpdateVirusFileStatus.
- Support API UpdateVirusScanGlobalConfig.
- Support API UpdateVirusScanScheduledStrategy.
- Support API UpdateVulScanGlobalConfig.
- Support API UpdateVulScanScheduledStrategy.


2026-08-17 Version: 1.15.0
- Support API ListDomainItems.


2026-08-12 Version: 1.14.0
- Support API ListRiskItems.
- Support API UpdateRiskStatus.


2026-08-12 Version: 1.14.0
- Support API ListRiskItems.
- Support API UpdateRiskStatus.


2026-08-12 Version: 1.14.0
- Support API ListRiskItems.
- Support API UpdateRiskStatus.


2026-08-04 Version: 1.12.2
- Update API CreateApprovalProcess: add request parameters MatchSchemas.PrivateAccessBlockSchemaId.
- Update API CreateApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API CreatePrivateAccessApplication: add request parameters UnauthorizedAccessConfig.
- Update API GetApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.UnauthorizedAccessConfig.
- Update API ListApprovalProcesses: add response parameters Body.Processes.$.PrivateAccessBlockPolicies.
- Update API ListConnectors: add response parameters Body.Connectors.$.VipCidr.
- Update API ListUserDevices: add request parameters SnBios.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.PrivateAccessBlockSchemaConfig.
- Update API UpdateApprovalProcess: add request parameters MatchSchemas.PrivateAccessBlockSchemaId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API UpdatePrivateAccessApplication: add request parameters UnauthorizedAccessConfig.


2026-08-04 Version: 1.12.2
- Update API CreateApprovalProcess: add request parameters MatchSchemas.PrivateAccessBlockSchemaId.
- Update API CreateApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API CreatePrivateAccessApplication: add request parameters UnauthorizedAccessConfig.
- Update API GetApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.UnauthorizedAccessConfig.
- Update API ListApprovalProcesses: add response parameters Body.Processes.$.PrivateAccessBlockPolicies.
- Update API ListConnectors: add response parameters Body.Connectors.$.VipCidr.
- Update API ListUserDevices: add request parameters SnBios.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.PrivateAccessBlockSchemaConfig.
- Update API UpdateApprovalProcess: add request parameters MatchSchemas.PrivateAccessBlockSchemaId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.PrivateAccessBlockPolicies.
- Update API UpdatePrivateAccessApplication: add request parameters UnauthorizedAccessConfig.


2026-04-28 Version: 1.12.0
- Support API RevokeUserDeviceSession.


2026-04-08 Version: 1.11.0
- Support API CreatePADiagnosisTask.
- Support API GetPADiagnosisTask.


2026-03-16 Version: 1.10.20
- Update API GetUserDevice: add response parameters Body.Device.BatteryHealthPercentage.
- Update API GetUserDevice: add response parameters Body.Device.BatteryRemainingPercentage.
- Update API GetUserDevice: add response parameters Body.Device.City.
- Update API GetUserDevice: add response parameters Body.Device.Continent.
- Update API GetUserDevice: add response parameters Body.Device.Country.
- Update API GetUserDevice: add response parameters Body.Device.DiskAvailable.
- Update API GetUserDevice: add response parameters Body.Device.DiskUsed.
- Update API GetUserDevice: add response parameters Body.Device.JoinAdDomain.
- Update API GetUserDevice: add response parameters Body.Device.Processes.
- Update API GetUserDevice: add response parameters Body.Device.Province.
- Update API GetUserDevice: add response parameters Body.Device.TerminalInfoCollectTime.
- Update API ListExcessiveDeviceRegistrationApplications: add response parameters Body.Applications.$.FullDepartment.
- Update API ListUninstallApplications: add response parameters Body.Applications.$.FullDepartment.
- Update API ListUserDevices: add response parameters Body.Devices.$.City.
- Update API ListUserDevices: add response parameters Body.Devices.$.Continent.
- Update API ListUserDevices: add response parameters Body.Devices.$.Country.
- Update API ListUserDevices: add response parameters Body.Devices.$.FullDepartment.
- Update API ListUserDevices: add response parameters Body.Devices.$.JoinAdDomain.
- Update API ListUserDevices: add response parameters Body.Devices.$.Province.
- Update API ListUsers: add response parameters Body.Users.$.FullDepartment.


2026-02-27 Version: 1.10.19
- Update API ListUserApplications: add request parameters Address.


2026-01-27 Version: 1.10.18
- Update API CreatePrivateAccessApplication: add request parameters AddressGroups.
- Update API CreatePrivateAccessApplication: add request parameters ConfigMode.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.AddressGroups.
- Update API GetPrivateAccessApplication: add response parameters Body.Application.ConfigMode.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.AddressGroups.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.ConfigMode.
- Update API ListUserApplications: add response parameters Body.Applications.$.AddressGroups.
- Update API ListUserApplications: add response parameters Body.Applications.$.ConfigMode.
- Update API UpdatePrivateAccessApplication: add request parameters AddressGroups.
- Update API UpdatePrivateAccessApplication: add request parameters ConfigMode.
- Update API UpdatePrivateAccessApplication: add request parameters Name.
- Update API UpdatePrivateAccessPolicy: add request parameters Name.


2025-12-03 Version: 1.10.17
- Update API CreatePrivateAccessPolicy: add request parameters ValidFrom.
- Update API CreatePrivateAccessPolicy: add request parameters ValidTimeStatus.
- Update API CreatePrivateAccessPolicy: add request parameters ValidUntil.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.ValidFrom.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.ValidTimeStatus.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.ValidUntil.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.ValidFrom.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.ValidTimeStatus.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.ValidUntil.
- Update API UpdatePrivateAccessPolicy: add request parameters ValidFrom.
- Update API UpdatePrivateAccessPolicy: add request parameters ValidTimeStatus.
- Update API UpdatePrivateAccessPolicy: add request parameters ValidUntil.


2025-11-03 Version: 1.10.16
- Update API CreateEnterpriseAcceleratePolicy: add response parameters Body.EapId.
- Update API ListConnectors: add response parameters Body.Connectors.$.AccelerateStatus.


2025-10-30 Version: 1.10.15
- Generated python 2023-01-20 for csas.

2025-09-26 Version: 1.10.14
- Update API GetApprovalProcess: add response parameters Body.Process.AppUninstallPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.DeviceRegistrationPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.DlpSendPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainBlacklistPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainWhitelistPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.PeripheralBlockPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareBlockPolicies.FieldMap.$.DisplayFieldValue.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.AppUninstallSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.DeviceRegistrationSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.DlpSendSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.DomainBlacklistSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.DomainWhitelistSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.EndpointHardeningSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.PeripheralBlockSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.SoftwareBlockSchemaConfig.FieldMap.$.DisplayFieldValue.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.SoftwareHardeningSchemaConfig.FieldMap.$.DisplayFieldValue.


2025-09-17 Version: 1.10.13
- Generated python 2023-01-20 for csas.

2025-09-17 Version: 1.10.12
- Generated python 2023-01-20 for csas.

2025-09-17 Version: 1.10.11
- Generated python 2023-01-20 for csas.

2025-09-17 Version: 1.10.10
- Generated python 2023-01-20 for csas.

2025-09-16 Version: 1.10.9
- Update API CreateWmEmbedTask: add request parameters AudioControl.
- Update API CreateWmEmbedTask: add request parameters InvisibleEnable.
- Update API CreateWmEmbedTask: add request parameters VideoControl.
- Update API CreateWmEmbedTask: add request parameters ImageControl.LogoVisibleControl.Enhance.


2025-09-12 Version: 1.10.8
- Update API GetUserDevice: add response parameters Body.Device.AutoLoginStatus.
- Update API ListUserDevices: add request parameters AutoLoginStatuses.
- Update API ListUserDevices: add response parameters Body.Devices.$.AutoLoginStatus.


2025-09-09 Version: 1.10.7
- Update API ListConnectors: add response parameters Body.Connectors.$.ClusterIP.
- Update API ListConnectors: add response parameters Body.Connectors.$.ClusterPort.


2025-08-27 Version: 1.10.6
- Generated python 2023-01-20 for csas.

2025-08-21 Version: 1.10.5
- Update API CreateWmEmbedTask: add request parameters ImageControl.


2025-08-20 Version: 1.10.4
- Update API GetApprovalProcess: add response parameters Body.Process.ApprovalType.
- Update API GetApprovalProcess: add response parameters Body.Process.EventLabel.
- Update API GetApprovalProcess: add response parameters Body.Process.ExternalConfig.
- Update API GetApprovalProcess: add response parameters Body.Process.AppUninstallPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.AppUninstallPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.DeviceRegistrationPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.DeviceRegistrationPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.DlpSendPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.DlpSendPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainBlacklistPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainBlacklistPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainWhitelistPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.DomainWhitelistPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.PeripheralBlockPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.PeripheralBlockPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareBlockPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareBlockPolicies.FieldMap.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.ExternalProcessId.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.FieldMap.
- Update API ListApprovalProcesses: add response parameters Body.Processes.$.ApprovalType.
- Update API ListApprovals: add response parameters Body.Approvals.$.ApprovalType.
- Update API UpdateApprovalProcess: add request parameters ApprovalType.
- Update API UpdateApprovalProcess: add request parameters EventLabel.
- Update API UpdateApprovalProcess: add request parameters ExternalConfig.
- Update API UpdateApprovalProcess: add request parameters MatchSchemaConfigs.
- Update API UpdateApprovalProcess: add response parameters Body.Process.ApprovalType.
- Update API UpdateApprovalProcess: add response parameters Body.Process.EventLabel.
- Update API UpdateApprovalProcess: add response parameters Body.Process.ExternalConfig.
- Update API UpdateApprovalProcess: add response parameters Body.Process.AppUninstallPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.AppUninstallPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DeviceRegistrationPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DeviceRegistrationPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DlpSendPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DlpSendPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DomainBlacklistPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DomainBlacklistPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DomainWhitelistPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.DomainWhitelistPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.PeripheraBlockPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.PeripheraBlockPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.SoftwareBlockPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.SoftwareBlockPolicies.FieldMap.
- Update API UpdateApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.ExternalProcessId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.FieldMap.


2025-08-01 Version: 1.10.3
- Update API CreateWmBaseImage: add request parameters comment.
- Update API CreateWmBaseImage: add request parameters ImageControl.LogoVisibleControl.Enhance.
- Update API CreateWmBaseImage: add request parameters ImageControl.LogoVisibleControl.Margin.
- Update API CreateWmBaseImage: add request parameters ImageControl.TextVisibleControl.Margin.
- Update API CreateWmExtractTask: add request parameters ImageExtractParamsOpenApi.


2025-07-18 Version: 1.10.2
- Update API GetUserDevice: add response parameters Body.Device.SnBaseBoard.
- Update API GetUserDevice: add response parameters Body.Device.SnBios.
- Update API GetUserDevice: add response parameters Body.Device.SnDiskDrive.
- Update API GetUserDevice: add response parameters Body.Device.SnProcessor.
- Update API GetUserDevice: add response parameters Body.Device.SnSystem.
- Update API ListUserDevices: add request parameters SnSystem.
- Update API ListUserDevices: add response parameters Body.Devices.$.SnBaseBoard.
- Update API ListUserDevices: add response parameters Body.Devices.$.SnBios.
- Update API ListUserDevices: add response parameters Body.Devices.$.SnDiskDrive.
- Update API ListUserDevices: add response parameters Body.Devices.$.SnProcessor.
- Update API ListUserDevices: add response parameters Body.Devices.$.SnSystem.


2025-07-04 Version: 1.10.1
- Update API GetPrivateAccessApplication: add response parameters Body.Application.AutoGenerated.
- Update API ListPrivateAccessApplications: add response parameters Body.Applications.$.AutoGenerated.


2025-06-16 Version: 1.10.0
- Support API CreateEnterpriseAcceleratePolicy.
- Support API CreateEnterpriseAccelerateTarget.
- Support API DeleteEnterpriseAcceleratePolicy.
- Support API DeleteEnterpriseAccelerateTarget.
- Support API DeleteOtpConfig.
- Support API DisableEnterpriseAcceleratePolicy.
- Support API EnableEnterpriseAcceleratePolicy.
- Support API ImportEnterpriseAccelerateTargets.
- Support API ListEnterpriseAccelerateLogs.
- Support API ListEnterpriseAcceleratePolicies.
- Support API ListEnterpriseAccelerateTargets.
- Support API ModifyEnterpriseAcceleratePolicy.
- Update API CreatePrivateAccessPolicy: add request parameters TrustedProcessGroupIds.
- Update API CreatePrivateAccessPolicy: add request parameters TrustedProcessStatus.
- Update API CreatePrivateAccessPolicy: add request parameters TrustedSoftwareIds.
- Update API CreateWmBaseImage: add request parameters ImageControl.
- Update API CreateWmExtractTask: add request parameters IsClientEmbed.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.TrustedProcessGroupIds.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.TrustedProcessStatus.
- Update API GetPrivateAccessPolicy: add response parameters Body.Policy.TrustedSoftwareIds.
- Update API GetUserDevice: add response parameters Body.Device.MatchDeviceGroupIds.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.TrustedProcessGroupIds.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.TrustedProcessStatus.
- Update API ListPrivateAccessPolices: add response parameters Body.Polices.$.TrustedSoftwareIds.
- Update API ListUserDevices: add request parameters DeviceGroupId.
- Update API ListUserDevices: add response parameters Body.Devices.$.MatchDeviceGroupIds.
- Update API ListUserPrivateAccessPolicies: add response parameters Body.Polices.$.TrustedProcessGroupIds.
- Update API ListUserPrivateAccessPolicies: add response parameters Body.Polices.$.TrustedSoftwareIds.
- Update API UpdatePrivateAccessPolicy: add request parameters TrustedProcessGroupIds.
- Update API UpdatePrivateAccessPolicy: add request parameters TrustedProcessStatus.
- Update API UpdatePrivateAccessPolicy: add request parameters TrustedSoftwareIds.


2025-04-27 Version: 1.8.6
- Update API CreateApprovalProcess: add request parameters MatchSchemas.EndpointHardeningSchemaId.
- Update API CreateApprovalProcess: add request parameters MatchSchemas.SoftwareHardeningSchemaId.
- Update API CreateApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.
- Update API CreateApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.
- Update API GetApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.
- Update API GetApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.
- Update API ListApprovalProcesses: add response parameters Body.Processes.$.EndpointHardeningPolicies.
- Update API ListApprovalProcesses: add response parameters Body.Processes.$.SoftwareHardeningPolicies.
- Update API UpdateApprovalProcess: add request parameters MatchSchemas.EndpointHardeningSchemaId.
- Update API UpdateApprovalProcess: add request parameters MatchSchemas.SoftwareHardeningSchemaId.
- Update API UpdateApprovalProcess: add response parameters Body.Process.EndpointHardeningPolicies.
- Update API UpdateApprovalProcess: add response parameters Body.Process.SoftwareHardeningPolicies.


2025-04-23 Version: 1.8.5
- Update API GetUserDevice: add response parameters Body.Device.Workshop.
- Update API ListUserDevices: add request parameters Workshop.
- Update API ListUserDevices: add response parameters Body.Devices.$.Workshop.


2025-04-16 Version: 1.8.4
- Update API UpdatePrivateAccessApplication: add request parameters L7ProxyDomainPrivate.


2024-11-13 Version: 1.9.0
- Support API ListUserApplications.
- Support API ListUserPrivateAccessPolicies.


2024-10-30 Version: 1.8.2
- Generated python 2023-01-20 for csas.

2024-10-29 Version: 1.8.1
- Update API CreatePrivateAccessApplication: add param BrowserAccessStatus.
- Update API CreatePrivateAccessApplication: add param L7ProxyDomainAutomaticPrefix.
- Update API CreatePrivateAccessApplication: add param L7ProxyDomainCustom.
- Update API CreatePrivateAccessApplication: update param Protocol.
- Update API CreateWmEmbedTask: add param CsvControl.
- Update API CreateWmExtractTask: add param CsvControl.
- Update API GetPrivateAccessApplication: update response param.
- Update API ListPrivateAccessApplications: add param AccessModes.
- Update API ListPrivateAccessApplications: update response param.
- Update API UpdatePrivateAccessApplication: add param L7ProxyDomainAutomaticPrefix.
- Update API UpdatePrivateAccessApplication: add param L7ProxyDomainCustom.
- Update API UpdatePrivateAccessApplication: add param L7ProxyDomainPrivate.
- Update API UpdatePrivateAccessApplication: update param Protocol.


2024-07-03 Version: 1.8.0
- Support API ListNacUserCert.
- Support API UpdateNacUserCertStatus.


2024-06-20 Version: 1.7.0
- Support API CreateWmBaseImage.
- Support API CreateWmEmbedTask.
- Support API CreateWmExtractTask.
- Support API CreateWmInfoMapping.
- Support API GetWmEmbedTask.
- Support API GetWmExtractTask.
- Support API LookupWmInfoMapping.


2024-06-18 Version: 1.6.1
- Update API CreatePrivateAccessPolicy: add param DeviceAttributeAction.
- Update API GetPrivateAccessPolicy: update response param.
- Update API ListPrivateAccessPolices: update response param.
- Update API UpdatePrivateAccessPolicy: add param DeviceAttributeAction.


2024-06-11 Version: 1.6.0
- Support API DeleteUserDevices.
- Support API ExportUserDevices.


2024-06-06 Version: 1.5.0
- Support API RevokeUserSession.


2024-05-17 Version: 1.4.1
- Update API ListUserDevices: add param InnerIp.


2024-04-25 Version: 1.4.0
- Support API CreateClientUser.
- Support API CreateIdpDepartment.
- Support API DeleteClientUser.
- Support API DeleteIdpDepartment.
- Support API GetActiveIdpConfig.
- Support API GetClientUser.
- Support API GetIdpConfig.
- Support API ListClientUsers.
- Support API ListIdpConfigs.
- Support API ListIdpDepartments.
- Support API UpdateClientUser.
- Support API UpdateClientUserPassword.
- Support API UpdateClientUserStatus.
- Support API UpdateIdpDepartment.


2024-04-15 Version: 1.3.0
- Support API ListPopTrafficStatistics.
- Support API ListUsers.
- Support API UpdateUsersStatus.
- Update API CreatePrivateAccessPolicy: add param DeviceAttributeId.
- Update API CreatePrivateAccessPolicy: update param CustomUserAttributes.
- Update API GetPrivateAccessPolicy: update response param.
- Update API ListPrivateAccessPolices: add param ApplicationName.
- Update API ListPrivateAccessPolices: add param TagName.
- Update API ListPrivateAccessPolices: update response param.
- Update API UpdatePrivateAccessPolicy: add param DeviceAttributeId.


2023-11-15 Version: 1.2.1
- Generated python 2023-01-20 for csas.

2023-09-14 Version: 1.2.0
- Generated python 2023-01-20 for csas.

2023-08-30 Version: 1.1.2
- Generated python 2023-01-20 for csas.

2023-08-24 Version: 1.1.1
- Generated python 2023-01-20 for csas.

2023-08-16 Version: 1.1.0
- Generated python 2023-01-20 for csas.

2023-06-12 Version: 1.0.1
- Supported recommand serialization format flat.

2023-03-24 Version: 1.0.0
- Supported PrivateAccess and userGroup OPEN API .

