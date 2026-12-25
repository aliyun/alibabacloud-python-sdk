2026-12-25 Version: 2.45.2
- Update API CreateAIStaffConversation: add request parameters KnowledgeBaseId.
- Update API CreateAppChat: add request parameters MetaData.
- Update API CreateDistribution: add request parameters ClientToken.
- Update API CreateDistribution: add request parameters ExpectedWebsiteDraftVersion.
- Update API CreateDistribution: add request parameters TakeOverWebsite.
- Update API CreateDistribution: add response parameters Body.Module.Drafts.$.DraftVersion.
- Update API RetryChannelPublish: add request parameters ExpectedWebsiteDraftVersion.
- Update API RetryChannelPublish: add request parameters WebsiteId.
- Update API RewriteChannelTitle: add request parameters ExpectedWebsiteDraftVersion.
- Update API RewriteChannelTitle: add request parameters WebsiteId.
- Update API RewriteChannelTitle: add response parameters Body.Module.DraftVersion.
- Update API SaveChannelDraft: add request parameters ClearCoverImages.
- Update API SaveChannelDraft: add request parameters ExpectedWebsiteDraftVersion.
- Update API SaveChannelDraft: add request parameters WebsiteId.
- Update API TranslateChannelDraft: add request parameters ExpectedWebsiteDraftVersion.
- Update API TranslateChannelDraft: add request parameters WebsiteId.
- Update API TranslateChannelDraft: add response parameters Body.Module.DraftVersion.


2026-12-19 Version: 2.45.1
- Update API PushResourceMeasure: add request parameters UsageKey.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.AttributionType.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.SiteId.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.SourceEventId.


2026-12-18 Version: 2.45.0
- Support API GetAppTranslateConfig.
- Support API UpdateAppTranslateConfig.


2026-12-17 Version: 2.44.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-12-16 Version: 2.44.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-12-16 Version: 2.44.0
- Support API GenerateAppInstanceShareUrlForPartner.
- Update API CreateDistribution: add request parameters WebsiteId.


2026-12-16 Version: 2.43.0
- Support API AggregateAppDatabaseRecords.
- Support API BatchUpdateAppDatabaseRecords.
- Support API BatchUpsertAppDatabaseRecords.
- Support API CreateAppDatabaseRecord.
- Support API DeleteAppDatabaseRecord.
- Support API GetAppDatabaseRecord.
- Support API QueryAppDatabaseRecords.
- Support API SaveAppProductAtomic.
- Support API UpdateAppDatabaseRecord.


2026-12-15 Version: 2.42.0
- Support API CreateDesignLoginTicketForPartner.
- Support API GetAppServiceForPartner.
- Support API GetAppWebsiteRequirementAnalysisForPartner.
- Update API GetAppInstanceForPartner: add response parameters Body.Module.AppServiceList.$.Profile.DesignDeliveryVersion.


2026-12-15 Version: 2.41.0
- Support API GetImageGenerationTaskForPartner.
- Support API SubmitImageGenerationTaskForPartner.


2026-12-06 Version: 2.40.0
- Support API AddAppLoginMethod.
- Support API ListAppLoginMethods.
- Support API RemoveAppLoginMethod.
- Support API ReportGenerationTarget.
- Support API StartAppInstanceLoginForPartner.
- Support API VerifyAppInstanceLoginForPartner.
- Update API GetAppInstance: add request parameters IncludeInstanceLoginUrl.
- Update API GetAppInstanceForPartner: add response parameters Body.Module.Profile.ProductEdition.
- Update API GetAppInstanceForPartner: add response parameters Body.Module.Profile.ProductEditionRevision.


2026-11-12 Version: 2.39.0
- Generated python 2025-04-29 for WebsiteBuild.

