2026-12-30 Version: 2.4.0
- Support API QueryPayAsYouGoQuotaRule.
- Support API SetPayAsYouGoQuotaRule.


2026-12-24 Version: 2.3.0
- Support API DisableTelemetry.
- Support API EnableTelemetry.
- Support API GetTelemetrySettings.
- Support API GetTelemetryStoreInstance.
- Support API InitTelemetryStoreInstance.
- Update API CreateTokenPlanKey: add request parameters Name.
- Update API CreateTokenPlanKey: add response parameters Body.Data.KeyType.
- Update API CreateTokenPlanKey: add response parameters Body.Data.Name.
- Update API CreateTokenPlanKey: add response parameters Body.Data.ParentApiKeyId.
- Update API ListOrganizationMembers: add response parameters Body.Data.$.ApiKeyCount.
- Update API RotateTokenPlanKey: add response parameters Body.Data.KeyType.
- Update API RotateTokenPlanKey: add response parameters Body.Data.ParentApiKeyId.


2026-11-19 Version: 2.2.5
- Update API GetSubscriptionSeatDetails: add request parameters InstanceCode.


2026-10-30 Version: 2.2.4
- Generated python 2026-02-10 for ModelStudio.

2026-10-19 Version: 2.2.3
- Update API ListModelLimits: add response parameters Body.limits.$.workspaceId.
- Update API ListModels: add response parameters Body.models.$.prices.$.prices.$.timeBand.


2026-09-07 Version: 2.2.2
- Update API GetApiKey: add response parameters Body.apiKey.workspaceName.
- Update API ListApiKeys: add response parameters Body.apiKeys.$.workspaceName.


2026-08-28 Version: 2.2.1
- Update API ListOrganizationMembers: add response parameters Body.Data.$.PackLimitInfo.
- Update API ListOrganizationMembers: add response parameters Body.Data.$.SubscriptionInfo.


2026-08-27 Version: 2.2.0
- Support API GetBillingOverview.
- Support API GetBillingTrend.


2026-08-11 Version: 2.1.0
- Support API ListModelLimits.
- Support API ListModelPermissions.
- Support API ListModels.
- Support API UpdateModelLimits.
- Support API UpdateModelPermissions.


2026-07-01 Version: 2.0.2
- Generated python 2026-02-10 for ModelStudio.

2026-06-30 Version: 2.0.1
- Update API CreateApiKey: add request parameters auth.modelAccessScope.
- Update API GetApiKey: add response parameters Body.apiKey.auth.modelAccessScope.
- Update API ListApiKeys: add response parameters Body.apiKeys.$.auth.modelAccessScope.
- Update API UpdateApiKey: add request parameters auth.modelAccessScope.


2026-06-29 Version: 2.0.0
- Support API BatchRevokeSeats.
- Support API CreateTokenPlanInviteLink.
- Support API GetOrganization.
- Support API GetOrganizationMemberSeatStats.
- Support API GetSubscriptionStats.
- Support API GetTokenPlanAccountDetail.
- Support API GetTokenPlanInviteLink.
- Support API GetTokenPlanOrgInviteConfig.
- Support API ListOrganizationMembers.
- Support API ListSubscriptionSharedPackages.
- Support API RemoveOrganizationMember.
- Support API RevokeTokenPlanInviteLink.
- Support API RotateTokenPlanKey.
- Support API SetTokenPlanOrgInviteConfig.
- Support API UpdateOrganization.
- Support API UpdateOrganizationMember.
- Update API AddOrganizationMember: delete request parameters CallerUacAccountId.
- Update API AddOrganizationMember: delete request parameters NamespaceId.
- Update API AddOrganizationMember: delete request parameters OrgId.
- Update API BatchAssignSeats: delete request parameters AccountIdsStr.
- Update API BatchAssignSeats: delete request parameters CallerUacAccountId.
- Update API BatchAssignSeats: delete request parameters NamespaceId.
- Update API BatchAssignSeats: delete request parameters WorkspaceId.
- Update API CreateTokenPlanKey: delete request parameters CallerUacAccountId.
- Update API CreateTokenPlanKey: delete request parameters NamespaceId.
- Update API CreateTokenPlanKey: delete request parameters WorkspaceId.
- Update API GetSubscriptionSeatDetails: delete request parameters CallerUacAccountId.
- Update API GetSubscriptionSeatDetails: delete request parameters NamespaceId.
- Update API GetSubscriptionSeatDetails: delete request parameters StatusListStr.
- Update API ListApiKeys: add request parameters order.
- Update API ListApiKeys: add request parameters orderBy.


2026-06-18 Version: 1.3.0
- Support API AddOrganizationMember.
- Support API BatchAssignSeats.
- Support API CreateTokenPlanKey.
- Support API GetSubscriptionSeatDetails.


2026-06-05 Version: 1.2.0
- Support API DeleteWorkspace.


2026-05-22 Version: 1.1.0
- Support API DisableApiKey.
- Support API EnableApiKey.
- Support API ResetApiKey.
- Update API CreateApiKey: add request parameters auth.
- Update API GetApiKey: add response parameters Body.apiKey.auth.
- Update API ListApiKeys: add response parameters Body.apiKeys.$.auth.
- Update API UpdateApiKey: add request parameters auth.


2026-04-27 Version: 1.0.1
- Update API CreateWorkspace: add request parameters serviceSite.
- Update API ListWorkspaces: add request parameters workspaceId.


2026-03-31 Version: 1.0.0
- Generated python 2026-02-10 for ModelStudio.

