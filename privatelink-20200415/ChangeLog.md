2026-12-10 Version: 4.0.11
- Update API CreateVpcEndpoint: add request parameters LinkType.
- Update API CreateVpcEndpoint: add request parameters ResourceConfigurationId.
- Update API GetVpcEndpointAttribute: add response parameters Body.LinkType.
- Update API GetVpcEndpointAttribute: add response parameters Body.ResourceConfigurationId.
- Update API ListVpcEndpoints: add request parameters ResourceConfigurationId.
- Update API ListVpcEndpoints: add response parameters Body.Endpoints.$.LinkType.
- Update API ListVpcEndpoints: add response parameters Body.Endpoints.$.ResourceConfigurationId.
- Update API UpdateVpcEndpointAttribute: add request parameters LinkType.


2026-12-04 Version: 4.0.10
- Generated python 2020-04-15 for Privatelink.

2026-06-11 Version: 4.0.8
- Update API DescribeZones: add request parameters CrossRegion.
- Update API DescribeZones: add request parameters CrossRegionSide.


2026-02-05 Version: 4.0.7
- Update API CreateVpcEndpointService: add response parameters Body.SupportedRegionSet.$.SupportedRegionId.
- Update API GetVpcEndpointServiceAttribute: add response parameters Body.SupportedRegionSet.$.SupportedRegionId.
- Update API ListVpcEndpointServices: add response parameters Body.Services.$.SupportedRegionSet.$.SupportedRegionId.


2026-01-21 Version: 4.0.6
- Update API CreateVpcEndpoint: add request parameters CrossRegionBandwidth.
- Update API CreateVpcEndpoint: add request parameters ServiceRegionId.
- Update API CreateVpcEndpoint: add response parameters Body.CrossRegionBandwidth.
- Update API CreateVpcEndpoint: add response parameters Body.ServiceRegionId.
- Update API CreateVpcEndpointService: add request parameters SupportedRegionList.
- Update API CreateVpcEndpointService: add response parameters Body.SupportedRegionSet.
- Update API GetVpcEndpointAttribute: add response parameters Body.CrossRegionBandwidth.
- Update API GetVpcEndpointAttribute: add response parameters Body.ServiceRegionId.
- Update API GetVpcEndpointServiceAttribute: add response parameters Body.SupportedRegionSet.
- Update API ListVpcEndpointConnections: add response parameters Body.Connections.$.EndpointRegionId.
- Update API ListVpcEndpointConnections: add response parameters Body.Connections.$.ServiceRegionId.
- Update API ListVpcEndpointServices: add response parameters Body.Services.$.SupportedRegionSet.
- Update API ListVpcEndpointServicesByEndUser: add request parameters ServiceRegionId.
- Update API ListVpcEndpoints: add request parameters ServiceRegionId.
- Update API ListVpcEndpoints: add response parameters Body.Endpoints.$.CrossRegionBandwidth.
- Update API ListVpcEndpoints: add response parameters Body.Endpoints.$.ServiceRegionId.
- Update API UpdateVpcEndpointAttribute: add request parameters CrossRegionBandwidth.
- Update API UpdateVpcEndpointServiceAttribute: add request parameters AddSupportedRegionSet.
- Update API UpdateVpcEndpointServiceAttribute: add request parameters DeleteSupportedRegionSet.


2025-12-09 Version: 4.0.5
- Update API ListVpcEndpointServicesByEndUser: add response parameters Body.Services.$.AutoAcceptEnabled.
- Update API ListVpcEndpointServicesByEndUser: add response parameters Body.Services.$.VpcEndpointPolicySupported.
- Update API UpdateVpcEndpointAttribute: add request parameters ResetPolicy.


2025-12-08 Version: 4.0.4
- Update API EnableVpcEndpointConnection: add request parameters TrafficControlMode.
- Update API ListVpcEndpointConnections: add response parameters Body.Connections.$.TrafficControlMode.
- Update API UpdateVpcEndpointConnectionAttribute: add request parameters TrafficControlMode.