2026-11-04 Version: 2.38.7
- Update API AllocateSupabaseForAdmin: add response parameters Body.Module.SchemaName.
- Update API AllocateSupabaseForAdmin: add response parameters Body.Module.TenantMode.
- Update API GetAppSupabaseInstance: add response parameters Body.Module.SchemaName.
- Update API GetAppSupabaseInstance: add response parameters Body.Module.TenantMode.
- Update API QuerySupabaseInstanceInfoForAdmin: add response parameters Body.Module.SchemaName.
- Update API QuerySupabaseInstanceInfoForAdmin: add response parameters Body.Module.TenantMode.


2026-10-26 Version: 2.38.6
- Generated python 2025-04-29 for WebsiteBuild.

2026-10-15 Version: 2.38.4
- Update API BatchCheckResourceMeasure: add response parameters Body.Module.Results.DesiredTotal.
- Update API BatchCheckResourceMeasure: add response parameters Body.Module.Results.Limit.
- Update API BatchCheckResourceMeasure: add response parameters Body.Module.Results.UpgradeAvailable.
- Update API CheckResourceMeasure: add request parameters DesiredTotal.
- Update API CheckResourceMeasure: add response parameters Body.Module.DesiredTotal.
- Update API CheckResourceMeasure: add response parameters Body.Module.Limit.
- Update API CheckResourceMeasure: add response parameters Body.Module.UpgradeAvailable.


2026-09-09 Version: 2.38.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-09-08 Version: 2.38.1
- Update API CreateDistribution: add response parameters Body.Module.Drafts.$.ChannelAccountName.
- Update API ReportChannelPublishResult: add request parameters ChannelAccountName.
- Update API RewriteChannelTitle: add response parameters Body.Module.ChannelAccountName.
- Update API SaveChannelDraft: add request parameters ChannelAccountName.
- Update API SaveChannelDraft: add request parameters WebsiteNavName.
- Update API TranslateChannelDraft: add response parameters Body.Module.ChannelAccountName.


2026-08-28 Version: 2.38.0
- Support API CreateDistribution.
- Support API DeleteAppSceneRecipient.
- Support API ReportChannelPublishResult.
- Support API RetryChannelPublish.
- Support API RewriteChannelTitle.
- Support API SaveChannelDraft.
- Support API TranslateChannelDraft.
- Update API ListAppInstanceDomains: add request parameters StatusQueryMode.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.IcpFilingStatus.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.Offline.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.DeployType.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.DomainType.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.IcpFilingStatus.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Offline.
- Update API ListAppInstances: add request parameters QueryMode.
- Update API QueryMaterialTaskList: add request parameters BizGroupId.
- Update API SubmitMaterialTask: add request parameters BizGroupId.
- Update API SubmitMaterialTask: add response parameters Body.Module.BizGroupId.
- Update API UploadMaterialFile: add request parameters OssKey.


2026-08-26 Version: 2.37.3
- Update API ListAppTemplates: add request parameters OrderColumn.
- Update API ListAppTemplates: add request parameters OrderType.
- Update API ListAppTemplates: add response parameters Body.Module.Data.$.IsRecommended.
- Update API ListAppTemplates: add response parameters Body.Module.Next.IsRecommended.


2026-08-13 Version: 2.37.2
- Update API BindAppDomain: add request parameters DomainType.
- Update API ListAppInstanceDomains: add request parameters DomainType.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.DeployType.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.DomainType.
- Update API ReconnectAppChat: add request parameters LatestMessageCreateTime.


2026-08-07 Version: 2.37.0
- Support API QueryInspirationBalanceForPartner.


2026-07-27 Version: 2.36.0
- Support API UploadMaterialFileForAdmin.


2026-07-27 Version: 2.35.0
- Support API CreateAppPlugin.
- Support API DeleteAppPlugin.
- Support API GetAppPlugin.
- Support API InstallAppPlugin.
- Support API ListAppPluginFiles.
- Support API ListAppPluginVersions.
- Support API ListMarketplaceAppPlugins.
- Support API ListMyAppPlugins.
- Support API ListMyInstalledAppPlugins.
- Support API RollbackAppPluginVersion.
- Support API UninstallAppPlugin.
- Support API UpdateAppPlugin.
- Support API UploadAppPluginVersion.


