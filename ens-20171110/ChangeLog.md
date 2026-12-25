2026-12-25 Version: 12.2.4
- Update API CreateLoadBalancerHTTPListener: add request parameters AclIds.
- Update API CreateLoadBalancerHTTPListener: add request parameters AclStatus.
- Update API CreateLoadBalancerHTTPListener: add request parameters AclType.
- Update API CreateLoadBalancerHTTPSListener: add request parameters AclIds.
- Update API CreateLoadBalancerHTTPSListener: add request parameters AclStatus.
- Update API CreateLoadBalancerHTTPSListener: add request parameters AclType.
- Update API CreateLoadBalancerTCPListener: add request parameters AclIds.
- Update API CreateLoadBalancerTCPListener: add request parameters AclStatus.
- Update API CreateLoadBalancerTCPListener: add request parameters AclType.
- Update API CreateLoadBalancerUDPListener: add request parameters AclIds.
- Update API CreateLoadBalancerUDPListener: add request parameters AclStatus.
- Update API CreateLoadBalancerUDPListener: add request parameters AclType.
- Update API DescribeLoadBalancerHTTPListenerAttribute: add response parameters Body.AclIds.
- Update API DescribeLoadBalancerHTTPListenerAttribute: add response parameters Body.AclOpStatus.
- Update API DescribeLoadBalancerHTTPListenerAttribute: add response parameters Body.AclStatus.
- Update API DescribeLoadBalancerHTTPListenerAttribute: add response parameters Body.AclType.
- Update API DescribeLoadBalancerHTTPSListenerAttribute: add response parameters Body.AclIds.
- Update API DescribeLoadBalancerHTTPSListenerAttribute: add response parameters Body.AclOpStatus.
- Update API DescribeLoadBalancerHTTPSListenerAttribute: add response parameters Body.AclStatus.
- Update API DescribeLoadBalancerHTTPSListenerAttribute: add response parameters Body.AclType.
- Update API DescribeLoadBalancerListeners: add response parameters Body.Listeners.$.AclIds.
- Update API DescribeLoadBalancerListeners: add response parameters Body.Listeners.$.AclOpStatus.
- Update API DescribeLoadBalancerListeners: add response parameters Body.Listeners.$.AclStatus.
- Update API DescribeLoadBalancerListeners: add response parameters Body.Listeners.$.AclType.
- Update API DescribeLoadBalancerTCPListenerAttribute: add response parameters Body.AclIds.
- Update API DescribeLoadBalancerTCPListenerAttribute: add response parameters Body.AclOpStatus.
- Update API DescribeLoadBalancerTCPListenerAttribute: add response parameters Body.AclStatus.
- Update API DescribeLoadBalancerTCPListenerAttribute: add response parameters Body.AclType.
- Update API DescribeLoadBalancerUDPListenerAttribute: add response parameters Body.AclIds.
- Update API DescribeLoadBalancerUDPListenerAttribute: add response parameters Body.AclOpStatus.
- Update API DescribeLoadBalancerUDPListenerAttribute: add response parameters Body.AclStatus.
- Update API DescribeLoadBalancerUDPListenerAttribute: add response parameters Body.AclType.
- Update API SetLoadBalancerHTTPListenerAttribute: add request parameters AclIds.
- Update API SetLoadBalancerHTTPListenerAttribute: add request parameters AclStatus.
- Update API SetLoadBalancerHTTPListenerAttribute: add request parameters AclType.
- Update API SetLoadBalancerHTTPSListenerAttribute: add request parameters AclIds.
- Update API SetLoadBalancerHTTPSListenerAttribute: add request parameters AclStatus.
- Update API SetLoadBalancerHTTPSListenerAttribute: add request parameters AclType.
- Update API SetLoadBalancerTCPListenerAttribute: add request parameters AclIds.
- Update API SetLoadBalancerTCPListenerAttribute: add request parameters AclStatus.
- Update API SetLoadBalancerTCPListenerAttribute: add request parameters AclType.
- Update API SetLoadBalancerUDPListenerAttribute: add request parameters AclIds.
- Update API SetLoadBalancerUDPListenerAttribute: add request parameters AclStatus.
- Update API SetLoadBalancerUDPListenerAttribute: add request parameters AclType.


2026-12-24 Version: 12.2.3
- Update API RunInstances: add request parameters AutoInstallSAS.


2026-12-17 Version: 12.2.2
- Update API DescribeInstanceTypes: add response parameters Body.InstanceTypes.$.InstancePpsRx.
- Update API DescribeInstanceTypes: add response parameters Body.InstanceTypes.$.QueueNumber.


2026-11-12 Version: 12.2.1
- Update API SetLoadBalancerTCPListenerAttribute: add request parameters BackendServerPort.
- Update API SetLoadBalancerUDPListenerAttribute: add request parameters BackendServerPort.


