2026-12-09 Version: 5.3.0
- Support API CreateAIResource.
- Support API DescribeAIResource.


2026-10-28 Version: 5.1.4
- Update API DescribeDBInstances: add response parameters Body.Items.$.TdeEnabled.


2026-08-25 Version: 5.1.2
- Update API DescribeAllDBInstanceClass: add request parameters DBInstanceId.


2026-08-03 Version: 5.1.1
- Update API CreateDBInstance: add request parameters FEClassCode.
- Update API CreateDBInstance: add request parameters FENodeCount.
- Update API DescribeDBInstanceAttribute: add response parameters Body.FEClusterList.


2026-07-28 Version: 5.1.0
- Support API DescribeProfile.
- Support API DescribeQueryExplain.
- Support API DescribeSlowQueryStats.
- Support API DescribeTableSchema.
- Update API DescribeDBInstanceAttribute: add response parameters Body.CanUpgradeVersionCommunityMap.
- Update API DescribeDBInstanceAttribute: add response parameters Body.CommunityVersion.
- Update API DescribeDBInstanceAttribute: add response parameters Body.MCPServerServiceStatus.
- Update API DescribeDBInstances: add response parameters Body.Items.$.FEClusterList.


2026-04-21 Version: 5.0.4
- Update API DescribeDBInstanceAttribute: add response parameters Body.LangfuseInstanceIds.


2026-04-08 Version: 5.0.3
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelBearerToken.
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelGrafanaServiceStatus.


2026-04-08 Version: 5.0.3
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelBearerToken.
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelGrafanaServiceStatus.


2026-04-08 Version: 5.0.3
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelBearerToken.
- Update API DescribeDBInstanceAttribute: add response parameters Body.OTelGrafanaServiceStatus.


2026-01-19 Version: 5.0.2
- Update API CreateDBInstance: add request parameters ConfigPatternType.
- Update API DescribeDBInstanceAttribute: add response parameters Body.ConfigPatternType.


2026-01-09 Version: 5.0.1
- Update API DescribeDBInstances: add request parameters ResourceOwnerId.


2026-01-06 Version: 5.0.0
- Update API DescribeDBInstances: delete request parameters ResourceOwnerId.


2025-12-19 Version: 4.5.0
- Support API DescribeVSwitches.
- Support API DescribeZones.
- Support API UpgradeDBInstanceDeployScheme.


2025-12-08 Version: 4.4.0
- Support API CreateVirtualCluster.
- Support API DeleteVirtualCluster.
- Support API ModifyVirtualCluster.


2025-11-13 Version: 4.3.4
- Update API DescribeDBInstanceAttribute: add response parameters Body.VirtualClusterList.


2025-10-10 Version: 4.3.3
- Update API DescribeDBInstanceAttribute: add response parameters Body.SecGroupConnValid.


2025-07-30 Version: 4.3.1
- Update API CreateDBCluster: add request parameters ClusterNodeCount.
- Update API CreateDBCluster: add request parameters ClusterNodeType.
- Update API CreateDBCluster: add request parameters ScaleMax.
- Update API CreateDBCluster: add request parameters ScaleMin.
- Update API CreateDBInstance: add request parameters ClusterNodeCount.
- Update API CreateDBInstance: add request parameters ClusterNodeType.
- Update API CreateDBInstance: add request parameters ScaleMax.
- Update API CreateDBInstance: add request parameters ScaleMin.
- Update API DescribeDBInstanceAttribute: add response parameters Body.Serverless.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ClusterNodeCount.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ClusterNodeType.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ScaleMax.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ScaleMin.
- Update API DescribeDBInstances: add response parameters Body.Items.$.Serverless.
- Update API GetCreateBEClusterInquiry: add response parameters Body.Data.PricingRules.
- Update API GetModifyBEClusterInquiry: add response parameters Body.Data.PricingRules.
- Update API ModifyDBCluster: add request parameters ClusterNodeCount.
- Update API ModifyDBCluster: add request parameters ClusterNodeType.
- Update API ModifyDBCluster: add request parameters ScaleMax.
- Update API ModifyDBCluster: add request parameters ScaleMin.


2025-05-12 Version: 4.3.0
- Support API CreateDBClusterBinding.
- Support API DeleteDBClusterBinding.
- Update API CreateDBInstance: add request parameters AddVPCIPs.
- Update API GetModifyBEClusterInquiry: add request parameters ModifyClusterChargeType.
- Update API GetModifyBEClusterInquiry: add response parameters Body.Data.RefundAmount.


2025-04-08 Version: 4.2.1
- Update API CreateDBInstance: add request parameters DeployScheme.
- Update API CreateDBInstance: add request parameters MultiZone.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DeployScheme.
- Update API DescribeDBInstanceAttribute: add response parameters Body.MultiZone.
- Update API DescribeDBInstanceAttribute: add response parameters Body.VSwitchId.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ClusterBinding.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.SubDomain.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.VSwitchId.
- Update API DescribeDBInstanceAttribute: add response parameters Body.DBClusterList.$.ZoneId.
- Update API DescribeDBInstances: add response parameters Body.Items.$.DeployScheme.
- Update API DescribeDBInstances: add response parameters Body.Items.$.EngineMinorVersion.
- Update API DescribeDBInstances: add response parameters Body.Items.$.MultiZone.


2025-03-10 Version: 4.2.0
- Support API DescribeRegions.
- Update API ModifyDBClusterConfig: add param ParallelOperation.
- Update API RestartDBCluster: add param ParallelOperation.
- Update API UpgradeDBInstanceEngineVersion: add param ParallelOperation.


2025-01-03 Version: 4.1.2
- Update API DescribeDBClusterConfigChangeLogs: update param ConfigKey.


2024-12-18 Version: 4.1.1
- Generated python 2023-05-22 for selectdb.

2024-12-18 Version: 4.1.0
- Support API CreateElasticRule.
- Support API DeleteElasticRule.
- Support API DescribeElasticRules.
- Support API EnDisableScalingRules.
- Support API ModifyElasticRule.


2024-12-02 Version: 4.0.1
- Update API DescribeDBInstanceAttribute: update response param.


2024-11-14 Version: 4.0.0
- Support API DescribeAllDBInstanceClass.
- Support API DescribeDBClusterConfig.
- Support API DescribeDBClusterConfigChangeLogs.
- Support API GetCreateBEClusterInquiry.
- Support API GetModifyBEClusterInquiry.
- Support API ModifyDBClusterConfig.
- Update API CreateDBCluster: delete param ResourceGroupId.
- Update API CreateDBCluster: update response param.
- Update API CreateDBInstance: add param Tag.
- Update API DescribeDBInstanceAttribute: update response param.
- Update API DescribeDBInstances: add param Tag.
- Update API DescribeDBInstances: update response param.
- Update API ModifyDBCluster: add param CacheSize.


2024-05-15 Version: 3.1.0
- Support API DescribeDBClusterConfig.
- Support API DescribeDBClusterConfigChangeLogs.
- Support API GetCreateBEClusterInquiry.
- Support API GetModifyBEClusterInquiry.
- Support API ModifyDBClusterConfig.


2024-03-15 Version: 3.0.1
- Update API DescribeDBInstanceAttribute: update response param.


2024-01-15 Version: 3.0.0
- Generated python 2023-05-22 for selectdb.

2024-01-05 Version: 2.0.0
- Generated python 2023-05-22 for selectdb.

2023-10-13 Version: 1.1.0
- Generated python 2023-05-22 for selectdb.

2023-10-12 Version: 1.0.0
- Generated python 2023-05-22 for selectdb.