2026-07-20 Version: 2.34.0
- Support API AssignRbacUserRole.
- Support API CreateRbacOrgUnit.
- Support API CreateRbacPermission.
- Support API DeleteRbacOrgUnit.
- Support API DeleteRbacPermission.
- Support API QueryRbacRole.
- Support API QueryRbacRolePermissions.
- Support API QueryRbacUserRoles.
- Support API RevokeRbacUserRole.
- Support API UpdateRbacOrgUnit.


2026-07-19 Version: 2.33.0
- Support API CreateRbacRole.
- Support API DeleteRbacRole.
- Support API ExportRbacConfig.
- Support API ListRbacOrgTree.
- Support API ListRbacPermissions.
- Support API ListRbacRoleHierarchy.
- Support API ListRbacRoles.
- Support API RemoveRbacRoleHierarchy.
- Support API SetRbacRoleHierarchy.
- Support API UpdateRbacRole.


2026-07-13 Version: 2.32.1
- Update API CreateAppInstanceTicket: add request parameters Role.
- Update API UpdateAppSeoStatus: add request parameters SeIndexStatus.


2026-07-13 Version: 2.32.1
- Update API CreateAppInstanceTicket: add request parameters Role.
- Update API UpdateAppSeoStatus: add request parameters SeIndexStatus.


2026-07-10 Version: 2.32.0
- Support API AuthorizeAppProxyOps.


2026-07-08 Version: 2.31.3
- Generated python 2025-04-29 for WebsiteBuild.

2026-07-07 Version: 2.31.2
- Update API BindAppDomain: add response parameters Body.Module.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.Migration.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Migration.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Ownership.RootDomain.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Verification.VerificationStatusCode.


2026-07-07 Version: 2.31.2
- Update API BindAppDomain: add response parameters Body.Module.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.Migration.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.DnsConflict.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Migration.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Ownership.RootDomain.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Verification.VerificationStatusCode.


2026-06-30 Version: 2.31.1
- Update API GrantPromotionOfferForPartner: add request parameters ActivityCode.


2026-06-29 Version: 2.31.0
- Support API CreateInspiration.


2026-06-26 Version: 2.30.0
- Support API GrantPromotionOfferForPartner.
- Support API ListPromotionActivitiesForPartner.
- Support API ListPromotionOfferRecordsForPartner.
- Update API GetAppRecommendedCommodities: add response parameters Body.Module.Commodities.$.ActionType.
- Update API GetAppRecommendedCommodities: add response parameters Body.Module.Commodities.$.Description.
- Update API GetAppRecommendedCommodities: add response parameters Body.Module.Commodities.$.RecommendType.
- Update API GetAppRecommendedCommodities: add response parameters Body.Module.Commodities.$.Title.


2026-06-24 Version: 2.29.0
- Support API OfflineAppInstance.
- Support API OnlineAppInstance.
- Update API ListAppInstances: add request parameters BizIds.


2026-06-17 Version: 2.28.1
- Update API NotifyAppNotificationForAdmin: add request parameters Payload.


2026-06-16 Version: 2.28.0
- Support API CheckAppVerifyCode.
- Support API CreateAppNotificationScene.
- Support API DeleteAppNotificationScene.
- Support API NotifyAppNotificationForAdmin.


2026-06-10 Version: 2.27.2
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.RecordKey.