2026-10-30 Version: 12.1.1
- Generated python 2017-11-10 for Ens.

2026-10-19 Version: 12.1.0
- Support API AssociateNetworkCidrBlock.
- Support API UnassociateNetworkCidrBlock.


2026-10-14 Version: 12.0.0
- Update API CreateCluster: add request parameters Isp.
- Update API CreateCluster: add request parameters NatGatewayId.
- Update API CreateNetwork: add request parameters EnableIpv6.
- Update API CreateNetwork: add request parameters Ipv6Isp.
- Update API CreateVSwitch: add request parameters Ipv6CidrBlock.
- Update API DescribeClusterDetail: add response parameters Body.ControlPlaneMeta.
- Update API DescribeClusterDetail: add response parameters Body.Created.
- Update API DescribeClusterDetail: add response parameters Body.Isp.
- Update API DescribeClusterDetail: add response parameters Body.NatGatewayId.
- Update API DescribeClusterDetail: add response parameters Body.NodeCount.
- Update API DescribeClusterDetail: add response parameters Body.PodStatus.
- Update API DescribeClusterNodePools: add response parameters Body.NodePools.$.Created.
- Update API DescribeClusterNodes: add response parameters Body.Nodes.$.NodeInfo.
- Update API DescribeClustersV1: add request parameters ClusterType.
- Update API DescribeClustersV1: add request parameters Profile.
- Update API DescribeClustersV1: add response parameters Body.Clusters.$.Created.
- Update API DescribeClustersV1: add response parameters Body.Clusters.$.Isp.
- Update API DescribeImageInfos: add response parameters Body.Images.$.ImageOwnerAlias.
- Update API DescribeInstanceTypes: add request parameters InstanceType.
- Update API DescribeInstanceTypes: add response parameters Body.InstanceTypes.$.InstanceBandwidthRx.
- Update API DescribeInstanceTypes: add response parameters Body.InstanceTypes.$.InstanceBandwidthTx.
- Update API DescribeInstanceTypes: add response parameters Body.InstanceTypes.$.InstanceType.
- Update API DescribeInstanceTypes: add request The number of query or body parameters has changed from zero to many.
- Update API DescribeNetworkAttribute: add response parameters Body.Ipv6CidrBlocks.
- Update API DescribeNetworks: add response parameters Body.Networks.$.Ipv6CidrBlocks.
- Update API DescribeSnapshots: add response parameters Body.Snapshots.$.SnapshotType.
- Update API DescribeVSwitchAttributes: add response parameters Body.Ipv6CidrBlock.
- Update API DescribeVSwitches: add request parameters EnableIpv6.
- Update API DescribeVSwitches: add response parameters Body.VSwitches.$.Ipv6CidrBlock.
- Update API ModifyClusterNodePool: add request parameters NodepoolInfo.Name.
- Update API ModifyVSwitchAttribute: add request parameters EnableIPv6.
- Update API ModifyVSwitchAttribute: add request parameters Ipv6CidrBlock.
- Update API RunInstances: add request parameters AutoInstallCloudAssistant.
- Update API RunInstances: add request parameters CloudAssistantRegion.
- Update API SetBackendServers: add request parameters BackendServers.$.Ip.


2026-05-18 Version: 11.1.4
- Update API RunInstances: add request parameters DeploymentSetId.


2026-05-18 Version: 11.1.4
- Update API RunInstances: add request parameters DeploymentSetId.


2026-04-28 Version: 11.1.2
- Update API DescribeEnsEipAddresses: add request parameters LockReason.
- Update API DescribeEnsEipAddresses: add request parameters Status.
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.BandwidthPackageBandwidth.
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.BandwidthPackageId.
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.OperationLocks.


2026-04-09 Version: 11.1.1
- Update API DescribeInstances: add request parameters VpdId.
- Update API DescribeInstances: add request parameters VpdVSwitchId.
- Update API DescribeInstances: add response parameters Body.Instances.$.NetworkInterfaces.$.VpdId.
- Update API DescribeInstances: add response parameters Body.Instances.$.NetworkInterfaces.$.VpdVSwitchId.
- Update API RunInstances: add request parameters VpdId.
- Update API RunInstances: add request parameters VpdVSwitchIds.


2026-04-01 Version: 11.1.0
- Support API DeleteNetworkPeerConnection.
- Support API DescribeNetworkPeerConnections.
- Support API UpdateClusterCertificate.


