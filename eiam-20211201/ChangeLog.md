2026-12-29 Version: 3.2.8
- Update API CreateCloudPermissionTemplate: add request parameters PermissionEntityType.
- Update API GetCloudAccount: add response parameters Body.CloudAccount.UserSsoError.
- Update API GetCloudAccount: add response parameters Body.CloudAccount.UserSsoStatus.
- Update API GetCloudAccountResource: add response parameters Body.CloudAccountResource.AccessKeyStatus.
- Update API ListCloudAccountResources: add request parameters CloudAccountResourceIds.
- Update API ListCloudAccountResources: add response parameters Body.CloudAccountResources.$.AccessKeyStatus.
- Update API ListCloudAccounts: add response parameters Body.CloudAccounts.$.UserSsoError.
- Update API ListCloudAccounts: add response parameters Body.CloudAccounts.$.UserSsoStatus.


2026-12-28 Version: 3.2.7
- Update API UnbindTotpAuthenticator: add request parameters TotpAuthenticatorId.


2026-12-25 Version: 3.2.6
- Update API CreateCloudPermissionTemplate: add request parameters RoleMaxSessionDurationSeconds.
- Update API CreateCloudPermissionTemplate: add request parameters StsTokenDefaultDurationSeconds.
- Update API GetCloudPermissionTemplate: add response parameters Body.CloudPermissionTemplate.RoleMaxSessionDurationSeconds.
- Update API GetCloudPermissionTemplate: add response parameters Body.CloudPermissionTemplate.StsTokenDefaultDurationSeconds.
- Update API ListCloudPermissionTemplates: add response parameters Body.CloudPermissionTemplates.$.RoleMaxSessionDurationSeconds.
- Update API ListCloudPermissionTemplates: add response parameters Body.CloudPermissionTemplates.$.StsTokenDefaultDurationSeconds.
- Update API UpdateCloudPermissionTemplate: add request parameters RoleMaxSessionDurationSeconds.
- Update API UpdateCloudPermissionTemplate: add request parameters StsTokenDefaultDurationSeconds.


2026-12-24 Version: 3.2.5
- Update API ListCloudAccountRoles: add request parameters CloudAccountRoleHealth.
- Update API ListCloudAccountRoles: add request parameters CloudAccountRoleNameStartsWith.
- Update API ListCloudAccountRoles: add request parameters Status.
- Update API ListCloudAccounts: add request parameters CloudAccountHealth.
- Update API ListCloudAccounts: add request parameters CloudAccountNameStartsWith.
- Update API ListCloudAccounts: add request parameters PrivilegeStatus.
- Update API ListCloudPermissionTemplates: add request parameters ApprovalExemptStatus.
- Update API ListCloudPermissionTemplates: add request parameters Status.


2026-12-04 Version: 3.2.4
- Update API CreateCloudPermissionTemplate: add request parameters ApprovalExemptStatus.
- Update API GetCloudAccount: add response parameters Body.CloudAccount.CloudAccountOwner.
- Update API GetCloudPermissionTemplate: add response parameters Body.CloudPermissionTemplate.ApprovalExemptStatus.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.DingtalkAppConfig.AgentId.
- Update API ListCloudPermissionTemplates: add response parameters Body.CloudPermissionTemplates.$.ApprovalExemptStatus.
- Update API ListIdentityProviders: add request parameters IdentityProviderType.
- Update API UpdateCloudAccount: add request parameters CloudAccountOwner.
- Update API UpdateCloudPermissionTemplate: add request parameters ApprovalExemptStatus.
- Update API UpdateIdentityProvider: add request parameters DingtalkAppConfig.AgentId.


2026-12-04 Version: 3.2.3
- Generated python 2021-12-01 for Eiam.

2026-11-18 Version: 3.2.2
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.PamActiveUserBaseQuota.
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.PamActiveUserPurchasedQuota.
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.PamElasticBillingEnabled.


2026-11-12 Version: 3.2.1
- Update API CreateAuthorizationRule: add request parameters SubjectType.


2026-11-11 Version: 3.2.0
- Support API GetCloudAccountResource.
- Support API GetInventorySynchronizationJob.
- Support API ListCloudAccountResources.
- Support API ListCloudAccountResourcesForCloudPermissionTemplate.
- Support API ListInventorySynchronizationJobs.
- Support API RunInventorySynchronizationJob.


2026-11-06 Version: 3.1.0
- Support API ActivateCloudAccountPrivilege.
- Support API CreateCloudPermissionTemplate.
- Support API DeactivateCloudAccountPrivilege.
- Support API DeleteCloudPermissionTemplate.
- Support API DisableCloudAccountPrivilege.
- Support API DisableCloudPermissionTemplate.
- Support API EnableCloudAccountPrivilege.
- Support API EnableCloudPermissionTemplate.
- Support API GetCloudPermissionTemplate.
- Support API GetGlobalCloudAccountSystemRolePolicy.
- Support API ListCloudPermissionTemplates.
- Support API UpdateCloudPermissionTemplate.