2026-06-10 Version: 2.27.1
- Update API GetAppCodeWorkspaceDetail: add response parameters Body.Module.CommitHash.
- Update API GetAppPublishStatus: add response parameters Body.Module.Subchannel.
- Update API ListAppPublishHistory: add request parameters PublishEnv.
- Update API ListAppPublishHistory: add request parameters Subchannel.
- Update API ListAppPublishHistory: add response parameters Body.Module.History.$.CommitHash.
- Update API ListAppPublishHistory: add response parameters Body.Module.History.$.Subchannel.
- Update API QueryInspirationAccountDetails: add response parameters Body.Module.Data.$.BalanceStr.
- Update API QueryInspirationAccountDetails: add response parameters Body.Module.Data.$.InitQuotaStr.
- Update API QueryInspirationAccountDetails: add response parameters Body.Module.Next.BalanceStr.
- Update API QueryInspirationAccountDetails: add response parameters Body.Module.Next.InitQuotaStr.
- Update API QueryInspirationBalance: add response parameters Body.Module.RemainingStr.
- Update API QueryInspirationBalance: add response parameters Body.Module.TotalQuotaStr.
- Update API QueryInspirationBalance: add response parameters Body.Module.TotalUsedStr.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.AmountStr.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Data.$.ConsumeType.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Next.AmountStr.
- Update API QueryInspirationConsumeRecords: add response parameters Body.Module.Next.ConsumeType.


2026-06-09 Version: 2.27.0
- Support API ConfirmAppInstance.
- Support API DeleteAppFile.
- Support API GetOssUploadPolicy.
- Support API GetTempDownloadUrl.
- Update API ListAppPublishHistory: add request parameters DeployChannel.
- Update API UpdateAppSeoStatus: add request parameters SeAuthInfo.


2026-06-08 Version: 2.26.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-05 Version: 2.26.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-05 Version: 2.26.0
- Support API GetMiniAppAuthUrl.
- Support API GetMiniAppBinding.
- Support API GetMiniAppBindingForAdmin.
- Support API UpdateMiniAppBinding.


2026-06-05 Version: 2.25.3
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-05 Version: 2.25.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-05 Version: 2.25.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-04 Version: 2.25.0
- Support API CreateAppLlmApiKeyForPartner.


2026-06-04 Version: 2.24.3
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-04 Version: 2.24.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-04 Version: 2.24.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-06-04 Version: 2.24.0
- Support API CopyAppPluginConfig.
- Support API CreateAppChat.
- Support API DeleteAppInstanceFile.
- Support API DeleteAppSupabaseSecrets.
- Support API GetAppCodeWorkspaceDetail.
- Support API GetAppConversation.
- Support API GetAppConversationLockStatus.
- Support API GetAppDatabaseTableSchemas.
- Support API GetAppFileContent.
- Support API GetAppInstanceEntitlement.
- Support API GetAppInstanceTempShortUrl.
- Support API GetAppPublishStatus.
- Support API GetAppRequirement.
- Support API GetAppSandboxPreviewUrl.
- Support API GetAppSeoStatus.
- Support API GetAppSeoTrends.
- Support API GetAppSitemap.
- Support API GetAppSupabaseAuthConfig.
- Support API GetAppSupabaseInstance.
- Support API GetAppSupabaseSecrets.
- Support API GetAppTemplate.
- Support API GetAppWorkspaceDirectory.
- Support API ListAppChatMessages.
- Support API ListAppConversationMessages.
- Support API ListAppConversations.
- Support API ListAppPluginConfigs.
- Support API ListAppPlugins.
- Support API ListAppPublishHistory.
- Support API ListAppTemplateDicts.
- Support API ListAppTemplates.
- Support API ListIsvPaymentPluginConfigs.
- Support API OperateAppTemplateLike.
- Support API PublishAppInstance.
- Support API ReconnectAppChat.
- Support API RenewAppSandbox.
- Support API RollbackAppCodeSnapshot.
- Support API RollbackAppInstancePublish.
- Support API SaveAppRequirement.
- Support API SaveAppSupabaseSecrets.
- Support API SubmitAppSeoIndex.
- Support API SwitchAppConversation.
- Support API UpdateAppChatMessage.
- Support API UpdateAppCode.
- Support API UpdateAppFile.
- Support API UpdateAppInstance.
- Support API UpdateAppSeoStatus.
- Support API UpdateAppSupabaseAuthConfig.
- Support API UpdateAppSupabaseSecret.
- Support API UploadAppSiteValidationFile.