2026-04-01 Version: 11.0.0
- Support API AttachInstancesToNodePool.
- Support API AttachKeyPair.
- Support API DescribeClusterAttachScripts.
- Support API DetachKeyPair.
- Update API BatchEventMigrateInstance: add request parameters EventInfos.$.PlanUtcTime.
- Update API BatchEventRebootInstance: add request parameters EventInfos.$.PlanUtcTime.
- Update API BatchEventRedeployInstance: add request parameters EventInfos.$.PlanUtcTime.
- Update API CreateClusterNodePool: add response parameters Body.Nodepool.Status.FailedNodes.
- Update API DeleteCluster: add request parameters RetainResources.
- Update API DeleteClusterNodes: add request parameters ReleaseNode.
- Update API DescribeClusterNodePools: add response parameters Body.NodePools.$.Status.FailedNodes.
- Update API DescribeHistoryEvents: add response parameters Body.Events.$.NotBeforeUtcTime.
- Update API DescribeHistoryEvents: add response parameters Body.Events.$.PublishUtcTime.
- Update API EventMigrateInstance: add request parameters PlanUtcTime.
- Update API EventRebootInstance: add request parameters PlanUtcTime.
- Update API EventRedeployInstance: add request parameters PlanUtcTime.
- Update API PutBucketLifecycle: update request parameters AllowSameActionOverlap' type has changed.


2026-02-03 Version: 10.1.1
- Update API DescribeNetworkInterfaces: add response parameters Body.NetworkInterfaceSets.$.VmncLearn.


2026-02-02 Version: 10.1.0
- Support API ModifyAICInstanceType.


2026-02-02 Version: 10.1.0
- Support API ModifyAICInstanceType.


2026-01-30 Version: 10.0.2
- Generated python 2017-11-10 for Ens.

2026-01-30 Version: 10.0.1
- Update API DescribeClusterUserKubeconfig: add request parameters PrivateIpAddress.


2026-01-27 Version: 10.0.0
- Update API CreateCluster: delete request parameters ClusterVersion.


2026-01-16 Version: 9.10.0
- Support API CreateClusterNodePool.
- Support API DeleteClusterNodePool.
- Support API DeleteClusterNodes.
- Support API DescribeAddon.
- Support API DescribeClusterDetail.
- Support API DescribeClusterNodePools.
- Support API DescribeClusterNodes.
- Support API DescribeClusterUserKubeconfig.
- Support API GetClusterAddonInstance.
- Support API InstallClusterAddons.
- Support API ModifyClusterAddon.
- Support API ModifyClusterNodePool.
- Support API ScaleClusterNodePool.
- Support API UnInstallClusterAddons.
- Support API UpgradeClusterAddons.


2026-01-14 Version: 9.9.0
- Support API DeleteCluster.


2026-01-13 Version: 9.8.0
- Support API InitializeENSECKServiceRole.
- Update API DescribeClustersV1: add response parameters Body.Clusters.$.State.


2026-01-12 Version: 9.7.0
- Support API DescribeClustersV1.


2026-01-04 Version: 9.6.0
- Support API ListAddons.
- Support API ListClusterAddonInstances.


2025-12-10 Version: 9.5.3
- Update API CreateCluster: add request parameters ControlPlaneConfig.LoginPassword.
- Update API CreateEipInstance: add request parameters InstanceId.
- Update API CreateEipInstance: add request parameters IpAddress.


2025-12-09 Version: 9.5.2
- Update API CreateCluster: add request parameters ClusterType.
- Update API CreateCluster: add request parameters ContainerCidr.
- Update API CreateCluster: add request parameters ControlPlaneConfig.
- Update API CreateCluster: add request parameters EnsRegionId.
- Update API CreateCluster: add request parameters KubernetesVersion.
- Update API CreateCluster: add request parameters LoadBalancerId.
- Update API CreateCluster: add request parameters PodVswitchIds.
- Update API CreateCluster: add request parameters Profile.
- Update API CreateCluster: add request parameters PublicAccess.
- Update API CreateCluster: add request parameters ServiceCidr.
- Update API CreateCluster: add request parameters VpcId.
- Update API CreateCluster: add request parameters VswitchIds.


2025-12-05 Version: 9.5.1
- Update API DescribeNetworkInterfaces: add response parameters Body.NetworkInterfaceSets.$.PrivateIpSets.$.PrivateIpStatus.


2025-11-25 Version: 9.5.0
- Support API CreateSecurityGroupPermissions.
- Support API DeleteSecurityGroupPermissions.
- Support API DescribeForwardEntryAttribute.
- Support API ModifyInstanceNetworkAttribute.
- Update API DescribeSDG: add response parameters Body.SDGs.$.BillingType.
- Update API DescribeSDGs: add response parameters Body.SDGs.$.BillingType.


2025-11-04 Version: 9.4.1
- Update API DescribeInstances: add request parameters EipAddresses.


