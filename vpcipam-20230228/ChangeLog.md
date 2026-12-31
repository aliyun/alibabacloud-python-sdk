2026-12-31 Version: 2.5.1
- Update API CreateIpamPool: add request parameters Ipv6NetworkBorderGroup.
- Update API ListIpamPools: add request parameters Ipv6NetworkBorderGroup.
- Update API ListIpamPools: add response parameters Body.IpamPools.$.Ipv6NetworkBorderGroup.


2026-12-04 Version: 2.5.0
- Support API UpdateIpamResourceCidr.


2026-07-01 Version: 2.4.1
- Update API ListIpamDiscoveredResource: add response parameters Body.IpamDiscoveredResources.$.ResourceName.
- Update API ListIpamResourceCidrs: add response parameters Body.IpamResourceCidrs.$.ResourceName.


2026-04-20 Version: 2.4.0
- Support API ListIpamDiscoveredIpAddresses.


2025-12-23 Version: 2.3.0
- Support API AddIpamMembers.
- Support API ListIpamMembers.
- Support API RemoveIpamMembers.


2025-09-19 Version: 2.2.3
- Update API ListIpamPools: add response parameters Body.IpamPools.$.Cidrs.


2025-07-25 Version: 2.2.2
- Update API AddIpamPoolCidr: add request parameters NetmaskLength.
- Update API AddIpamPoolCidr: add response parameters Body.Cidr.
- Update API CreateIpamPool: add request parameters Ipv6Isp.
- Update API ListIpamPools: add request parameters IpVersion.
- Update API ListIpamPools: add request parameters Ipv6Isp.
- Update API ListIpamPools: add response parameters Body.IpamPools.$.Ipv6Isp.


2025-07-02 Version: 2.2.1
- Update API ListIpamDiscoveredResource: add response parameters Body.IpamDiscoveredResources.$.IpCountDetail.
- Update API ListIpamResourceCidrs: add response parameters Body.IpamResourceCidrs.$.IpCountDetail.


2025-03-05 Version: 2.2.0
- Support API AssociateIpamResourceDiscovery.
- Support API CreateIpamResourceDiscovery.
- Support API DeleteIpamResourceDiscovery.
- Support API DissociateIpamResourceDiscovery.
- Support API GetIpamPoolNextAvailableCidr.
- Support API ListIpamResourceDiscoveryAssociations.
- Support API UpdateIpamResourceDiscovery.
- Update API ListIpamResourceDiscoveries: add param IsShared.
- Update API ListIpamResourceDiscoveries: update response param.


2025-01-23 Version: 2.1.0
- Support API GetIpamPoolAllocation.
- Update API AddIpamPoolCidr: update param ClientToken.
- Update API CreateIpam: update param ClientToken.
- Update API CreateIpamPool: add param ResourceGroupId.
- Update API CreateIpamPool: update param ClientToken.
- Update API CreateIpamPoolAllocation: update param ClientToken.
- Update API CreateIpamScope: add param ResourceGroupId.
- Update API CreateIpamScope: update param ClientToken.
- Update API DeleteIpam: update param ClientToken.
- Update API DeleteIpamPool: update param ClientToken.
- Update API DeleteIpamPoolAllocation: update param ClientToken.
- Update API DeleteIpamPoolCidr: update param ClientToken.
- Update API DeleteIpamScope: update param ClientToken.
- Update API ListIpamPools: update response param.
- Update API ListIpamResourceCidrs: update response param.
- Update API ListIpamScopes: update response param.
- Update API UpdateIpam: update param ClientToken.
- Update API UpdateIpamPool: update param ClientToken.
- Update API UpdateIpamPoolAllocation: update param ClientToken.
- Update API UpdateIpamScope: update param ClientToken.


2024-10-29 Version: 2.0.0
- Support API ListIpamDiscoveredResource.
- Support API ListIpamResourceDiscoveries.
- Support API UpdateIpamPoolAllocation.
- Update API CreateIpamPoolAllocation: add param IpamPoolAllocationDescription.
- Update API CreateIpamPoolAllocation: add param IpamPoolAllocationName.
- Update API DeleteIpamPoolAllocation: delete param Cidr.
- Update API DeleteIpamPoolAllocation: delete param IpamPoolId.
- Update API ListIpamPoolAllocations: add param IpamPoolAllocationName.
- Update API ListIpamPoolAllocations: update response param.


2024-09-23 Version: 1.0.2
- Update API CreateIpam: add param Tag.
- Update API CreateIpamPool: add param AutoImport.
- Update API CreateIpamPool: add param Tag.
- Update API CreateIpamScope: add param Tag.
- Update API ListIpamPoolAllocations: update param IpamPoolId.
- Update API ListIpamPoolAllocations: update response param.
- Update API ListIpamPoolCidrs: update response param.
- Update API ListIpamPools: add param IsShared.
- Update API ListIpamPools: update response param.
- Update API ListIpamResourceCidrs: add param VpcId.
- Update API ListIpamResourceCidrs: update response param.
- Update API ListIpamScopes: update response param.
- Update API ListIpams: update response param.
- Update API ListTagResources: update param ResourceId.
- Update API ListTagResources: update param Tag.
- Update API TagResources: update param ResourceId.
- Update API TagResources: update param Tag.
- Update API UpdateIpamPool: add param AutoImport.


2024-08-28 Version: 1.0.1
- Update API ChangeResourceGroup: update param ResourceType.
- Update API CreateIpam: update param OperatingRegionList.
- Update API CreateIpam: update response param.
- Update API ListIpams: update response param.


2024-06-25 Version: 1.0.0
- Generated python 2023-02-28 for VpcIpam.