2026-10-14 Version: 3.0.1
- Update API GenerateFileImportTemplate: add request parameters FieldSelectionEnabled.
- Update API GenerateFileImportTemplate: add request parameters SelectedFieldNames.
- Update API ListSynchronizationJobs: add response parameters Body.SynchronizationJobs.$.Result.OrganizationalUnitStatistics.Exported.
- Update API RunSynchronizationJob: add request parameters FieldSelectionEnabled.
- Update API RunSynchronizationJob: add request parameters SelectedFieldNames.


2026-10-13 Version: 3.0.0
- Update API GetCloudAccount: delete response parameters Body.CloudAccount.CloudAccountRoleCreationType.


2026-09-10 Version: 2.19.3
- Update API CreateIdentityProvider: add request parameters WeComConfig.ContactSecret.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.WeComConfig.ContactSecret.
- Update API UpdateIdentityProvider: add request parameters WeComConfig.ContactSecret.


2026-08-26 Version: 2.19.0
- Support API CreateTrustedOrigin.
- Support API DeleteTrustedOrigin.
- Support API DisableTrustedOrigin.
- Support API EnableTrustedOrigin.
- Support API GetTrustedOrigin.
- Support API ListTrustedOrigins.
- Support API UpdateTrustedOrigin.


2026-08-22 Version: 2.18.3
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.PamLicenseStatus.


2026-07-31 Version: 2.17.7
- Generated python 2021-12-01 for Eiam.

2026-07-16 Version: 2.17.4
- Update API ListApplications: add request parameters ApplicationTemplateId.


2026-07-15 Version: 2.17.3
- Update API GenerateOauthToken: add request parameters GrantType.
- Update API GenerateOauthToken: add request parameters RequestedTokenType.
- Update API GenerateOauthToken: add request parameters SubjectToken.
- Update API GenerateOauthToken: add request parameters SubjectTokenType.
- Update API GenerateOauthToken: add response parameters Body.TokenResponse.IssuedTokenType.


2026-07-10 Version: 2.17.2
- Update API CreateApplicationFederatedCredential: add request parameters OidcVerificationConfig.
- Update API CreateApplicationFederatedCredential: add request parameters Pkcs7VerificationConfig.
- Update API CreateApplicationFederatedCredential: add request parameters VerificationMode.
- Update API GetApplicationFederatedCredential: add response parameters Body.ApplicationFederatedCredential.OidcVerificationConfig.
- Update API GetApplicationFederatedCredential: add response parameters Body.ApplicationFederatedCredential.Pkcs7VerificationConfig.
- Update API GetApplicationFederatedCredential: add response parameters Body.ApplicationFederatedCredential.VerificationMode.
- Update API ListApplicationFederatedCredentials: add response parameters Body.ApplicationFederatedCredentials.$.OidcVerificationConfig.
- Update API ListApplicationFederatedCredentials: add response parameters Body.ApplicationFederatedCredentials.$.Pkcs7VerificationConfig.
- Update API ListApplicationFederatedCredentials: add response parameters Body.ApplicationFederatedCredentials.$.VerificationCondition.
- Update API ListApplicationFederatedCredentials: add response parameters Body.ApplicationFederatedCredentials.$.VerificationMode.
- Update API ListApplicationFederatedCredentialsForProvider: add response parameters Body.ApplicationFederatedCredentials.$.OidcVerificationConfig.
- Update API ListApplicationFederatedCredentialsForProvider: add response parameters Body.ApplicationFederatedCredentials.$.Pkcs7VerificationConfig.
- Update API ListApplicationFederatedCredentialsForProvider: add response parameters Body.ApplicationFederatedCredentials.$.VerificationCondition.
- Update API ListApplicationFederatedCredentialsForProvider: add response parameters Body.ApplicationFederatedCredentials.$.VerificationMode.
- Update API ListApplications: add request parameters ManagedServiceCode.
- Update API ListApplications: add request parameters ServiceManaged.
- Update API UpdateApplicationFederatedCredential: add request parameters OidcVerificationConfig.
- Update API UpdateApplicationFederatedCredential: add request parameters Pkcs7VerificationConfig.


2026-07-02 Version: 2.17.1
- Update API GetCloudAccount: add response parameters Body.CloudAccount.CloudAccountSite.
- Update API ListCloudAccounts: add response parameters Body.CloudAccounts.$.CloudAccountSite.


2026-06-23 Version: 2.17.0
- Support API GetAuthorizationServer.
- Support API ListAuthorizationServers.
- Support API UpdateAuthorizationServer.
- Support API UpdateAuthorizationServerDescription.


2026-06-16 Version: 2.16.1
- Update API GetInstance: add response parameters Body.Instance.CrossRegionReplication.
- Update API GetInstance: add response parameters Body.Instance.CrossRegionReplicationRole.
- Update API GetInstance: add response parameters Body.Instance.InstanceFailoverStatus.
- Update API GetInstance: add response parameters Body.Instance.ReplicationConfiguration.
- Update API ListInstances: add request parameters CrossRegionReplication.
- Update API ListInstances: add response parameters Body.Instances.$.CrossRegionReplication.
- Update API ListInstances: add response parameters Body.Instances.$.CrossRegionReplicationRole.
- Update API ListInstances: add response parameters Body.Instances.$.InstanceFailoverStatus.
- Update API ListInstances: add response parameters Body.Instances.$.ReplicationConfiguration.


