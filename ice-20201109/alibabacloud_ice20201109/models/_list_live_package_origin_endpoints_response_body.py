# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class ListLivePackageOriginEndpointsResponseBody(DaraModel):
    def __init__(
        self,
        live_package_origin_endpoints: List[main_models.ListLivePackageOriginEndpointsResponseBodyLivePackageOriginEndpoints] = None,
        page_no: int = None,
        page_size: int = None,
        request_id: str = None,
        sort_by: str = None,
        total_count: int = None,
    ):
        # The live packaging origin endpoints.
        self.live_package_origin_endpoints = live_package_origin_endpoints
        # The page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The unique ID of the request.
        self.request_id = request_id
        # The sorting order. Valid values:
        # - `asc`: Ascending order.
        # - `desc`: Descending order.
        # Default value: `desc`.
        self.sort_by = sort_by
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.live_package_origin_endpoints:
            for v1 in self.live_package_origin_endpoints:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['LivePackageOriginEndpoints'] = []
        if self.live_package_origin_endpoints is not None:
            for k1 in self.live_package_origin_endpoints:
                result['LivePackageOriginEndpoints'].append(k1.to_map() if k1 else None)

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.live_package_origin_endpoints = []
        if m.get('LivePackageOriginEndpoints') is not None:
            for k1 in m.get('LivePackageOriginEndpoints'):
                temp_model = main_models.ListLivePackageOriginEndpointsResponseBodyLivePackageOriginEndpoints()
                self.live_package_origin_endpoints.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListLivePackageOriginEndpointsResponseBodyLivePackageOriginEndpoints(DaraModel):
    def __init__(
        self,
        authorization_code: str = None,
        channel_name: str = None,
        create_time: str = None,
        description: str = None,
        endpoint_name: str = None,
        endpoint_url: str = None,
        group_name: str = None,
        ip_blacklist: str = None,
        ip_whitelist: str = None,
        last_modified: str = None,
        manifest_name: str = None,
        protocol: str = None,
        timeshift_vision: int = None,
    ):
        # The authorization code.
        self.authorization_code = authorization_code
        # The name of the channel.
        self.channel_name = channel_name
        # The creation time. The time is displayed in the ISO 8601 standard in UTC (ending with Z).
        self.create_time = create_time
        # The description of the endpoint.
        self.description = description
        # The name of the endpoint.
        self.endpoint_name = endpoint_name
        # The URL of the endpoint.
        self.endpoint_url = endpoint_url
        # The name of the channel group.
        self.group_name = group_name
        # The IP blacklist.
        self.ip_blacklist = ip_blacklist
        # The IP whitelist.
        self.ip_whitelist = ip_whitelist
        # The time when the endpoint was last modified.
        self.last_modified = last_modified
        # The name of the manifest.
        self.manifest_name = manifest_name
        # The distribution protocol.
        self.protocol = protocol
        # The time-shift duration in days.
        self.timeshift_vision = timeshift_vision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_code is not None:
            result['AuthorizationCode'] = self.authorization_code

        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.endpoint_url is not None:
            result['EndpointUrl'] = self.endpoint_url

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.ip_blacklist is not None:
            result['IpBlacklist'] = self.ip_blacklist

        if self.ip_whitelist is not None:
            result['IpWhitelist'] = self.ip_whitelist

        if self.last_modified is not None:
            result['LastModified'] = self.last_modified

        if self.manifest_name is not None:
            result['ManifestName'] = self.manifest_name

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.timeshift_vision is not None:
            result['TimeshiftVision'] = self.timeshift_vision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationCode') is not None:
            self.authorization_code = m.get('AuthorizationCode')

        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('EndpointUrl') is not None:
            self.endpoint_url = m.get('EndpointUrl')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('IpBlacklist') is not None:
            self.ip_blacklist = m.get('IpBlacklist')

        if m.get('IpWhitelist') is not None:
            self.ip_whitelist = m.get('IpWhitelist')

        if m.get('LastModified') is not None:
            self.last_modified = m.get('LastModified')

        if m.get('ManifestName') is not None:
            self.manifest_name = m.get('ManifestName')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('TimeshiftVision') is not None:
            self.timeshift_vision = m.get('TimeshiftVision')

        return self

