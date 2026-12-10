# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateVpcEndpointAttributeRequest(DaraModel):
    def __init__(
        self,
        address_ip_version: str = None,
        client_token: str = None,
        cross_region_bandwidth: int = None,
        dry_run: bool = None,
        endpoint_description: str = None,
        endpoint_id: str = None,
        endpoint_name: str = None,
        link_type: str = None,
        policy_document: str = None,
        region_id: str = None,
        reset_policy: bool = None,
        zone_affinity_enabled: bool = None,
    ):
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4.
        # - **DualStack**: dual-stack.
        # > To use dual-stack endpoints, both the associated endpoint service and the VPC where the endpoint resides must support dual-stack.
        self.address_ip_version = address_ip_version
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must make sure that it is unique among different requests. The **ClientToken** parameter can contain only ASCII characters.
        self.client_token = client_token
        # The cross-region bandwidth. This parameter is required only when the endpoint and the endpoint service are in different regions. Unit: Mbit/s. Valid values:
        # 
        # - **Minimum value**: 100.
        # - **Maximum value**: limited by the quota of the current account. For more information, see [Quotas and limits](https://www.alibabacloud.com/help/en/privatelink/quotas-and-limits).
        # > To specify this parameter, make sure that you are operating on a cross-region endpoint.
        self.cross_region_bandwidth = cross_region_bandwidth
        # Specifies whether to perform a dry run. Valid values:
        # - **true**: performs a dry run and does not update the properties of the endpoint. The system checks whether the required parameters are specified, the request format is valid, and the service limits are met. If the request fails the dry run, an error message is returned. If the request passes the dry run, the `DryRunOperation` error code is returned.
        # - **false** (default): sends a normal request. If the request passes the dry run, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The description of the endpoint.
        # 
        # The description must be 2 to 256 characters in length and cannot start with `http://` or `https://`.
        self.endpoint_description = endpoint_description
        # The ID of the endpoint that you want to update.
        # 
        # This parameter is required.
        self.endpoint_id = endpoint_id
        # The name of the endpoint. The name must be 2 to 128 characters in length, start with a letter or a Chinese character, and can contain digits, hyphens (-), and underscores (_).
        self.endpoint_name = endpoint_name
        # The link type for the cross-region bandwidth of the endpoint. This parameter takes effect only for cross-region endpoints. If this parameter is not specified, the default value is Gold. Valid values:
        # - Platinum: Platinum.
        # - Gold: Gold.
        # 
        # If you need other link types, contact your account manager.
        self.link_type = link_type
        # The Resource Access Management (RAM) access policy. For more information about access policy definitions, see [Basic elements of access policies](https://help.aliyun.com/document_detail/93738.html).
        self.policy_document = policy_document
        # The region ID of the endpoint that you want to update. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Resets the policy to the default policy.
        self.reset_policy = reset_policy
        # Specifies whether to support nearest access resolution for the endpoint domain name of the connected service. Valid values:
        # 
        # - **true**: yes.
        # - **false**: no.
        self.zone_affinity_enabled = zone_affinity_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cross_region_bandwidth is not None:
            result['CrossRegionBandwidth'] = self.cross_region_bandwidth

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.endpoint_description is not None:
            result['EndpointDescription'] = self.endpoint_description

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.link_type is not None:
            result['LinkType'] = self.link_type

        if self.policy_document is not None:
            result['PolicyDocument'] = self.policy_document

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.reset_policy is not None:
            result['ResetPolicy'] = self.reset_policy

        if self.zone_affinity_enabled is not None:
            result['ZoneAffinityEnabled'] = self.zone_affinity_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CrossRegionBandwidth') is not None:
            self.cross_region_bandwidth = m.get('CrossRegionBandwidth')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EndpointDescription') is not None:
            self.endpoint_description = m.get('EndpointDescription')

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('LinkType') is not None:
            self.link_type = m.get('LinkType')

        if m.get('PolicyDocument') is not None:
            self.policy_document = m.get('PolicyDocument')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResetPolicy') is not None:
            self.reset_policy = m.get('ResetPolicy')

        if m.get('ZoneAffinityEnabled') is not None:
            self.zone_affinity_enabled = m.get('ZoneAffinityEnabled')

        return self