2026-06-08 Version: 2.16.0
- Support API ListResourceServerScopes.


2026-06-08 Version: 2.16.0
- Support API ListResourceServerScopes.


2026-06-04 Version: 2.15.12
- Update API ListInstances: add request parameters Edition.


2026-06-04 Version: 2.15.12
- Update API ListInstances: add request parameters Edition.


2026-05-29 Version: 2.15.11
- Update API CreateIdentityProvider: add request parameters SamlConfig.WantAssertionsSigned.
- Update API CreateIdentityProvider: add request parameters SamlConfig.WantResponseSigned.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.SamlConfig.WantAssertionsSigned.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.SamlConfig.WantResponseSigned.
- Update API UpdateIdentityProvider: add request parameters SamlConfig.WantAssertionsSigned.
- Update API UpdateIdentityProvider: add request parameters SamlConfig.WantResponseSigned.


2026-05-29 Version: 2.15.11
- Update API CreateIdentityProvider: add request parameters SamlConfig.WantAssertionsSigned.
- Update API CreateIdentityProvider: add request parameters SamlConfig.WantResponseSigned.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.SamlConfig.WantAssertionsSigned.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.SamlConfig.WantResponseSigned.
- Update API UpdateIdentityProvider: add request parameters SamlConfig.WantAssertionsSigned.
- Update API UpdateIdentityProvider: add request parameters SamlConfig.WantResponseSigned.


2026-05-20 Version: 2.15.10
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.MimApplicationLicenseStatus.
- Update API GetInstanceLicense: add response parameters Body.License.InstanceLicenseDetail.PrepaidActiveUserNumber.


2026-05-13 Version: 2.15.9
- Update API CreateCredential: add request parameters CredentialExternalId.
- Update API GetCredential: add response parameters Body.Credential.CredentialExternalId.
- Update API ListCredentials: add request parameters CredentialExternalIds.
- Update API ListCredentials: add response parameters Body.Credentials.$.CredentialExternalId.
- Update API ObtainCredential: add response parameters Body.Credential.CredentialExternalId.


2026-04-28 Version: 2.15.8
- Update API GetInstanceControlConfiguration: add request parameters ElementName.


2026-04-16 Version: 2.15.7
- Update API GetApplication: add response parameters Body.Application.SmartConfigCapabilities.


2026-04-15 Version: 2.15.6
- Update API CreateIdentityProvider: add request parameters SamlConfig.
- Update API ExecIdentityProviderMetadataUrlResolution: add request parameters SamlMetadataUrl.
- Update API ExecIdentityProviderMetadataUrlResolution: add response parameters Body.IdentityProviderMetadata.SamlMetadataConfiguration.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.EndpointMetadata.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.SamlConfig.
- Update API UpdateIdentityProvider: add request parameters SamlConfig.


2026-04-09 Version: 2.15.5
- Update API CreateCredential: add request parameters CredentialSharingScope.
- Update API CreateCredential: add request parameters ExclusiveUserId.
- Update API CreateFederatedCredentialProvider: add request parameters CloudIdPProviderConfig.
- Update API GetCredential: add response parameters Body.Credential.CredentialSharingScope.
- Update API GetCredential: add response parameters Body.Credential.ExclusiveUserId.
- Update API GetFederatedCredentialProvider: add response parameters Body.FederatedCredentialProvider.CloudIdPProviderConfig.
- Update API ListCredentials: add request parameters CredentialSharingScopes.
- Update API ListCredentials: add response parameters Body.Credentials.$.CredentialSharingScope.
- Update API ListCredentials: add response parameters Body.Credentials.$.ExclusiveUserId.
- Update API ListFederatedCredentialProviders: add response parameters Body.FederatedCredentialProviders.$.CloudIdPProviderConfig.
- Update API ObtainCredential: add response parameters Body.Credential.CredentialSharingScope.
- Update API ObtainCredential: add response parameters Body.Credential.ExclusiveUserId.


2026-03-31 Version: 2.15.4
- Update API CreateApplication: add request parameters ApplicationOwner.
- Update API CreateApplication: add request parameters CustomFields.
- Update API GetApplication: add response parameters Body.Application.ApplicationOwner.
- Update API GetApplication: add response parameters Body.Application.CustomFields.
- Update API ListApplications: add request parameters CustomFields.
- Update API UpdateApplicationInfo: add request parameters ApplicationOwner.
- Update API UpdateApplicationInfo: add request parameters CustomFields.


2026-03-30 Version: 2.15.3
- Update API CreateCloudAccount: add request parameters CloudAccountSite.


2026-03-27 Version: 2.15.2
- Update API ListUsers: add request parameters MaxResults.
- Update API ListUsers: add request parameters NextToken.
- Update API ListUsers: add response parameters Body.MaxResults.
- Update API ListUsers: add response parameters Body.NextToken.


