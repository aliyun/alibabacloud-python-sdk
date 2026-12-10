2026-12-10 Version: 2.0.0
- Support API GetTestObjectCase.
- Support API ListFeatureDesignCases.
- Support API ListFeatureTestingReferences.
- Support API ListTestObjectCaseSets.
- Support API ListTestObjectCases.
- Support API ListTestObjectFeatures.
- Update API CreateSession: add request parameters ModelTier.
- Update API CreateSession: add request parameters ThinkingOption.
- Update API CreateSession: add response parameters Body.Data.ModelTier.
- Update API CreateSession: add response parameters Body.Data.ThinkingOption.
- Update API CreateWorkspace: add response parameters Body.Data.RuntimeStatus.
- Update API GetSession: add response parameters Body.Data.ModelTier.
- Update API GetSession: add response parameters Body.Data.ThinkingOption.
- Update API GetSession: add response parameters Body.Data.RequestedRun.ResolvedScopes.
- Update API GetTestObject: add request parameters IncludeOverviewMetrics.
- Update API GetTestObject: add response parameters Body.Data.Coverage.
- Update API GetTestObject: add response parameters Body.Data.FeatureCatalogRevision.
- Update API GetTestObject: add response parameters Body.Data.LatestTest.
- Update API GetTestObject: add response parameters Body.Data.AccessConfigs.$.ConfigId.
- Update API GetTestObject: add response parameters Body.Data.AccessConfigs.$.Revision.
- Update API GetTestObject: add response parameters Body.Data.AccessConfigs.$.TargetId.
- Update API GetTestObject: add response parameters Body.Data.AccessConfigs.$.TargetName.
- Update API GetTestObject: add response parameters Body.Data.AccessConfigs.$.TargetType.
- Update API GetTestObject: delete response parameters Body.Data.TestScope.
- Update API GetWorkspace: add request parameters RefreshRuntime.
- Update API GetWorkspace: add response parameters Body.Data.Provisioning.
- Update API GetWorkspace: add response parameters Body.Data.RuntimeStatus.
- Update API ListWorkspaces: add response parameters Body.Data.Items.$.RuntimeStatus.
- Update API ListWorkspaces: add response parameters Body.Data.Items.$.TestNetwork.
- Update API StartSessionRun: add request parameters Resources.TestObjectRefs.$.Selection.


2026-12-03 Version: 1.0.0
- Generated python 2026-11-11 for ATS.