2025-10-29 Version: 9.4.0
- Support API DeleteAICPublicKey.
- Support API DescribeSDGSharedDisks.
- Support API ListAICPublicKeyDeliveries.
- Support API ListAICPublicKeys.
- Support API ManageAICLogin.
- Support API ShareAICImage.
- Support API UploadAICPublicKey.
- Update API DescribeSDGDeploymentStatus: add request parameters DiskIds.
- Update API RunInstances: add request parameters LaunchTemplateId.
- Update API RunInstances: add request parameters LaunchTemplateName.
- Update API RunInstances: add request parameters LaunchTemplateVersion.


2025-10-14 Version: 9.3.1
- Update API DescribeEnsEipAddresses: add request parameters IcmpReplyEnabled.
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.IcmpReplyEnabled.


2025-09-28 Version: 9.3.0
- Support API BatchEventMigrateInstance.
- Support API BatchEventRebootInstance.
- Support API BatchEventRedeployInstance.
- Support API DescribeHistoryEvents.
- Support API EventMigrateInstance.
- Support API EventRebootInstance.
- Support API EventRedeployInstance.
- Update API DescribeEnsNetDistrict: add request parameters NetDistrictCodeNode.


2025-09-18 Version: 9.2.3
- Update API CreateFileSystem: add response parameters Body.AllocationIds.


2025-09-16 Version: 9.2.2
- Update API CreateSecurityGroup: add request parameters Permissions.$.Ipv6DestCidrIp.
- Update API CreateSecurityGroup: add request parameters Permissions.$.Ipv6SourceCidrIp.
- Update API DescribeNetworkAttribute: add response parameters Body.SecondaryCidrBlocks.
- Update API DescribeNetworks: add response parameters Body.Networks.$.SecondaryCidrBlocks.
- Update API DescribeSecurityGroupAttribute: add response parameters Body.Permissions.$.Ipv6DestCidrIp.
- Update API DescribeSecurityGroupAttribute: add response parameters Body.Permissions.$.Ipv6SourceCidrIp.


2025-09-11 Version: 9.2.0
- Support API DescribeNASAvailableResourceInfo.


2025-08-21 Version: 9.1.1
- Update API AttachInstanceSDG: add request parameters DiskAccessProtocol.
- Update API AttachInstanceSDG: add request parameters DiskType.
- Update API CreateSDG: add request parameters BillingCycle.
- Update API CreateSDG: add request parameters DiskType.
- Update API DeployInstanceSDG: add request parameters DiskAccessProtocol.
- Update API DeployInstanceSDG: add request parameters DiskType.
- Update API DescribeInstanceSDGStatus: add response parameters Body.DeploymentStatus.$.DiskAccessProtocol.
- Update API DescribeInstanceSDGStatus: add response parameters Body.DeploymentStatus.$.DiskType.
- Update API DescribeInstances: add response parameters Body.Instances.$.DeletionProtection.
- Update API DescribeSDG: add response parameters Body.SDGs.$.BillingCycle.
- Update API DescribeSDG: add response parameters Body.SDGs.$.CreationDiskType.
- Update API DescribeSDG: add response parameters Body.SDGs.$.PreloadInfos.$.DiskType.
- Update API DescribeSDGDeploymentStatus: add response parameters Body.DeploymentStatus.$.DiskAccessProtocol.
- Update API DescribeSDGDeploymentStatus: add response parameters Body.DeploymentStatus.$.DiskType.
- Update API DescribeSDGs: add response parameters Body.SDGs.$.BillingCycle.
- Update API DescribeSDGs: add response parameters Body.SDGs.$.CreationDiskType.
- Update API ImportImage: add request parameters LicenseType.
- Update API ModifyInstanceAttribute: add request parameters DeletionProtection.
- Update API PreloadRegionSDG: add request parameters DiskType.
- Update API RunInstances: add request parameters DeletionProtection.


2025-07-08 Version: 9.1.0
- Support API RemoveSDGs.
- Update API DescribeAICImages: add response parameters Body.Images.$.AndroidVersion.


2025-07-02 Version: 9.0.13
- Update API CreateARMServerInstances: add request parameters InstanceBillingCycle.


2025-06-26 Version: 9.0.12
- Generated python 2017-11-10 for Ens.

2025-06-19 Version: 9.0.11
- Update API CreateLoadBalancer: add request parameters BillingCycle.
- Update API CreateLoadBalancer: add request parameters LoadBalancerType.
- Update API DescribeLoadBalancerAttribute: add response parameters Body.AddressType.
- Update API DescribeLoadBalancerAttribute: add response parameters Body.LoadBalancerType.
- Update API DescribeLoadBalancers: add request parameters LoadBalancerType.
- Update API DescribeLoadBalancers: add response parameters Body.LoadBalancers.$.AddressType.
- Update API DescribeLoadBalancers: add response parameters Body.LoadBalancers.$.LoadBalancerType.


2025-06-04 Version: 9.0.10
- Update API CopySnapshot: add request parameters InstanceBillingCycle.