2026-03-27 Version: 2.15.2
- Update API ListUsers: add request parameters MaxResults.
- Update API ListUsers: add request parameters NextToken.
- Update API ListUsers: add response parameters Body.MaxResults.
- Update API ListUsers: add response parameters Body.NextToken.


2026-03-27 Version: 2.15.2
- Update API ListUsers: add request parameters MaxResults.
- Update API ListUsers: add request parameters NextToken.
- Update API ListUsers: add response parameters Body.MaxResults.
- Update API ListUsers: add response parameters Body.NextToken.


2026-03-18 Version: 2.15.0
- Support API CreateCredentialProvider.
- Support API DeleteCredentialProvider.
- Support API DisableCredentialProvider.
- Support API EnableCredentialProvider.
- Support API GetCredentialProvider.
- Support API ListCredentialProviders.
- Support API UpdateCredentialProvider.
- Support API UpdateCredentialProviderDescription.


2026-03-13 Version: 2.14.0
- Support API GenerateWebAuthnAuthenticatorRegistrationUrl.
- Update API ListCredentials: add request parameters CredentialTypes.


2026-03-13 Version: 2.14.0
- Support API GenerateWebAuthnAuthenticatorRegistrationUrl.
- Update API ListCredentials: add request parameters CredentialTypes.


2026-02-28 Version: 2.13.2
- Update API GetPasswordComplexityConfiguration: add response parameters Body.PasswordComplexityConfiguration.DisabledWeakPasswordLogin.
- Update API GetPasswordComplexityConfiguration: add response parameters Body.PasswordComplexityConfiguration.DisabledWeakPasswordLoginStartedAt.
- Update API SetPasswordComplexityConfiguration: add request parameters DisabledWeakPasswordLogin.


2026-02-27 Version: 2.13.1
- Generated python 2021-12-01 for Eiam.

2026-02-26 Version: 2.13.0
- Support API CreateCredential.
- Support API DeleteCredential.
- Support API DisableCredential.
- Support API EnableCredential.
- Support API GetCredential.
- Support API ListCredentials.
- Support API ObtainCredential.
- Support API UpdateCredential.
- Support API UpdateCredentialDescription.


2026-02-10 Version: 2.12.2
- Update API CreateApplication: add request parameters ApplicationIdentityType.
- Update API GetApplication: add response parameters Body.Application.ApplicationIdentityType.
- Update API GetAuthorizationRule: add response parameters Body.AuthorizationRule.AuthorizationRuleSubjectId.
- Update API GetAuthorizationRule: add response parameters Body.AuthorizationRule.AuthorizationRuleSubjectScope.
- Update API GetAuthorizationRule: add response parameters Body.AuthorizationRule.AuthorizationRuleSubjectType.
- Update API ListApplications: add request parameters ApplicationIdentityType.
- Update API ListApplications: add response parameters Body.Applications.$.ApplicationIdentityType.
- Update API ListAuthorizationRules: add response parameters Body.AuthorizationRules.$.AuthorizationRuleSubjectId.
- Update API ListAuthorizationRules: add response parameters Body.AuthorizationRules.$.AuthorizationRuleSubjectScope.
- Update API ListAuthorizationRules: add response parameters Body.AuthorizationRules.$.AuthorizationRuleSubjectType.
- Update API ListGroupsForResourceServer: add request parameters ResourceServerScopeId.
- Update API ListOrganizationalUnitsForResourceServer: add request parameters ResourceServerScopeId.
- Update API ListUsersForResourceServer: add request parameters ResourceServerScopeId.


2026-02-04 Version: 2.12.1
- Generated python 2021-12-01 for Eiam.

2026-02-04 Version: 2.12.0
- Support API ExecIdentityProviderMetadataUrlResolution.
- Support API GenerateOauthToken.
- Support API GetServiceQuota.
- Support API ListActionTrackEventTypes.
- Support API ListEventTypes.
- Support API RenewFreeLicenseEndTime.
- Support API SetIdentityProviderAuthnConfiguration.
- Support API SetIdentityProviderUdPushConfiguration.
- Support API SetInstanceControlConfiguration.
- Support API SetInstanceGlobalizationConfig.
- Support API SetWebAuthnConfiguration.
- Support API UnbindTotpAuthenticator.


2026-02-04 Version: 2.11.0
- Support API CheckApplicationProvisioningUserPrimaryOrganizationalUnit.
- Support API CheckInstanceForDelete.
- Support API CheckInstanceModuleStatus.
- Support API CreateCustomField.
- Support API CreateInstanceTrialLicense.
- Support API DeleteCustomField.
- Support API DisableCustomField.
- Support API EnableCustomField.
- Support API GetApplicationProvisioningUserPrimaryOrganizationalUnit.
- Support API GetCustomField.
- Support API GetIdentityProviderAdvancedConfiguration.
- Support API GetIdentityProviderStatusCheckJob.
- Support API GetIdentityProviderUdPushConfiguration.
- Support API GetInstanceControlConfiguration.
- Support API GetInstanceGlobalizationConfig.
- Support API GetInstanceModuleInfo.
- Support API GetInstanceQuota.
- Support API GetInstanceTrialStatus.


