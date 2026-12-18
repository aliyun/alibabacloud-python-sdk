2026-12-18 Version: 5.13.0
- Support API DescribeJobPerformance.
- Update API ListJobStep: add response parameters Body.JobSteps.$.DestConnForUser.
- Update API ListJobStep: add response parameters Body.JobSteps.$.SrcConnForUser.
- Update API ModifyDtsJob: add request parameters NeedRestart.
- Update API ModifyDtsJob: add request parameters OnlineDdlShadowTableRule.
- Update API ModifyDtsJob: add request parameters OnlineDdlTrashTableRule.
- Update API ModifyDtsJob: add request parameters SqlparserDmsOriginalDdl.
- Update API ModifyDtsJob: add request parameters SqlparserGhostOriginalDdl.
- Update API ModifyDtsJob: add request parameters WhitelistDmsOnlineDdlEnable.
- Update API ModifyDtsJob: add request parameters WhitelistGhostOnlineDdlEnable.


2026-10-28 Version: 5.12.0
- Support API CreateGadInstance.
- Support API CreateGadOrder.
- Support API DeleteGadInstance.
- Support API DescribeGadInstanceDbMembers.
- Support API DescribeGadInstanceDetail.
- Support API DescribeGadInstanceDtsMembers.


2026-09-11 Version: 5.11.7
- Update API ModifyDtsJobEndpoint: add request parameters EndpointPrimaryVswId.
- Update API ModifyDtsJobEndpoint: add request parameters EndpointSecondaryVswId.
- Update API ModifyDtsJobEndpoint: add request parameters EndpointVpcId.


2026-06-04 Version: 5.11.5
- Update API TransferInstanceClass: add request parameters DatabaseCount.


2026-04-16 Version: 5.11.4
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.InsightModule.


2026-04-08 Version: 5.11.3
- Update API DescribeDocParserJobResult: add response parameters Body.OuterFileUrl.


2026-02-04 Version: 5.11.1
- Update API CreateDtsInstance: add request parameters InsightModule.
- Update API DescribeDtsJobDetail: add response parameters Body.InsightModule.


2025-12-22 Version: 5.11.0
- Support API PromoteToMaster.


2025-11-06 Version: 5.10.1
- Update API CreateDocParserJob: add request parameters RagInstanceId.
- Update API DescribeDocParserJobResult: add request parameters RagInstanceId.
- Update API DescribeDocParserJobStatus: add request parameters RagInstanceId.


2025-10-17 Version: 5.10.0
- Support API ListJobStep.
- Support API ModifyJobStepCheckpoint.


2025-08-05 Version: 5.9.1
- Update API DescribeDtsJobDetail: add response parameters Body.InitCheckpoint.


2025-07-30 Version: 5.9.0
- Support API CreateDocParserJob.
- Support API DescribeDocParserJobResult.
- Support API DescribeDocParserJobStatus.
- Update API DescribeGadInstances: add request parameters DbEngineTypes.
- Update API DescribeGadInstances: add response parameters Body.Instances.$.MasterEngineArchType.
- Update API PreCheckCreateGadOrder: add request parameters MasterDatabaseName.
- Update API PreCheckCreateGadOrder: add request parameters MasterEngineArchType.
- Update API PreCheckCreateGadOrder: add request parameters MasterShardAccountName.
- Update API PreCheckCreateGadOrder: add request parameters MasterShardAccountPassword.
- Update API PreCheckCreateGadOrder: add request parameters SlaveDatabaseName.
- Update API PreCheckCreateGadOrder: add request parameters SlaveEngineArchType.


2025-06-27 Version: 5.8.3
- Update API ModifySubscription: add request parameters ModifyType.
- Update API ModifySubscription: add request parameters Reserved.


2025-06-27 Version: 5.8.3
- Update API ModifySubscription: add request parameters ModifyType.
- Update API ModifySubscription: add request parameters Reserved.


2025-05-22 Version: 5.8.2
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.StructureDataCheckStatus.
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.FullDataCheckStatus.CanSwitch.
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.MigrationMode.StructureDataCheck.
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.ReverseJob.StructureDataCheckStatus.
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.ReverseJob.FullDataCheckStatus.CanSwitch.
- Update API DescribeDtsJobs: add response parameters Body.DtsJobList.$.ReverseJob.MigrationMode.StructureDataCheck.