2025-06-03 Version: 9.0.9
- Update API AttachInstanceSDG: add request parameters LoadOpt.
- Update API DescribeInstanceSDGStatus: add response parameters Body.DeploymentStatus.$.BlockRwSplitSize.
- Update API DescribeInstanceSDGStatus: add response parameters Body.DeploymentStatus.$.CacheSize.
- Update API DescribeSDGDeploymentStatus: add response parameters Body.DeploymentStatus.$.BlockRwSplitSize.
- Update API DescribeSDGDeploymentStatus: add response parameters Body.DeploymentStatus.$.CacheSize.


2025-05-21 Version: 9.0.8
- Update API DescribeDisks: add response parameters Body.Disks.$.Tags.


2025-05-20 Version: 9.0.7
- Update API CreateNetworkAclEntry: add request parameters DestinationCidrBlock.
- Update API DescribeNetworkAcls: add response parameters Body.NetworkAcls.$.IngressAclEntries.$.DestinationCidrBlock.


2025-05-20 Version: 9.0.7
- Update API CreateNetworkAclEntry: add request parameters DestinationCidrBlock.
- Update API DescribeNetworkAcls: add response parameters Body.NetworkAcls.$.IngressAclEntries.$.DestinationCidrBlock.


2025-05-20 Version: 9.0.7
- Update API CreateNetworkAclEntry: add request parameters DestinationCidrBlock.
- Update API DescribeNetworkAcls: add response parameters Body.NetworkAcls.$.IngressAclEntries.$.DestinationCidrBlock.


2025-05-08 Version: 9.0.6
- Update API CreateARMServerInstances: add request parameters Tag.
- Update API CreateDisk: add request parameters InstanceBillingCycle.
- Update API CreateSnapshot: add request parameters InstanceBillingCycle.
- Update API DescribeARMServerInstances: add response parameters Body.Servers.$.Tags.
- Update API RunInstances: add request parameters Ipv6AddressCount.


2025-04-25 Version: 9.0.5
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.Tags.$.Key.
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.Tags.$.Value.
- Update API DescribeNatGateways: add response parameters Body.NatGateways.$.Tags.$.Key.
- Update API DescribeNatGateways: add response parameters Body.NatGateways.$.Tags.$.Value.
- Update API DescribeNetworks: add response parameters Body.Networks.$.Tags.$.Key.
- Update API DescribeNetworks: add response parameters Body.Networks.$.Tags.$.Value.
- Update API DescribeVSwitches: add response parameters Body.VSwitches.$.Tags.$.Key.
- Update API DescribeVSwitches: add response parameters Body.VSwitches.$.Tags.$.Value.
- Update API ModifyInstanceChargeType: add request parameters BillingCycle.


2025-04-10 Version: 9.0.4
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.Tags.
- Update API DescribeNatGateways: add response parameters Body.NatGateways.$.Tags.
- Update API DescribeNetworks: add response parameters Body.Networks.$.Tags.
- Update API DescribeVSwitches: add response parameters Body.VSwitches.$.Tags.


2025-04-10 Version: 9.0.4
- Update API DescribeEnsEipAddresses: add response parameters Body.EipAddresses.$.Tags.
- Update API DescribeNatGateways: add response parameters Body.NatGateways.$.Tags.
- Update API DescribeNetworks: add response parameters Body.Networks.$.Tags.
- Update API DescribeVSwitches: add response parameters Body.VSwitches.$.Tags.


2025-04-08 Version: 9.0.3
- Generated python 2017-11-10 for Ens.

2025-04-07 Version: 9.0.2
- Update API CreateNatGateway: add request parameters InstanceBillingCycle.


2025-04-01 Version: 9.0.1
- Update API CreateARMServerInstances: add request parameters Cidr.
- Update API DescribeFileSystems: add response parameters Body.FileSystems.$.Description.


2025-03-27 Version: 9.0.0
- Support API DescribeInstanceBootConfiguration.
- Support API ImportImage.
- Delete API AddDeviceInternetPort.
- Delete API DeleteDeviceInternetPort.
- Delete API GetDeviceInternetPort.
- Delete API ResetDeviceInstance.
- Delete API RestartDeviceInstance.
- Update API CreateImage: add request parameters WithDataDisks.
- Update API DescribeEnsEipAddresses: add request parameters EnsRegionIds.
- Update API DescribeHaVips: add request parameters EnsRegionIds.
- Update API DescribeSecondaryPublicIpAddresses: add request parameters EnsRegionIds.