2026-01-28 Version: 2.10.0
- Support API AddApplicationToAuthorizationRule.
- Support API AddGroupToAuthorizationRule.
- Support API AddUserToAuthorizationRule.
- Support API CreateAuthorizationResource.
- Support API CreateAuthorizationRule.
- Support API DeleteAuthorizationResource.
- Support API DeleteAuthorizationRule.
- Support API DisableAuthorizationRule.
- Support API EnableAuthorizationRule.
- Support API GetAuthorizationResource.
- Support API GetAuthorizationRule.
- Support API ListApplicationsForAuthorizationRule.
- Support API ListAuthorizationResources.
- Support API ListAuthorizationRules.
- Support API ListAuthorizationRulesForApplication.
- Support API ListAuthorizationRulesForGroup.
- Support API ListAuthorizationRulesForUser.
- Support API ListGroupsForAuthorizationRule.
- Support API ListUsersForAuthorizationRule.
- Support API RemoveApplicationFromAuthorizationRule.
- Support API RemoveGroupFromAuthorizationRule.
- Support API RemoveUserFromAuthorizationRule.
- Support API UpdateAuthorizationRule.
- Support API UpdateAuthorizationRuleApplicationAttachment.
- Support API UpdateAuthorizationRuleDescription.
- Support API UpdateAuthorizationRuleGroupAttachment.
- Support API UpdateAuthorizationRuleUserAttachment.


2026-01-19 Version: 2.9.0
- Support API AuthorizeResourceServerScopesToClient.
- Support API AuthorizeResourceServerScopesToGroup.
- Support API AuthorizeResourceServerScopesToOrganizationalUnit.
- Support API AuthorizeResourceServerScopesToUser.
- Support API AuthorizeResourceServerToClient.
- Support API CreateApplicationRole.
- Support API CreateClientPublicKey.
- Support API CreateCloudAccount.
- Support API CreateCloudAccountRole.
- Support API CreateResourceServerScope.
- Support API DeleteApplicationRole.
- Support API DeleteClientPublicKey.
- Support API DeleteCloudAccount.
- Support API DeleteCloudAccountRole.
- Support API DeleteResourceServerScope.
- Support API DisableApplicationM2MClient.
- Support API DisableApplicationResourceServer.
- Support API DisableClientPublicKey.
- Support API DisableCloudAccountRole.
- Support API DisableResourceServerCustomSubject.
- Support API EnableApplicationM2MClient.
- Support API EnableApplicationResourceServer.
- Support API EnableClientPublicKey.
- Support API EnableCloudAccountRole.
- Support API EnableResourceServerCustomSubject.
- Support API GetApplicationRole.
- Support API GetClientPublicKey.
- Support API GetCloudAccount.
- Support API GetCloudAccountRole.
- Support API GetResourceServerScope.
- Support API ListApplicationRoles.
- Support API ListClientPublicKeys.
- Support API ListCloudAccountRoles.
- Support API ListCloudAccounts.
- Support API ListGroupsForResourceServer.
- Support API ListOrganizationalUnitsForResourceServer.
- Support API ListResourceServersForUser.
- Support API ListUsersForResourceServer.
- Support API RevokeResourceServerFromClient.
- Support API RevokeResourceServerScopesFromClient.
- Support API RevokeResourceServerScopesFromGroup.
- Support API RevokeResourceServerScopesFromOrganizationalUnit.
- Support API RevokeResourceServerScopesFromUser.
- Support API SetApplicationResourceServerIdentifier.
- Support API SetPrimaryClientPublicKey.
- Support API UpdateApplicationRole.
- Support API UpdateApplicationRoleDescription.
- Support API UpdateCloudAccount.
- Support API UpdateCloudAccountDescription.
- Support API UpdateCloudAccountRoleDescription.
- Support API UpdateResourceServerScope.


2026-01-06 Version: 2.8.2
- Update API AuthorizeApplicationToGroups: add request parameters ApplicationRoleId.
- Update API AuthorizeApplicationToOrganizationalUnits: add request parameters ApplicationRoleId.
- Update API AuthorizeApplicationToUsers: add request parameters ApplicationRoleId.
- Update API ListApplicationsForGroup: add response parameters Body.Applications.$.ApplicationRoles.
- Update API ListApplicationsForOrganizationalUnit: add response parameters Body.Applications.$.ApplicationRoles.
- Update API ListApplicationsForUser: add response parameters Body.Applications.$.ApplicationRoles.
- Update API ListGroupsForApplication: add request parameters ApplicationRoleId.
- Update API ListGroupsForApplication: add response parameters Body.Groups.$.ApplicationRoles.
- Update API ListOrganizationalUnitsForApplication: add request parameters ApplicationRoleId.
- Update API ListOrganizationalUnitsForApplication: add response parameters Body.OrganizationalUnits.$.ApplicationRoles.
- Update API ListUsersForApplication: add request parameters ApplicationRoleId.
- Update API ListUsersForApplication: add response parameters Body.Users.$.ApplicationRoles.
- Update API RevokeApplicationFromGroups: add request parameters ApplicationRoleId.
- Update API RevokeApplicationFromOrganizationalUnits: add request parameters ApplicationRoleId.
- Update API RevokeApplicationFromUsers: add request parameters ApplicationRoleId.