2025-04-11 Version: 5.8.1
- Update API DescribeDtsJobDetail: add response parameters Body.DestinationEndpoint.AliyunUid.
- Update API DescribeDtsJobDetail: add response parameters Body.DestinationEndpoint.RoleName.
- Update API ModifyDtsJobEndpoint: add request parameters ZeroEtlJob.


2025-03-28 Version: 5.8.0
- Support API ConvertInstanceResourceGroup.
- Support API DescribeFullProcessList.
- Support API DescribeGadInstances.
- Support API DescribePreCheckCreateGadOrderResult.
- Support API DetachGadInstanceDbMember.
- Support API ModifyGadInstanceName.
- Support API PreCheckCreateGadOrder.
- Support API SkipFullJobTable.


2025-02-21 Version: 5.7.5
- Update API CreateReverseDtsJob: update param ShardPassword.
- Update API DescribeDataCheckTableDetails: update response param.
- Update API DescribeDtsJobs: update param RegionId.
- Update API TransferPayType: add param InstanceClass.


2024-11-12 Version: 5.7.4
- Update API ConfigureDtsJob: add param DestPrimaryVswId.
- Update API ConfigureDtsJob: add param DestSecondaryVswId.
- Update API ConfigureDtsJob: add param SrcPrimaryVswId.
- Update API ConfigureDtsJob: add param SrcSecondaryVswId.
- Update API DescribeDtsJobs: update param RegionId.
- Update API ModifyDtsJobPassword: add param DtsInstanceId.
- Update API ModifyDtsJobPassword: add param SynchronizationDirection.
- Update API ModifyDtsJobPassword: update param DtsJobId.
- Update API WhiteIpList: add param DestAliyunUid.
- Update API WhiteIpList: add param DestPrimaryVswId.
- Update API WhiteIpList: add param DestRoleName.
- Update API WhiteIpList: add param DestSecondaryVswId.
- Update API WhiteIpList: add param DestVpcId.
- Update API WhiteIpList: add param SrcAliyunUid.
- Update API WhiteIpList: add param SrcPrimaryVswId.
- Update API WhiteIpList: add param SrcRoleName.
- Update API WhiteIpList: add param SrcSecondaryVswId.
- Update API WhiteIpList: add param SrcVpcId.
- Update API WhiteIpList: update response param.


2024-08-20 Version: 5.7.3
- Update API CreateDtsInstance: add param DtsRegion.
- Update API DescribeDtsJobs: update param RegionId.


2024-08-15 Version: 5.7.2
- Update API DescribeCheckJobs: add param CheckJobId.
- Update API DescribeDtsJobs: update response param.


2024-07-24 Version: 5.7.1
- Generated python 2020-01-01 for Dts.

2024-07-24 Version: 5.7.0
- Support API DescribeDtsJobConfig.
- Update API DescribeDtsJobs: add param DestProductType.
- Update API DescribeDtsJobs: add param SrcProductType.


2024-06-27 Version: 5.6.4
- Update API DescribeDtsJobs: add param DestProductType.
- Update API DescribeDtsJobs: add param SrcProductType.


2024-06-27 Version: 5.6.4
- Update API DescribeDtsJobs: add param DestProductType.
- Update API DescribeDtsJobs: add param SrcProductType.


2024-06-13 Version: 5.6.3
- Update API ConfigureSubscription: add param SrcCaCertificateOssUrl.
- Update API ConfigureSubscription: add param SrcCaCertificatePassword.
- Update API ConfigureSubscription: add param SrcClientCertOssUrl.
- Update API ConfigureSubscription: add param SrcClientKeyOssUrl.
- Update API ConfigureSubscription: add param SrcClientPassword.


2024-06-06 Version: 5.6.2
- Update API ConfigureDtsJob: add param DestClientCertOssUrl.
- Update API ConfigureDtsJob: add param DestClientKeyOssUrl.
- Update API ConfigureDtsJob: add param DestClientPassword.
- Update API ConfigureDtsJob: add param SrcClientCertOssUrl.
- Update API ConfigureDtsJob: add param SrcClientKeyOssUrl.
- Update API ConfigureDtsJob: add param SrcClientPassword.