2025-03-18 Version: 8.0.0
- Support API DescribeVSwitchAttributes.
- Support API ListProductAbilities.
- Support API ModifyEnsRouteEntry.
- Update API CreateEipInstance: add param ClientToken.
- Update API CreateEnsRouteEntry: add param SourceCidrBlock.
- Update API CreateEnsRouteEntry: update param NextHopType.
- Update API CreateImage: add param TargetOSSRegionId.
- Update API CreateLoadBalancer: add param ClientToken.
- Update API CreateSecurityGroup: add param Permissions.
- Update API CreateSecurityGroup: update param Description.
- Update API CreateSecurityGroup: update param SecurityGroupName.
- Update API CreateSecurityGroup: update response param.
- Update API CreateSnatEntry: add param EipAffinity.
- Update API DeleteNatGateway: add param ForceDelete.
- Update API DescribeCloudDiskAvailableResourceInfo: update response param.
- Update API DescribeElbAvailableResourceInfo: update response param.
- Update API DescribeEnsRouteEntryList: update param NextHopType.
- Update API DescribeEnsRouteEntryList: update param RouteTableId.
- Update API DescribeEnsRouteEntryList: update response param.
- Update API DescribeEnsRouteTables: add param AssociateType.
- Update API DescribeEnsRouteTables: add param EnsRegionIds.
- Update API DescribeEnsRouteTables: add param RouteTableName.
- Update API DescribeEnsRouteTables: add param Type.
- Update API DescribeEnsRouteTables: update param PageSize.
- Update API DescribeEnsRouteTables: update response param.
- Update API DescribeImageInfos: update response param.
- Update API DescribeImageSharePermission: update response param.
- Update API DescribeImages: update response param.
- Update API DescribeLoadBalancerAttribute: update response param.
- Update API DescribeLoadBalancerListeners: add param Description.
- Update API DescribeLoadBalancerListeners: add param ListenerPort.
- Update API DescribeLoadBalancerListeners: update response param.
- Update API DescribeLoadBalancers: add param EnsRegionIds.
- Update API DescribeNatGateways: add param EnsRegionIds.
- Update API DescribeNatGateways: add param NatGatewayIds.
- Update API DescribeNatGateways: update response param.
- Update API DescribeNetworkAttribute: update response param.
- Update API DescribeNetworkInterfaces: add param EnsRegionIds.
- Update API DescribeNetworkInterfaces: add param NetworkInterfaceIds.
- Update API DescribeNetworkInterfaces: update param Ipv6Address.
- Update API DescribeNetworkInterfaces: update param Ipv6Address.
- Update API DescribeNetworks: add param EnsRegionIds.
- Update API DescribeNetworks: add param NetworkIds.
- Update API DescribeNetworks: update response param.
- Update API DescribeSecurityGroups: update param PageNumber.
- Update API DescribeSecurityGroups: update param PageSize.
- Update API DescribeSecurityGroups: update param SecurityGroupId.
- Update API DescribeSecurityGroups: update param SecurityGroupName.
- Update API DescribeSecurityGroups: update response param.
- Update API DescribeSelfImages: update response param.
- Update API DescribeSnatAttribute: update response param.
- Update API DescribeSnatTableEntries: add param SnatIps.
- Update API DescribeSnatTableEntries: update response param.
- Update API DescribeVSwitches: add param EnsRegionIds.
- Update API DescribeVSwitches: add param VSwitchIds.
- Update API DescribeVSwitches: delete param OrderByParams.
- Update API DescribeVSwitches: update param EnsRegionId.
- Update API DescribeVSwitches: update param NetworkId.
- Update API DescribeVSwitches: update param PageNumber.
- Update API DescribeVSwitches: update param PageSize.
- Update API DescribeVSwitches: update param VSwitchId.
- Update API DescribeVSwitches: update param VSwitchName.
- Update API DescribeVSwitches: update response param.
- Update API ModifyForwardEntry: add param ExternalIp.
- Update API ModifyForwardEntry: add param ExternalPort.
- Update API ModifyForwardEntry: add param InternalIp.
- Update API ModifyForwardEntry: add param InternalPort.
- Update API ModifyForwardEntry: add param IpProtocol.
- Update API ModifySnatEntry: add param EipAffinity.
- Update API ModifySnatEntry: add param SnatIp.
- Update API PutBucket: update param BucketAcl.
- Update API PutBucket: update param BucketName.
- Update API PutBucket: update param Comment.
- Update API PutBucket: update param DispatchScope.
- Update API PutBucket: update param EnsRegionId.
- Update API PutBucket: update param LogicalBucketType.
- Update API ReleaseInstance: update response param.
- Update API UnAssociateEnsEipAddress: add param Force.


2024-12-25 Version: 7.7.0
- Support API DeleteEip.
- Update API GetBucketAcl: update param BucketName.


2024-12-02 Version: 7.6.0
- Support API ModifySnatEntry.
- Update API CreateSnatEntry: add param IspAffinity.
- Update API DescribeInstances: add param ServiceStatus.
- Update API DescribeInstances: update response param.
- Update API DescribeSnatAttribute: update response param.
- Update API DescribeSnatTableEntries: update response param.