2026-01-04 Version: 2.8.1
- Update API GetApplication: add response parameters Body.Application.ApplicationCreationType.
- Update API GetApplication: add response parameters Body.Application.ResourceServerSourceType.
- Update API ListApplications: add request parameters ApplicationCreationType.
- Update API ListApplications: add response parameters Body.Applications.$.ApplicationCreationType.
- Update API ListApplications: add response parameters Body.Applications.$.ResourceServerIdentifier.
- Update API ListApplications: add response parameters Body.Applications.$.ResourceServerSourceType.
- Update API ListApplications: add response parameters Body.Applications.$.ResourceServerStatus.


2025-12-24 Version: 2.8.0
- Support API CreateIdentityProviderStatusCheckJob.
- Support API DeleteUsers.
- Support API DeleteWebAuthnAuthenticator.
- Support API DisableIdentityProviderAdvancedAbility.
- Support API DisableInternalAuthenticationSource.
- Support API EnableIdentityProviderAdvancedAbility.
- Support API EnableInternalAuthenticationSource.
- Support API GenerateDownloadUrlForSynchronizationJob.
- Support API GenerateFileImportTemplate.
- Support API GenerateUploadAuth.
- Support API SetApplicationProvisioningUserPrimaryOrganizationalUnit.


2025-12-23 Version: 2.7.1
- Update API ListUserAuthnSourceMappings: add response parameters Body.UserAuthnSourceMappings.$.ExternalData.


2025-12-16 Version: 2.7.0
- Support API GetApplicationAdvancedConfig.
- Support API UpdateApplicationAdvancedConfig.


2025-12-11 Version: 2.6.1
- Update API GetInstance: add response parameters Body.Instance.ManagedServiceCode.
- Update API GetInstance: add response parameters Body.Instance.ServiceManaged.
- Update API ListInstances: add response parameters Body.Instances.$.ManagedServiceCode.
- Update API ListInstances: add response parameters Body.Instances.$.ServiceManaged.


2025-12-09 Version: 2.6.0
- Support API UpdateApplicationSsoFormParams.


2025-12-05 Version: 2.5.2
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.DingtalkAppConfig.DingtalkLoginVersion.
- Update API UpdateIdentityProvider: add request parameters DingtalkAppConfig.DingtalkLoginVersion.


2025-11-13 Version: 2.5.1
- Update API CreateIdentityProvider: add request parameters LdapConfig.OrganizationalUnitRdn.
- Update API CreateIdentityProvider: add request parameters LdapConfig.PasswordSyncStatus.
- Update API CreateIdentityProvider: add request parameters LdapConfig.UserRdn.
- Update API CreateIdentityProvider: add request parameters UdPushConfig.PeriodicSyncConfig.
- Update API ListIdentityProviders: add request parameters Direction.


2025-11-11 Version: 2.5.0
- Support API BindUserAuthnSourceMapping.
- Support API ListUserAuthnSourceMappings.
- Support API UnbindUserAuthnSourceMapping.


2025-10-30 Version: 2.4.0
- Support API AddCustomPrivacyPoliciesToBrand.
- Support API CreateCustomPrivacyPolicy.
- Support API DeleteCustomPrivacyPolicy.
- Support API DisableCustomPrivacyPolicy.
- Support API EnableCustomPrivacyPolicy.
- Support API GetCustomPrivacyPolicy.
- Support API ListCustomPrivacyPolicies.
- Support API ListCustomPrivacyPoliciesForBrand.
- Support API RemoveCustomPrivacyPoliciesFromBrand.
- Support API UpdateCustomPrivacyPolicy.


2025-10-20 Version: 2.3.0
- Support API CreateBrand.
- Support API DeleteBrand.
- Support API DisableBrand.
- Support API EnableBrand.
- Support API GetBrand.
- Support API GetLoginRedirectApplicationForBrand.
- Support API ListBrands.
- Support API SetLoginRedirectApplicationForBrand.
- Support API UpdateBrand.
- Support API UpdateDomainBrand.