2024-05-29 Version: 5.6.1
- Update API TransferPayType: add param AutoPay.


2024-05-09 Version: 5.6.0
- Support API DescribeSyncStatus.
- Update API ModifyDtsJobEndpoint: add param ModifyAccount.


2024-04-25 Version: 5.5.5
- Update API CreateReverseDtsJob: add param ShardPassword.
- Update API CreateReverseDtsJob: add param ShardUsername.
- Update API ModifyDtsJobEndpoint: add param EndpointRegionId.
- Update API ModifyDtsJobEndpoint: update param RegionId.


2024-04-25 Version: 5.5.5
- Update API CreateReverseDtsJob: add param ShardPassword.
- Update API CreateReverseDtsJob: add param ShardUsername.
- Update API ModifyDtsJobEndpoint: add param EndpointRegionId.
- Update API ModifyDtsJobEndpoint: update param RegionId.


2024-04-11 Version: 5.5.4
- Update API TransferPayType: add param MaxDu.
- Update API TransferPayType: add param MinDu.


2024-03-29 Version: 5.5.3
- Update API ConfigureDtsJob: add param MaxDu.
- Update API ConfigureDtsJob: add param MinDu.
- Update API ConfigureDtsJob: add param ResourceGroupId.
- Update API ConfigureMigrationJob: add param ResourceGroupId.
- Update API ConfigureMigrationJobAlert: add param ResourceGroupId.
- Update API ConfigureSubscription: add param MaxDu.
- Update API ConfigureSubscription: add param MinDu.
- Update API ConfigureSubscription: add param ResourceGroupId.
- Update API ConfigureSubscriptionInstance: add param ResourceGroupId.
- Update API ConfigureSubscriptionInstanceAlert: add param ResourceGroupId.
- Update API ConfigureSynchronizationJob: add param ResourceGroupId.
- Update API ConfigureSynchronizationJobAlert: add param ResourceGroupId.
- Update API ConfigureSynchronizationJobReplicatorCompare: add param ResourceGroupId.
- Update API CountJobByCondition: add param ResourceGroupId.
- Update API CreateConsumerChannel: add param ResourceGroupId.
- Update API CreateConsumerGroup: add param ResourceGroupId.
- Update API CreateDedicatedClusterMonitorRule: add param ResourceGroupId.
- Update API CreateDtsInstance: add param MaxDu.
- Update API CreateDtsInstance: add param MinDu.
- Update API CreateJobMonitorRule: add param ResourceGroupId.
- Update API CreateMigrationJob: add param ResourceGroupId.
- Update API CreateReverseDtsJob: add param ResourceGroupId.
- Update API CreateSubscriptionInstance: add param ResourceGroupId.
- Update API CreateSynchronizationJob: add param ResourceGroupId.
- Update API DeleteConsumerChannel: add param ResourceGroupId.
- Update API DeleteConsumerGroup: add param ResourceGroupId.
- Update API DeleteDtsJob: add param ResourceGroupId.
- Update API DeleteDtsJob: add param ZeroEtlJob.
- Update API DeleteDtsJobs: add param ResourceGroupId.
- Update API DeleteDtsJobs: add param ZeroEtlJob.
- Update API DeleteMigrationJob: add param ResourceGroupId.
- Update API DeleteSubscriptionInstance: add param ResourceGroupId.
- Update API DeleteSynchronizationJob: add param ResourceGroupId.
- Update API DescribeCheckJobs: add param ResourceGroupId.
- Update API DescribeClusterOperateLogs: add param ResourceGroupId.
- Update API DescribeClusterUsedUtilization: add param ResourceGroupId.
- Update API DescribeConnectionStatus: add param ResourceGroupId.
- Update API DescribeConsumerChannel: add param ResourceGroupId.
- Update API DescribeConsumerGroup: add param ResourceGroupId.
- Update API DescribeDTSIP: add param ResourceGroupId.
- Update API DescribeDataCheckReportUrl: add param ResourceGroupId.
- Update API DescribeDataCheckTableDetails: add param ResourceGroupId.
- Update API DescribeDataCheckTableDiffDetails: add param ResourceGroupId.
- Update API DescribeDedicatedCluster: add param ResourceGroupId.
- Update API DescribeDedicatedClusterMonitorRule: add param ResourceGroupId.
- Update API DescribeDtsEtlJobVersionInfo: add param ResourceGroupId.
- Update API DescribeDtsJobDetail: add param ResourceGroupId.
- Update API DescribeDtsJobDetail: add param ZeroEtlJob.
- Update API DescribeDtsJobDetail: update response param.
- Update API DescribeDtsJobs: add param InstanceId.
- Update API DescribeDtsJobs: add param InstanceType.
- Update API DescribeDtsJobs: add param ZeroEtlJob.
- Update API DescribeDtsJobs: update response param.
- Update API DescribeDtsServiceLog: add param ResourceGroupId.
- Update API DescribeDtsServiceLog: add param ZeroEtlJob.
- Update API DescribeEndpointSwitchStatus: add param ResourceGroupId.
- Update API DescribeEtlJobLogs: add param ResourceGroupId.
- Update API DescribeInitializationStatus: add param ResourceGroupId.
- Update API DescribeJobMonitorRule: add param ResourceGroupId.
- Update API DescribeMetricList: add param ResourceGroupId.
- Update API DescribeMigrationJobAlert: add param ResourceGroupId.
- Update API DescribeMigrationJobDetail: add param ResourceGroupId.
- Update API DescribeMigrationJobStatus: add param ResourceGroupId.
- Update API DescribeMigrationJobs: add param ResourceGroupId.
- Update API DescribePreCheckStatus: add param ResourceGroupId.
- Update API DescribePreCheckStatus: add param ZeroEtlJob.
- Update API DescribeSubscriptionInstanceAlert: add param ResourceGroupId.
- Update API DescribeSubscriptionInstanceStatus: add param ResourceGroupId.
- Update API DescribeSubscriptionInstances: add param ResourceGroupId.
- Update API DescribeSubscriptionMeta: add param ResourceGroupId.
- Update API DescribeSynchronizationJobAlert: add param ResourceGroupId.
- Update API DescribeSynchronizationJobReplicatorCompare: add param ResourceGroupId.
- Update API DescribeSynchronizationJobStatus: add param ResourceGroupId.
- Update API DescribeSynchronizationJobStatusList: add param ResourceGroupId.
- Update API DescribeSynchronizationJobs: add param ResourceGroupId.
- Update API DescribeSynchronizationObjectModifyStatus: add param ResourceGroupId.
- Update API DescribeTagKeys: add param ResourceGroupId.
- Update API DescribeTagValues: add param ResourceGroupId.
- Update API InitDtsRdsInstance: add param ResourceGroupId.
- Update API InitDtsRdsInstance: update response param.
- Update API ListDedicatedCluster: add param ResourceGroupId.
- Update API ListTagResources: add param ResourceGroupId.
- Update API ModifyConsumerChannel: add param ResourceGroupId.
- Update API ModifyConsumerGroupPassword: add param ResourceGroupId.
- Update API ModifyConsumptionTimestamp: add param ResourceGroupId.
- Update API ModifyDedicatedCluster: add param ResourceGroupId.
- Update API ModifyDtsJob: add param ResourceGroupId.
- Update API ModifyDtsJob: add param ZeroEtlJob.
- Update API ModifyDtsJobConfig: add param ResourceGroupId.
- Update API ModifyDtsJobDedicatedCluster: add param ResourceGroupId.
- Update API ModifyDtsJobDuLimit: add param ResourceGroupId.
- Update API ModifyDtsJobEndpoint: add param ResourceGroupId.
- Update API ModifyDtsJobName: add param ResourceGroupId.
- Update API ModifyDtsJobName: add param ZeroEtlJob.
- Update API ModifyDtsJobPassword: add param ResourceGroupId.
- Update API ModifyDtsJobPassword: add param ZeroEtlJob.
- Update API ModifyDynamicConfig: add param ResourceGroupId.
- Update API ModifySubscription: add param ResourceGroupId.
- Update API ModifySubscriptionObject: add param ResourceGroupId.
- Update API ModifySynchronizationObject: add param ResourceGroupId.
- Update API RenewInstance: add param ResourceGroupId.
- Update API ResetDtsJob: add param ResourceGroupId.
- Update API ResetSynchronizationJob: add param ResourceGroupId.
- Update API ReverseTwoWayDirection: add param ResourceGroupId.
- Update API ShieldPrecheck: add param ResourceGroupId.
- Update API SkipPreCheck: add param ResourceGroupId.
- Update API StartDtsJob: add param ResourceGroupId.
- Update API StartDtsJob: add param ZeroEtlJob.
- Update API StartDtsJobs: add param ResourceGroupId.
- Update API StartDtsJobs: add param ZeroEtlJob.
- Update API StartMigrationJob: add param ResourceGroupId.
- Update API StartReverseWriter: add param ResourceGroupId.
- Update API StartSubscriptionInstance: add param ResourceGroupId.
- Update API StartSynchronizationJob: add param ResourceGroupId.
- Update API StopDedicatedCluster: add param ResourceGroupId.
- Update API StopDtsJob: add param ResourceGroupId.
- Update API StopDtsJob: add param ZeroEtlJob.
- Update API StopDtsJobs: add param ResourceGroupId.
- Update API StopDtsJobs: add param ZeroEtlJob.
- Update API StopMigrationJob: add param ResourceGroupId.
- Update API SummaryJobDetail: add param ResourceGroupId.
- Update API SummaryJobDetail: add param ZeroEtlJob.
- Update API SuspendDtsJob: add param ResourceGroupId.
- Update API SuspendDtsJob: add param ZeroEtlJob.
- Update API SuspendDtsJobs: add param ResourceGroupId.
- Update API SuspendDtsJobs: add param ZeroEtlJob.
- Update API SuspendMigrationJob: add param ResourceGroupId.
- Update API SuspendSynchronizationJob: add param ResourceGroupId.
- Update API SwitchPhysicalDtsJobToCloud: add param ResourceGroupId.
- Update API SwitchSynchronizationEndpoint: add param ResourceGroupId.
- Update API TagResources: add param ResourceGroupId.
- Update API TransferInstanceClass: add param ResourceGroupId.
- Update API TransferPayType: add param ResourceGroupId.
- Update API UntagResources: add param ResourceGroupId.
- Update API UpgradeTwoWay: add param ResourceGroupId.
- Update API WhiteIpList: add param ResourceGroupId.
- Update API WhiteIpList: add param ZeroEtlJob.