2026-06-03 Version: 2.23.1
- Update API CreateAppInstance: add request parameters CreateAction.
- Update API CreateAppInstance: add request parameters Description.
- Update API CreateAppInstance: add request parameters Name.
- Update API CreateAppInstance: add request parameters Version.
- Update API ListAppInstances: add response parameters Body.StartPosition.


2026-05-27 Version: 2.23.0
- Support API GetAIStaffPreviewUrl.


2026-05-27 Version: 2.22.2
- Generated python 2025-04-29 for WebsiteBuild.

2026-05-26 Version: 2.22.1
- Update API AllocateSupabaseForAdmin: add request parameters Env.
- Update API OperateSupabaseForAdmin: add request parameters Env.
- Update API QuerySupabaseAuthConfigsForAdmin: add request parameters Env.
- Update API QuerySupabaseConfigsForAdmin: add request parameters Env.


2026-05-19 Version: 2.22.0
- Support API CreateAIStaffChat.
- Support API CreateAIStaffConversation.
- Support API ListAIStaffChatEvents.
- Support API ListAIStaffChatMessages.


2026-05-19 Version: 2.21.0
- Support API GetLlmProxyConfigForAdmin.


2026-05-13 Version: 2.20.2
- Update API ListAppInstanceDomains: add request parameters DomainKeyword.


2026-04-20 Version: 2.20.1
- Update API GetAppInstanceForPartner: add response parameters Body.Module.AppServiceList.$.Profile.UpgradeStatus.
- Update API GetAppInstanceForPartner: add response parameters Body.Module.Profile.UpgradeStatus.
- Update API GetAppInstanceForPartner: add response parameters Body.Module.RelatedInstanceList.$.Profile.UpgradeStatus.


2026-04-04 Version: 2.20.0
- Support API CheckUserResourceMeasure.
- Support API CreateAppAssistantAgent.
- Support API CreateAppAssistantAgentSsoLogin.
- Support API ListAppAssistantAgents.


2026-03-27 Version: 2.19.1
- Update API GetAppRecommendedCommodities: add request parameters Extend.


2026-03-25 Version: 2.19.0
- Support API EditPluginConfig.
- Update API QueryInspirationAccountDetails: add response parameters Body.Module.Data.$.Status.


2026-03-12 Version: 2.18.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-03-11 Version: 2.18.0
- Support API GetAppInstanceForAdmin.


2026-03-10 Version: 2.17.1
- Update API GetAppRecommendedCommodities: add request parameters ResourceConditions.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Data.$.Qualification.
- Update API ListAppInstanceDomains: add response parameters Body.Module.Next.Qualification.


2026-03-06 Version: 2.17.0
- Support API QuerySupabaseAuthConfigsForAdmin.
- Support API QuerySupabaseConfigsForAdmin.


2026-03-06 Version: 2.16.0
- Support API GetAppInstanceForPartner.
- Support API ListAppCommoditySpecificationsV2ForPartner.


2026-03-05 Version: 2.15.0
- Support API BatchCheckResourceMeasure.
- Support API CheckResourceMeasure.
- Support API CreateAppTokenService.
- Support API GetAppRecommendedCommodities.
- Support API GetAppTokenService.
- Support API PushResourceMeasure.
- Support API QueryInspirationAccountDetails.
- Support API QueryInspirationBalance.
- Support API QueryInspirationConsumeRecords.


2026-03-04 Version: 2.14.0
- Support API ListAppCommoditySpecificationsForPartner.


2026-03-03 Version: 2.13.0
- Support API AllocateSupabaseForAdmin.
- Support API OperateSupabaseForAdmin.
- Update API QuerySupabaseInstanceInfoForAdmin: add request parameters OrderColumn.
- Update API QuerySupabaseInstanceInfoForAdmin: add request parameters OrderType.
- Update API QuerySupabaseInstanceInfoForAdmin: add request parameters PageNum.
- Update API QuerySupabaseInstanceInfoForAdmin: add request parameters PageSize.


