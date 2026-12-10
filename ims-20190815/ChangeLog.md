2026-12-10 Version: 3.6.1
- Update API AddClientIdToOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API AddFingerprintToOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API CreateOIDCProvider: add request parameters CustomConditionClaims.
- Update API CreateOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API GetOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API ListOIDCProviders: add response parameters Body.OIDCProviders.$.CustomConditionClaims.
- Update API RemoveClientIdFromOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API RemoveFingerprintFromOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.
- Update API UpdateOIDCProvider: add request parameters CustomConditionClaims.
- Update API UpdateOIDCProvider: add response parameters Body.OIDCProvider.CustomConditionClaims.


2026-11-05 Version: 3.6.0
- Generated python 2019-08-15 for Ims.

2026-10-21 Version: 3.5.0
- Support API GetAccessKeyPolicyForAccount.
- Support API SetAccessKeyPolicyForAccount.


2026-09-23 Version: 3.4.2
- Update API GetApplicationProvisionInfo: add response parameters Body.ApplicationProvisionInfo.AppCategory.
- Update API GetApplicationProvisionInfo: add response parameters Body.ApplicationProvisionInfo.AssignmentType.
- Update API GetApplicationProvisionInfo: add response parameters Body.ApplicationProvisionInfo.NeedPrincipalConsent.
- Update API ListApplicationProvisionInfos: add response parameters Body.ApplicationProvisionInfos.$.AppCategory.
- Update API ListApplicationProvisionInfos: add response parameters Body.ApplicationProvisionInfos.$.AssignmentType.
- Update API ListApplicationProvisionInfos: add response parameters Body.ApplicationProvisionInfos.$.NeedPrincipalConsent.


2026-07-07 Version: 3.4.1
- Generated python 2019-08-15 for Ims.

2026-07-06 Version: 3.4.0
- Support API CreateServiceCredential.
- Support API DeleteServiceCredential.
- Support API GetAccessKeyPolicy.
- Support API GetServiceCredential.
- Support API ListServiceCredentials.
- Support API SetAccessKeyPolicy.
- Support API UpdateServiceCredential.


2026-05-25 Version: 3.3.7
- Update API GetAccountSummary: add response parameters Body.SummaryMap.ServiceCredentialsPerUserPerServiceQuota.
- Update API GetSecurityPreference: add response parameters Body.SecurityPreference.AccessKeyPreference.AllowUserToManageServiceCredentials.
- Update API SetSecurityPreference: add request parameters AllowUserToManageServiceCredentials.
- Update API SetSecurityPreference: add response parameters Body.SecurityPreference.AccessKeyPreference.AllowUserToManageServiceCredentials.


2026-03-30 Version: 3.3.6
- Update API GetAccountSummary: add response parameters Body.SummaryMap.AuthorizedClientPerUserQuota.


2026-03-30 Version: 3.3.6
- Update API GetAccountSummary: add response parameters Body.SummaryMap.AuthorizedClientPerUserQuota.


2026-03-30 Version: 3.3.6
- Update API GetAccountSummary: add response parameters Body.SummaryMap.AuthorizedClientPerUserQuota.


2026-03-30 Version: 3.3.6
- Update API GetAccountSummary: add response parameters Body.SummaryMap.AuthorizedClientPerUserQuota.


2026-03-02 Version: 3.3.5
- Update API GetPasswordPolicy: add response parameters Body.PasswordPolicy.InterceptRiskPasswordOnApi.
- Update API SetPasswordPolicy: add request parameters InterceptRiskPasswordOnApi.
- Update API SetPasswordPolicy: add response parameters Body.PasswordPolicy.InterceptRiskPasswordOnApi.


2025-09-22 Version: 3.3.3
- Update API CreateSAMLProvider: add request parameters AuthnSignAlgo.
- Update API CreateSAMLProvider: add response parameters Body.SAMLProvider.AuthnSignAlgo.
- Update API GetSAMLProvider: add response parameters Body.SAMLProvider.AuthnSignAlgo.
- Update API GetUserSsoSettings: add response parameters Body.UserSsoSettings.AuthnSignAlgo.
- Update API SetUserSsoSettings: add request parameters AuthnSignAlgo.
- Update API SetUserSsoSettings: add response parameters Body.UserSsoSettings.AuthnSignAlgo.
- Update API UpdateSAMLProvider: add request parameters AuthnSignAlgo.
- Update API UpdateSAMLProvider: add response parameters Body.SAMLProvider.AuthnSignAlgo.