2025-10-15 Version: 2.2.0
- Support API AddApplicationAccountToUser.
- Support API CreateApplicationFederatedCredential.
- Support API CreateApplicationToken.
- Support API CreateFederatedCredentialProvider.
- Support API CreateNetworkZone.
- Support API DeleteApplicationFederatedCredential.
- Support API DeleteApplicationToken.
- Support API DeleteFederatedCredentialProvider.
- Support API DeleteNetworkZone.
- Support API DisableApplicationFederatedCredential.
- Support API DisableApplicationToken.
- Support API DisableFederatedCredentialProvider.
- Support API DisableIdentityProviderAuthn.
- Support API EnableApplicationFederatedCredential.
- Support API EnableApplicationToken.
- Support API EnableFederatedCredentialProvider.
- Support API EnableIdentityProviderAuthn.
- Support API GetApplicationFederatedCredential.
- Support API GetApplicationTemplate.
- Support API GetFederatedCredentialProvider.
- Support API GetNetworkZone.
- Support API ListApplicationAccounts.
- Support API ListApplicationAccountsForUser.
- Support API ListApplicationFederatedCredentials.
- Support API ListApplicationFederatedCredentialsForProvider.
- Support API ListApplicationSupportedProvisionProtocolTypes.
- Support API ListApplicationTokens.
- Support API ListApplicationsForGroup.
- Support API ListApplicationsForNetworkAccessEndpoint.
- Support API ListApplicationsForNetworkZone.
- Support API ListConditionalAccessPoliciesForApplication.
- Support API ListConditionalAccessPoliciesForUser.
- Support API ListFederatedCredentialProviders.
- Support API ListIdentityProvidersForNetworkAccessEndpoint.
- Support API ListNetworkZones.
- Support API ObtainApplicationToken.
- Support API RemoveApplicationAccountFromUser.
- Support API UpdateApplicationFederatedCredential.
- Support API UpdateApplicationFederatedCredentialDescription.
- Support API UpdateApplicationInfo.
- Support API UpdateApplicationTokenExpirationTime.
- Support API UpdateDomainIcpNumber.
- Support API UpdateFederatedCredentialProvider.
- Support API UpdateFederatedCredentialProviderDescription.
- Support API UpdateNetworkZone.
- Support API UpdateNetworkZoneDescription.
- Update API GetDomain: add response parameters Body.Domain.BrandId.
- Update API ListDomains: add request parameters BrandId.
- Update API ListDomains: add response parameters Body.Domains.$.BrandId.


2025-08-25 Version: 2.1.0
- Support API UpdateApplicationClientSecretExpirationTime.


2025-08-12 Version: 2.0.2
- Update API CreateApplicationClientSecret: add request parameters ExpirationTime.
- Update API GetApplicationSsoConfig: add response parameters Body.ApplicationSsoConfig.OidcSsoConfig.AllowedPublicClient.
- Update API ListApplicationClientSecrets: add response parameters Body.ApplicationClientSecrets.$.ExpirationTime.
- Update API ObtainApplicationClientSecret: add response parameters Body.ApplicationClientSecret.ExpirationTime.
- Update API SetApplicationSsoConfig: add request parameters OidcSsoConfig.AllowedPublicClient.


2025-08-06 Version: 2.0.1
- Update API GetApplicationProvisioningConfig: add response parameters Body.ApplicationProvisioningConfig.NetworkAccessEndpointId.
- Update API SetApplicationProvisioningConfig: add request parameters NetworkAccessEndpointId.


2025-07-30 Version: 2.0.0
- Update API CreateIdentityProvider: add request parameters ClientToken.
- Update API CreateIdentityProvider: add request parameters DingtalkAppConfig.EncryptKey.
- Update API CreateIdentityProvider: add request parameters DingtalkAppConfig.VerificationToken.
- Update API CreateUser: add request parameters ClientToken.
- Update API GetApplication: add response parameters Body.Application.CustomSubjectStatus.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.DingtalkAppConfig.EncryptKey.
- Update API GetIdentityProvider: add response parameters Body.IdentityProviderDetail.DingtalkAppConfig.VerificationToken.
- Update API ListApplications: delete response parameters Body.Applications.$.M2MClientStatus.
- Update API ListApplications: delete response parameters Body.Applications.$.ResourceServerIdentifier.
- Update API ListApplications: delete response parameters Body.Applications.$.ResourceServerStatus.
- Update API UpdateConditionalAccessPolicy: add request parameters ClientToken.
- Update API UpdateConditionalAccessPolicyDescription: add request parameters ClientToken.
- Update API UpdateIdentityProvider: add request parameters ClientToken.
- Update API UpdateIdentityProvider: add request parameters DingtalkAppConfig.EncryptKey.
- Update API UpdateIdentityProvider: add request parameters DingtalkAppConfig.VerificationToken.


2025-03-21 Version: 1.9.2
- Generated python 2021-12-01 for Eiam.

2025-03-20 Version: 1.9.1
- Update API CreateIdentityProvider: update param UdPullConfig.
- Update API CreateInstance: update response param.
- Update API GetIdentityProviderUdPullConfiguration: update response param.
- Update API SetIdentityProviderUdPullConfiguration: add param PeriodicSyncConfig.


2025-03-20 Version: 1.9.0
- Support API CreateConditionalAccessPolicy.
- Support API DeleteConditionalAccessPolicy.
- Support API DisableConditionalAccessPolicy.
- Support API EnableConditionalAccessPolicy.
- Support API GetConditionalAccessPolicy.
- Support API ListConditionalAccessPolicies.
- Support API ListConditionalAccessPoliciesForNetworkZone.
- Support API UpdateConditionalAccessPolicy.
- Support API UpdateConditionalAccessPolicyDescription.
- Update API CreateDomain: update response param.
- Update API CreateDomainProxyToken: update response param.
- Update API CreateNetworkAccessEndpoint: update response param.