2026-02-28 Version: 2.12.0
- Support API GetAppPluginConfig.


2026-02-28 Version: 2.11.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-02-26 Version: 2.11.0
- Support API QuerySupabaseInstanceInfoForAdmin.


2026-02-26 Version: 2.10.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-02-08 Version: 2.10.0
- Support API CreateMaterialDirectory.
- Support API DeleteMaterialDirectory.
- Support API DeleteMaterialTask.
- Support API ExportMaterialFile.
- Support API ModifyMaterialDirectory.
- Support API ModifyMaterialFile.
- Support API ModifyMaterialFileStatus.
- Support API MoveMaterialDirectory.
- Support API MoveMaterialFile.
- Support API QueryMaterialDirectoryTree.
- Support API QueryMaterialFileDetail.
- Support API QueryMaterialFileList.
- Support API QueryMaterialFileSummaryInfo.
- Support API QueryMaterialTaskDetail.
- Support API QueryMaterialTaskList.
- Support API SubmitMaterialTask.
- Support API UploadMaterialFile.


2026-02-04 Version: 2.9.0
- Support API IntrospectAppInstanceTicketForPreview.


2026-01-19 Version: 2.8.3
- Update API RefundAppInstanceForPartner: add request parameters ClientToken.


2026-01-17 Version: 2.8.2
- Update API CreateAppInstance: add request parameters ResourceGroupId.
- Update API CreateAppInstance: add request parameters Tags.


2026-01-15 Version: 2.8.1
- Generated python 2025-04-29 for WebsiteBuild.

2026-01-15 Version: 2.8.0
- Support API RefundAppInstanceForPartner.


2026-01-15 Version: 2.7.3
- Generated python 2025-04-29 for WebsiteBuild.

2026-01-14 Version: 2.7.2
- Update API CreateAppInstance: add response parameters Body.Module.SiteHost.


2025-12-24 Version: 2.7.1
- Generated python 2025-04-29 for WebsiteBuild.

2025-12-19 Version: 2.7.0
- Support API CreateAppInstance.
- Support API CreateAppInstanceTicket.
- Support API GetAppInstance.
- Support API ListAppInstances.
- Support API ModifyAppInstanceSpec.
- Support API RefreshAppInstanceTicket.
- Support API RenewAppInstance.


2025-11-06 Version: 2.6.1
- Generated python 2025-04-29 for WebsiteBuild.

2025-11-06 Version: 2.6.0
- Support API DispatchConsoleAPIForPartner.
- Support API GetUserAccessTokenForPartner.


2025-09-19 Version: 2.5.0
- Support API BindAppDomain.
- Support API DeleteAppDomainCertificate.
- Support API DeleteAppDomainRedirect.
- Support API DescribeAppDomainDnsRecord.
- Support API ListAppDomainRedirectRecords.
- Support API ListAppInstanceDomains.
- Support API SetAppDomainCertificate.
- Support API UnbindAppDomain.


2025-09-12 Version: 2.4.0
- Support API GetDomainInfoForPartner.


2025-09-09 Version: 2.3.0
- Support API GetIcpFilingInfoForPartner.
- Support API GetUserTmpIdentityForPartner.


2025-08-01 Version: 2.2.0
- Support API SearchImage.


2025-07-23 Version: 2.1.0
- Support API SyncAppInstanceForPartner.


2025-07-10 Version: 2.0.0
- Update API CreateLogoTask: add request parameters LogoVersion.
- Update API CreateLogoTask: delete request parameters Version.


2025-06-25 Version: 1.2.1
- Generated python 2025-04-29 for WebsiteBuild.

2025-06-24 Version: 1.2.0
- Support API CreateLogoTask.
- Support API GetCreateLogoTask.


2025-06-12 Version: 1.1.0
- Support API OperateAppInstanceForPartner.


2025-05-24 Version: 1.0.0
- Generated python 2025-04-29 for WebsiteBuild.