2024-11-27 Version: 7.5.0
- Support API AttachInstanceSDG.
- Support API DescribeInstanceSDGStatus.
- Support API DetachInstanceSDG.
- Support API MountInstanceSDG.
- Support API UnmountInstanceSDG.


2024-11-27 Version: 7.4.2
- Generated python 2017-11-10 for Ens.

2024-11-26 Version: 7.4.1
- Update API DescribeSDGDeploymentStatus: update response param.
- Update API DescribeSnapshots: add param EnsRegionIds.
- Update API DescribeSnapshots: add param SnapshotName.
- Update API ExportImage: update param OSSPrefix.


2024-11-18 Version: 7.4.0
- Support API CreateNetworkInterface.
- Support API DeleteNetworkInterfaces.
- Update API DescribeDisks: update response param.


2024-11-15 Version: 7.3.0
- Support API CreateHaVip.
- Support API DeleteHaVips.
- Update API PreloadRegionSDG: update param RedundantNum.


2024-11-06 Version: 7.2.0
- Support API DescribeEnsRouteTables.


2024-11-05 Version: 7.1.1
- Update API CreateARMServerInstances: add param EnvironmentVar.
- Update API CreateEnsRouteEntry: update param NextHopType.
- Update API DescribeEnsRouteEntryList: update param NextHopType.
- Update API DescribeEnsRouteEntryList: update response param.


2024-10-25 Version: 7.1.0
- Support API AttachNetworkInterface.
- Support API CreateCluster.
- Support API DescribeCluster.
- Support API DescribeClusterKubeConfig.
- Support API DescribeDiskIopsList.
- Support API DescribeInstanceBandwidthDetail.
- Support API DescribeLoadBalancerListenMonitor.
- Support API DescribeLoadBalancerListeners.
- Support API DescribeSecondaryPublicIpAddresses.
- Support API DescribeServerLoadBalancerListenMonitor.
- Support API DescribeServerLoadBalancerMonitor.
- Support API DetachNetworkInterface.
- Support API ModifyInstanceBootConfiguration.
- Support API ModifyNetworkInterfaceAttribute.
- Update API CreateDisk: add param Tag.
- Update API CreateEipInstance: add param Tag.
- Update API CreateNatGateway: add param Tag.
- Update API CreateNetwork: add param Tag.
- Update API CreateSnatEntry: add param IdleTimeout.
- Update API CreateVSwitch: add param Tag.
- Update API DescribeCloudDiskTypes: add param EnsRegionIds.
- Update API DescribeDisks: update response param.
- Update API DescribeImageInfos: update response param.
- Update API DescribeImages: update response param.
- Update API DescribeInstances: update response param.
- Update API DescribeSelfImages: update response param.
- Update API DescribeSnatAttribute: update response param.
- Update API DescribeSnatTableEntries: update response param.
- Update API GetBucketAcl: update response param.
- Update API ListTagResources: update param ResourceType.
- Update API TagResources: update param ResourceType.
- Update API UntagResources: update param ResourceType.


2024-09-13 Version: 7.0.0
- Support API AssociateHaVip.
- Support API CreateStorageVolume.
- Support API DeleteStorageVolume.
- Support API DescribeHaVips.
- Support API DescribeStorageGateway.
- Support API DescribeStorageVolume.
- Support API ModifyHaVipAttribute.
- Support API PrepareUpload.
- Support API UnassociateHaVip.
- Delete API DescribeApplicationResourceSummary.
- Delete API DescribeEipAddresses.
- Update API CreateLoadBalancerHTTPListener: add param BackendServerPort.
- Update API CreateLoadBalancerHTTPSListener: add param BackendServerPort.
- Update API CreateLoadBalancerHTTPSListener: update param ServerCertificateId.
- Update API CreateLoadBalancerUDPListener: add param EstablishedTimeout.
- Update API CreateNetwork: update param EnsRegionId.
- Update API DescribeInstances: update response param.
- Update API DescribeLoadBalancerHTTPListenerAttribute: update response param.
- Update API DescribeLoadBalancerHTTPSListenerAttribute: update response param.
- Update API DescribeLoadBalancerUDPListenerAttribute: update response param.
- Update API DescribeNetworkInterfaces: add param Ipv6Address.
- Update API DescribeNetworkInterfaces: update response param.
- Update API DescribeSDGDeploymentStatus: add param DeploymentType.
- Update API DescribeSDGDeploymentStatus: add param InstanceIds.
- Update API DescribeSDGDeploymentStatus: add param RegionIds.
- Update API DescribeSDGDeploymentStatus: add param Status.
- Update API DescribeSDGDeploymentStatus: update param PageNumber.
- Update API DescribeSDGDeploymentStatus: update param PageSize.
- Update API DescribeSelfImages: update response param.
- Update API PutBucketLifecycle: update response param.
- Update API RunInstances: add param SpotDuration.
- Update API RunInstances: update param IpType.
- Update API SetLoadBalancerUDPListenerAttribute: add param EstablishedTimeout.