2025-02-14 Version: 1.8.1
- Update API GetApplication: update response param.
- Update API ListApplications: add param M2MClientStatus.
- Update API ListApplications: add param ResourceServerStatus.
- Update API ListApplications: add param SsoType.
- Update API ListApplications: update response param.
- Update API ListIdentityProviders: update response param.


2025-01-15 Version: 1.8.0
- Support API GetInstanceLicense.
- Update API CreateIdentityProvider: update param LarkConfig.
- Update API GetIdentityProvider: update response param.
- Update API ListIdentityProviders: update response param.
- Update API UpdateIdentityProvider: update param LarkConfig.


2025-01-09 Version: 1.7.0
- Support API GetInstanceLicense.


2024-12-17 Version: 1.6.1
- Update API CreateIdentityProvider: add param LogoUrl.
- Update API GetIdentityProvider: update response param.
- Update API ListIdentityProviders: update response param.
- Update API ListSynchronizationJobs: add param Filters.
- Update API ListSynchronizationJobs: update response param.
- Update API RunSynchronizationJob: add param Description.
- Update API RunSynchronizationJob: add param PasswordInitialization.
- Update API RunSynchronizationJob: add param SynchronizationScopeConfig.
- Update API RunSynchronizationJob: add param UserIdentityTypes.
- Update API RunSynchronizationJob: update param TargetId.
- Update API RunSynchronizationJob: update response param.
- Update API UpdateIdentityProvider: add param LogoUrl.


2024-12-17 Version: 1.6.1
- Update API CreateIdentityProvider: add param LogoUrl.
- Update API GetIdentityProvider: update response param.
- Update API ListIdentityProviders: update response param.
- Update API ListSynchronizationJobs: add param Filters.
- Update API ListSynchronizationJobs: update response param.
- Update API RunSynchronizationJob: add param Description.
- Update API RunSynchronizationJob: add param PasswordInitialization.
- Update API RunSynchronizationJob: add param SynchronizationScopeConfig.
- Update API RunSynchronizationJob: add param UserIdentityTypes.
- Update API RunSynchronizationJob: update param TargetId.
- Update API RunSynchronizationJob: update response param.
- Update API UpdateIdentityProvider: add param LogoUrl.


2024-12-16 Version: 1.6.0
- Support API CreateIdentityProvider.
- Support API DeleteIdentityProvider.
- Support API DisableIdentityProviderUdPull.
- Support API EnableIdentityProviderUdPull.
- Support API GetIdentityProvider.
- Support API GetIdentityProviderUdPullConfiguration.
- Support API ListIdentityProviders.
- Support API SetIdentityProviderUdPullConfiguration.
- Support API UpdateIdentityProvider.
- Update API GetApplicationSsoConfig: update response param.
- Update API SetApplicationSsoConfig: add param ClientToken.
- Update API SetApplicationSsoConfig: update param SamlSsoConfig.


2024-11-06 Version: 1.5.2
- Update API GetPasswordExpirationConfiguration: update response param.
- Update API SetPasswordExpirationConfiguration: add param EffectiveAuthenticationSourceIds.


2024-11-01 Version: 1.5.1
- Generated python 2021-12-01 for Eiam.

2024-10-24 Version: 1.5.0
- Support API DeleteOrganizationalUnitChildren.
- Update API CreateOrganizationalUnit: update param OrganizationalUnitName.
- Update API GetApplication: update response param.
- Update API GetApplicationSsoConfig: update response param.
- Update API SetApplicationSsoConfig: update param SamlSsoConfig.
- Update API UpdateOrganizationalUnit: update param OrganizationalUnitName.


2024-07-30 Version: 1.4.0
- Support API GetSynchronizationJob.
- Support API ListSynchronizationJobs.
- Support API RunSynchronizationJob.


2024-05-29 Version: 1.3.3
- Update API GetApplicationProvisioningScope: update param ApplicationId.
- Update API GetApplicationProvisioningScope: update param InstanceId.
- Update API GetApplicationProvisioningScope: update response param.
- Update API GetDomain: update param DomainId.
- Update API ListGroupsForUser: update response param.
- Update API ListUsersForGroup: update response param.
- Update API SetApplicationProvisioningScope: add param GroupIds.
- Update API SetApplicationProvisioningScope: update param ApplicationId.
- Update API SetApplicationProvisioningScope: update param InstanceId.
- Update API SetApplicationProvisioningScope: update response param.


2024-03-12 Version: 1.3.2
- Update API GetUser: update response param.
- Update API ListApplications: update response param.


2023-12-21 Version: 1.3.1
- Generated python 2021-12-01 for Eiam.

2023-12-20 Version: 1.3.0
- Generated python 2021-12-01 for Eiam.

2023-09-13 Version: 1.2.0
- Generated python 2021-12-01 for Eiam.

2023-08-10 Version: 1.1.0
- Generated python 2021-12-01 for Eiam.