2025-08-21 Version: 3.3.2
- Update API CreateApplication: add request parameters ProtocolVersion.
- Update API CreateApplication: add response parameters Body.Application.ProtocolVersion.
- Update API GetAccountSummary: add response parameters Body.SummaryMap.AccountAccessKeysPerAccountQuota.
- Update API GetApplication: add response parameters Body.Application.ProtocolVersion.
- Update API ListApplications: add response parameters Body.Applications.$.ProtocolVersion.
- Update API UpdateApplication: add response parameters Body.Application.ProtocolVersion.


2025-07-14 Version: 3.3.1
- Generated python 2019-08-15 for Ims.

2025-03-12 Version: 3.3.0
- Support API DeleteAccessKeyInRecycleBin.
- Support API DeleteUserInRecycleBin.
- Support API DeprovisionApplication.
- Support API DeprovisionExternalApplication.
- Support API GenerateGovernanceReport.
- Support API GetAccessKeyInfoInRecycleBin.
- Support API GetApplicationProvisionInfo.
- Support API GetExternalApplication.
- Support API GetGovernanceItemReport.
- Support API GetGovernanceReportStatus.
- Support API GetUserInRecycleBin.
- Support API ListAccessKeysInRecycleBin.
- Support API ListApplicationProvisionInfos.
- Support API ListExternalApplications.
- Support API ListRecentGovernanceMetrics.
- Support API ListUsersInRecycleBin.
- Support API ProvisionApplication.
- Support API ProvisionExternalApplication.
- Support API RestoreAccessKeyFromRecycleBin.
- Support API RestoreUserFromRecycleBin.
- Support API SetVerificationInfo.
- Support API UnbindVerification.
- Update API GetUser: update response param.


2025-01-08 Version: 3.1.5
- Update API GetSecurityPreference: update response param.
- Update API SetSecurityPreference: add param AllowUserToLoginWithPasskey.
- Update API SetSecurityPreference: update response param.


2024-12-19 Version: 3.1.4
- Update API GetAccountSummary: update response param.
- Update API GetLoginProfile: update response param.
- Update API GetSecurityPreference: update response param.
- Update API SetSecurityPreference: update response param.
- Update API UpdateLoginProfile: update response param.


2024-12-10 Version: 3.1.3
- Generated python 2019-08-15 for Ims.

2024-12-09 Version: 3.1.2
- Update API GetUserSsoSettings: update response param.
- Update API SetUserSsoSettings: add param SsoLoginWithDomain.
- Update API SetUserSsoSettings: update response param.


2024-10-23 Version: 3.1.1
- Update API ListUserBasicInfos: add param Status.
- Update API ListUserBasicInfos: update response param.
- Update API ListUsers: add param Status.
- Update API ListUsers: update response param.


2024-05-07 Version: 3.1.0
- Support API GetVerificationInfo.


2023-12-14 Version: 3.0.4
- Generated python 2019-08-15 for Ims.

2023-11-23 Version: 3.0.3
- Generated python 2019-08-15 for Ims.

2023-09-11 Version: 3.0.2
- Generated python 2019-08-15 for Ims.

2023-08-11 Version: 3.0.1
- Generated python 2019-08-15 for Ims.

2023-03-24 Version: 3.0.0
- ListUserBasicInfos api, tags field in response go offline.

2023-02-21 Version: 2.0.8
- Add recyclebin api for user and accesskey.

2023-01-09 Version: 2.0.7
- Add verification configuration for risky logins.

2023-01-06 Version: 2.0.6
- Add tag api tagResources、untagResources、listTagResources

2022-02-25 Version: 2.0.5
- Add global switch AllowUserToManagePersonalDingTalk.

2021-11-03 Version: 2.0.4
- Fix the exception when setting verification types.

2021-11-01 Version: 2.0.3
- For update.

2021-04-02 Version: 1.0.1
- For support u2f.

2021-03-02 Version: 2.0.2
- Generated python 2019-08-15 for Ims.

2021-02-07 Version: 2.0.1
- Generated python 2019-08-15 for Ims.

2021-02-07 Version: 2.0.0
- Generated python 2019-08-15 for Ims.

2020-12-01 Version: 1.0.0
- Generated python 2019-08-15 for Ims.