2024-07-04 Version: 6.2.1
- Generated python 2017-11-10 for Ens.

2024-07-04 Version: 6.2.0
- Support API CreateStorageGateway.
- Support API DeleteStorageGateway.


2024-07-03 Version: 6.1.0
- Support API DeployInstanceSDG.
- Support API DescribeSDG.
- Support API ListTagResources.
- Support API PreloadRegionSDG.
- Support API RemoveInstanceSDG.
- Support API TagResources.
- Support API UnloadRegionSDG.
- Support API UntagResources.
- Update API CreateEipInstance: update param InternetChargeType.
- Update API CreateEnsSaleControl: add param CustomAccount.
- Update API CreateEnsSaleControl: update param AliUidAccount.
- Update API CreateForwardEntry: update param InternalIp.
- Update API DeleteEnsSaleConditionControl: add param CustomAccount.
- Update API DeleteEnsSaleConditionControl: update param AliUidAccount.
- Update API DeleteEnsSaleControl: add param CustomAccount.
- Update API DeleteEnsSaleControl: update param AliUidAccount.
- Update API DeleteSDG: update response param.
- Update API DescribeInstances: add param InstanceType.
- Update API DescribeLoadBalancerHTTPListenerAttribute: update response param.
- Update API PutBucket: add param DispatchScope.
- Update API SetLoadBalancerHTTPListenerAttribute: add param XForwardedFor.
- Update API UpdateEnsSaleControl: add param CustomAccount.
- Update API UpdateEnsSaleControl: update param AliUidAccount.


2024-05-22 Version: 6.0.0
- Support API CreateSDG.
- Support API DeleteSDG.
- Support API DescribeSDGs.
- Support API RemoveSDG.
- Support API SaveSDG.
- Delete API DescribeWorkflow.
- Delete API DescribeWorkflowActivity.
- Delete API RestartWorkflow.
- Delete API RetryWorkflow.
- Delete API RollbackWorkflow.
- Delete API TerminateWorkflow.
- Update API CreateARMServerInstances: update param InstanceType.
- Update API CreateARMServerInstances: update param ServerType.
- Update API CreateImage: update response param.
- Update API DeleteBucket: update response param.
- Update API DeleteBucketLifecycle: update response param.
- Update API DescribeApplication: add param ResourceSelector.
- Update API DescribeInstances: update response param.
- Update API GetBucketLifecycle: update response param.
- Update API PutBucketAcl: update response param.
- Update API PutBucketLifecycle: update response param.
- Update API ResetAICInstance: delete param InstanceIds.
- Update API RunInstances: add param AutoReleaseTime.
- Update API RunInstances: add param SpotStrategy.
- Update API UpgradeApplication: update response param.


2024-02-06 Version: 5.0.0
- Generated python 2017-11-10 for Ens.

2023-12-18 Version: 4.0.0
- Generated python 2017-11-10 for Ens.

2023-07-20 Version: 3.0.18
- Support clouddisk API.

2023-06-13 Version: 3.0.17
- Support AIC API.

2023-06-01 Version: 3.0.16
- Support SNAT API.

2023-05-16 Version: 3.0.15
- Support RunInstances API.

2023-03-28 Version: 3.0.14
- Support ARM API.

2023-03-09 Version: 3.0.13
- Support Disk API.

2023-03-02 Version: 3.0.12
- Support Snapshot API.

2022-12-27 Version: 3.0.11
- Support Snapshot API.

2022-11-29 Version: 3.0.10
- Support DescribeARMServerInstances.
- Support DeleteInstances.

2022-10-13 Version: 3.0.9
- Support DescribeAICImages.

2022-09-22 Version: 3.0.8
- Support ipv4-network.

2022-08-09 Version: 3.0.7
- Support API ARMInstance.
- Support Control ARM API.

2022-07-26 Version: 3.0.6
- Support API ARMInstance.
- Support Control ARM API.

2022-07-14 Version: 3.0.5
- Support API ARMInstance.

2022-06-21 Version: 3.0.4
- Support API NetWork.

2022-05-12 Version: 3.0.3
- Support API DeleteImage.

2022-04-08 Version: 3.0.2
- Support API CreateInstance Use Param PasswordInherit.

2022-03-29 Version: 3.0.1
- Support cloud disk.

2022-01-28 Version: 3.0.0
- Support cloud disk.

2021-02-20 Version: 2.0.0
- AMP Version Change.

2020-10-22 Version: 1.0.1
- Publish Ens share image apis.

2020-10-15 Version: 1.0.0
- Publish Ens apis first version.

