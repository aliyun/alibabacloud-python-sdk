2026-12-09 Version: 2.3.0
- Support API ArchiveAgentSession.
- Support API CreateAgentSession.
- Support API DeleteAgentSession.
- Support API GenerateAgentFileDownloadLink.
- Support API GetAgentSession.
- Support API GetBdrcAgentService.
- Support API InterruptAgentSession.
- Support API ListAgentEvents.
- Support API ListAgentSessions.
- Support API ListAgentSkills.
- Support API OpenBdrcAgentService.
- Support API SendAgentMessage.
- Support API StreamAgentEvents.
- Support API SubmitAgentToolResult.
- Support API UpdateAgentSession.


2026-08-08 Version: 2.2.0
- Support API EnableCrossAccountManagement.
- Support API ListCrossAccounts.
- Support API PrecheckResourceCount.
- Support API UpdateCrossAccounts.


2026-08-07 Version: 2.1.0
- Support API DescribeRegions.


2026-07-13 Version: 2.0.0
- Support API CreateProtectionPolicy.
- Support API CreateResourceCategory.
- Support API DeleteProtectionPolicy.
- Support API DeleteResourceCategory.
- Support API DescribeProductDataRedundancyTypeStat.
- Support API GetMessage.
- Support API GetProtectionPolicy.
- Support API GetResourceCategory.
- Support API ListMessages.
- Support API ListProtectionPolicies.
- Support API ListProtectionPolicyApplications.
- Support API ListResourceCategories.
- Support API UpdateProtectionPolicy.
- Support API UpdateResourceCategory.
- Update API DescribeCheckDetails: add response parameters Body.Data.Content.$.ResourceOwnerId.
- Update API DescribeProducts: add request parameters ProductType.
- Update API DescribeProducts: add request parameters ResourceCategoryId.
- Update API DescribeProducts: add request parameters ResourceOwnerIds.
- Update API DescribeProducts: add request parameters ResourceRegionId.
- Update API DescribeProducts: add response parameters Body.Data.Content.$.WaitForCheckResourceCount.
- Update API DescribeProducts: add request The number of query or body parameters has changed from zero to many.
- Update API DescribeResources: add request parameters DataRedundancyType.
- Update API DescribeResources: add request parameters ResourceArn.
- Update API DescribeResources: add request parameters ResourceCategoryId.
- Update API DescribeResources: add request parameters ResourceOwnerIds.
- Update API DescribeResources: add request parameters ResourceRegionId.
- Update API DescribeResources: add request parameters StorageClass.
- Update API DescribeResources: add response parameters Body.Data.Content.$.DataRedundancyType.
- Update API DescribeResources: add response parameters Body.Data.Content.$.ResourceOwnerId.
- Update API DescribeResources: add response parameters Body.Data.Content.$.StorageClass.
- Update API DescribeRules: add request parameters ResourceCategoryId.
- Update API DescribeRules: add request parameters ResourceOwnerIds.
- Update API DescribeRules: add request parameters ResourceRegionId.
- Update API DescribeTask: add response parameters Body.Data.TaskResult.
- Update API DescribeTasks: add request parameters TaskType.
- Update API DescribeTasks: add response parameters Body.Data.Content.$.TaskResult.
- Update API DescribeTopRiskyResources: add request parameters ResourceCategoryId.
- Update API DescribeTopRiskyResources: add request parameters ResourceOwnerIds.
- Update API DescribeTopRiskyResources: add response parameters Body.Data.Content.$.DataRedundancyType.
- Update API DescribeTopRiskyResources: add response parameters Body.Data.Content.$.ResourceOwnerId.
- Update API DescribeTopRiskyResources: add response parameters Body.Data.Content.$.StorageClass.


2024-10-09 Version: 1.0.0
- Generated python 2023-08-08 for BDRC.