2025-10-30 Version: 4.0.3
- Update API CreateVpcEndpoint: add request parameters ZoneAffinityEnabled.
- Update API CreateVpcEndpoint: add response parameters Body.ZoneAffinityEnabled.
- Update API ListVpcEndpointServicesByEndUser: add response parameters Body.Services.$.ZoneAffinityEnabled.
- Update API UpdateVpcEndpointAttribute: add request parameters ZoneAffinityEnabled.


2025-02-10 Version: 4.0.2
- Update API AddZoneToVpcEndpoint: add param Ipv6Address.
- Update API CreateVpcEndpoint: add param AddressIpVersion.
- Update API CreateVpcEndpoint: update param Zone.
- Update API CreateVpcEndpoint: update response param.
- Update API CreateVpcEndpointService: add param AddressIpVersion.
- Update API CreateVpcEndpointService: update param ServiceSupportIPv6.
- Update API CreateVpcEndpointService: update response param.
- Update API DescribeRegions: add param ServiceResourceType.
- Update API DescribeRegions: update response param.
- Update API DescribeZones: add param ServiceResourceType.
- Update API GetVpcEndpointAttribute: update response param.
- Update API GetVpcEndpointServiceAttribute: update response param.
- Update API ListVpcEndpointServices: add param AddressIpVersion.
- Update API ListVpcEndpointServices: update response param.
- Update API ListVpcEndpointServicesByEndUser: update response param.
- Update API ListVpcEndpoints: add param AddressIpVersion.
- Update API ListVpcEndpoints: update response param.
- Update API UpdateVpcEndpointAttribute: add param AddressIpVersion.
- Update API UpdateVpcEndpointServiceAttribute: add param AddressIpVersion.
- Update API UpdateVpcEndpointServiceAttribute: update param ServiceSupportIPv6.


2024-06-21 Version: 4.0.1
- Update API ChangeResourceGroup: add param ResourceType.
- Update API ChangeResourceGroup: delete param ResourceRegionId.
- Update API CreateVpcEndpoint: add param PolicyDocument.
- Update API GetVpcEndpointAttribute: update response param.
- Update API ListVpcEndpointSecurityGroups: update response param.
- Update API ListVpcEndpointZones: update response param.
- Update API ListVpcEndpoints: update response param.
- Update API UpdateVpcEndpointAttribute: add param PolicyDocument.
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceAllocateMode.
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceReplaceMode.


2024-02-26 Version: 4.0.0
- Update API ChangeResourceGroup: add param ResourceType.
- Update API ChangeResourceGroup: delete param ResourceRegionId.
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceAllocateMode.
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceReplaceMode.


2024-02-21 Version: 3.1.1
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceAllocateMode.
- Update API UpdateVpcEndpointZoneConnectionResourceAttribute: update param ResourceReplaceMode.


2023-11-23 Version: 3.1.0
- Generated python 2020-04-15 for Privatelink.

2023-11-03 Version: 3.0.1
- Generated python 2020-04-15 for Privatelink.

2023-09-27 Version: 3.0.0
- Generated python 2020-04-15 for Privatelink.

2023-07-05 Version: 2.0.0
- Add latest update.

2022-10-13 Version: 1.0.13
- Support resource scheduler.

2022-10-13 Version: 1.0.12
- Support resource scheduler.

2022-09-14 Version: 1.0.11
- Support resource scheduler.

2022-07-15 Version: 1.0.10
- Support resource scheduler.

2022-07-13 Version: 1.0.9
- Support resource scheduler.

2022-05-25 Version: 1.0.8
- Support resource scheduler.

2022-01-07 Version: 1.0.7
- Support resource scheduler.

2021-12-17 Version: 1.0.6
- Support Endpoint Protect.

2021-12-03 Version: 1.0.5
- Support EndpointType and ServiceType.

