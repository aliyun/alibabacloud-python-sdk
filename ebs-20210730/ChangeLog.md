2026-12-29 Version: 5.2.0
- Support API ModifyDiskPoolAttribute.


2026-12-18 Version: 5.1.0
- Support API CreateDiskPool.
- Support API DeleteDiskPool.
- Support API GetDiskPool.
- Support API ListDiskPools.
- Support API UpdateDiskPool.


2026-09-14 Version: 5.0.1
- Update API DescribeLensMonitorDisks: add request parameters EcsInstanceId.


2026-06-03 Version: 5.0.0
- Delete API DescribeDiskEvents.
- Delete API DescribeDiskMonitorDataList.


2026-04-01 Version: 4.5.1
- Generated python 2021-07-30 for ebs.

2026-03-27 Version: 4.5.0
- Support API CreateDiagnoseReport.
- Support API DescribeDiagnoseReport.


2026-02-25 Version: 4.4.1
- Update API ListReplicaEdgeSupported: add response parameters Body.SupportedRegions.$.Zones.$.SupportRtc.


2026-02-02 Version: 4.4.0
- Support API DescribeApps.


2026-01-28 Version: 4.3.0
- Support API ModifyApp.


2026-01-27 Version: 4.2.0
- Support API CreateApp.
- Support API DeleteApp.


2025-11-05 Version: 4.1.0
- Support API ListReplicaEdgeSupported.


2025-07-07 Version: 4.0.1
- Update API CreateDiskReplicaGroup: add request parameters EnableRtc.
- Update API CreateDiskReplicaPair: add request parameters EnableRtc.
- Update API DescribeDiskReplicaGroups: add response parameters Body.ReplicaGroups.$.EnableRtc.
- Update API DescribeDiskReplicaPairs: add response parameters Body.ReplicaPairs.$.EnableRtc.
- Update API ModifyDiskReplicaGroup: add request parameters EnableRtc.
- Update API ModifyDiskReplicaPair: add request parameters EnableRtc.


2025-07-07 Version: 4.0.0
- Update API DescribeMetricData: add request parameters GroupByLabels.
- Update API ListReports: delete request parameters AppName.


2025-05-15 Version: 3.1.2
- Update API ListReports: add request parameters AppId.


2025-04-29 Version: 3.1.1
- Update API DescribeLensMonitorDisks: add response parameters Body.DiskInfos.$.SharingEnabled.
- Update API DescribeMetricData: add request parameters AggreOverLineOps.
- Update API DescribeMetricData: add response parameters Body.Warnings.


2025-02-21 Version: 3.1.0
- Support API DescribeUserTagKeys.
- Support API DescribeUserTagValues.


2025-01-03 Version: 3.0.1
- Update API DescribeEvents: add param EventLevel.
- Update API DescribeEvents: update response param.
- Update API DescribeLensMonitorDisks: add param DiskIdPattern.


2024-11-14 Version: 3.0.0
- Delete API DeleteDisk.
- Delete API DescribeDisks.
- Delete API GetDisk.
- Update API DescribeMetricData: add param AggreOps.


2024-10-24 Version: 2.9.0
- Support API GetReport.
- Support API ListReports.
- Update API CreateEnterpriseSnapshotPolicy: update response param.
- Update API DeleteEnterpriseSnapshotPolicy: update response param.
- Update API DescribeEnterpriseSnapshotPolicy: update response param.
- Update API UpdateEnterpriseSnapshotPolicy: update response param.


2024-08-14 Version: 2.8.1
- Update API DescribeDiskReplicaGroups: add param Name.
- Update API DescribeDiskReplicaPairs: add param Name.
- Update API DescribeDiskReplicaPairs: update response param.


2024-04-25 Version: 2.8.0
- Support API DescribeLensMonitorDisks.


2024-04-23 Version: 2.7.0
- Support API DescribeEvents.


2024-03-20 Version: 2.6.0
- Support API DeleteDisk.
- Support API DescribeDisks.
- Support API DescribeSolutionInstanceConfiguration.
- Support API GetDisk.
- Support API QueryDedicatedBlockStorageClusterDiskThroughputStatus.
- Support API SetDedicatedBlockStorageClusterDiskThroughput.
- Update API DescribeDiskMonitorData: update response param.


2024-02-28 Version: 2.5.0
- Support API DeleteDisk.
- Support API DescribeDisks.
- Support API DescribeSolutionInstanceConfiguration.
- Support API GetDisk.
- Update API DescribeDiskMonitorData: update response param.


2024-02-23 Version: 2.4.0
- Support API DeleteDisk.
- Support API DescribeDisks.
- Support API GetDisk.
- Update API DescribeDiskMonitorData: update response param.


2024-02-21 Version: 2.3.0
- Support API DescribeDisks.
- Support API GetDisk.
- Update API DescribeDiskMonitorData: update response param.


2024-02-20 Version: 2.2.0
- Support API DescribeDisks.
- Support API GetDisk.
- Update API DescribeDiskMonitorData: update response param.


2024-02-19 Version: 2.1.0
- Support API DescribeDisks.
- Support API GetDisk.
- Update API DescribeDiskMonitorData: update response param.


2024-02-02 Version: 2.0.0
- Support API BindEnterpriseSnapshotPolicy.
- Support API CreateEnterpriseSnapshotPolicy.
- Support API DeleteEnterpriseSnapshotPolicy.
- Support API DescribeEnterpriseSnapshotPolicy.
- Support API DescribeMetricData.
- Support API QueryDedicatedBlockStorageClusterInventoryData.
- Support API UnbindEnterpriseSnapshotPolicy.
- Support API UpdateEnterpriseSnapshotPolicy.
- Support API UpdateSolutionInstanceAttribute.
- Delete API StartDiskMonitor.
- Delete API StopDiskMonitor.


2023-10-11 Version: 1.4.0
- Generated python 2021-07-30 for ebs.

2023-09-05 Version: 1.3.14
- Generated python 2021-07-30 for ebs.

2022-12-12 Version: 1.3.13
- Add lens api.

2022-11-21 Version: 1.3.12
- Describe group support pageNumber pageSize.

2022-09-15 Version: 1.3.11
- DescribeDiskReplicaPairProgress to public.
- Add Tag API.

2022-08-29 Version: 1.3.9
- DescribeDiskReplicaPairProgress to public.

2022-08-17 Version: 1.3.7
- Add bandwidth for replica group.
- Add dbsc pop.

2022-07-18 Version: 1.3.6
- Add pageNumber pageSize for describePairs.

2022-07-15 Version: 1.3.5
- Add describe dbsc for ecs api.
- Add disk replica pair api.
- Add disk replica group api.
- Bug fix.
- SourceRegionId change to RegionId.
- Add Tag api.

2022-05-27 Version: 1.2.1
- Add describe dbsc for ecs api.
- Add disk replica pair api.
- Add disk replica group api.
- Bug fix.
- SourceRegionId change to RegionId.

2022-04-12 Version: 1.1.0
- Add disk replica pair api.
- Add disk replica group api.
- Bug fix.
- SourceRegionId change to RegionId.

2021-12-01 Version: 1.0.1
- Add disk replication pair api.