2024-02-21 Version: 5.5.2
- Update API ConfigureDtsJob: add param MaxDu.
- Update API ConfigureDtsJob: add param MinDu.
- Update API ConfigureSubscription: add param MaxDu.
- Update API ConfigureSubscription: add param MinDu.
- Update API CreateDtsInstance: add param MaxDu.
- Update API CreateDtsInstance: add param MinDu.
- Update API DescribeDtsJobDetail: update response param.
- Update API DescribeDtsJobs: update response param.


2024-01-05 Version: 5.5.1
- Generated python 2020-01-01 for Dts.

2023-12-21 Version: 5.5.0
- Generated python 2020-01-01 for Dts.

2023-12-11 Version: 5.4.0
- Generated python 2020-01-01 for Dts.

2023-09-19 Version: 5.3.1
- Generated python 2020-01-01 for Dts.

2023-09-15 Version: 5.3.0
- Generated python 2020-01-01 for Dts.

2023-08-10 Version: 5.2.0
- Generated python 2020-01-01 for Dts.

2022-09-15 Version: 5.1.28
- DTS SDK.

2022-09-06 Version: 5.1.27
- DTS SDK.

2022-08-25 Version: 5.1.25
- DTS SDK.

2022-08-18 Version: 5.1.24
- DTS SDK.

2022-05-10 Version: 5.1.23
- DTS SDK.

2022-03-11 Version: 5.1.22
- DTS SDK.

2022-01-22 Version: 5.1.21
- DTS SDK.

2022-01-21 Version: 5.1.20
- DTS SDK.

2021-09-16 Version: 1.0.2
- AMP version.

2021-03-31 Version: 1.0.1
- Generated python 2020-01-01 for Dts.

2021-02-18 Version: 1.0.0
- AMP Version Change.

