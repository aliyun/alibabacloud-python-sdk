# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class UpdatePrivateAccessApplicationL7SwitchRequest(DaraModel):
    def __init__(
        self,
        application_id: str = None,
        dev_tag_mark_status: str = None,
        download_audit_status: str = None,
        port_ranges: List[main_models.UpdatePrivateAccessApplicationL7SwitchRequestPortRanges] = None,
        src_ip_mark_status: str = None,
        status: str = None,
        timeout_sec: int = None,
        url_access_mode: str = None,
        url_access_paths: List[main_models.UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPaths] = None,
        url_access_paths_v2: List[main_models.UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPathsV2] = None,
        user_mark_status: str = None,
        zero_trust_status: str = None,
    ):
        # The ID of the internal access application. Required.
        self.application_id = application_id
        # The device tag marking switch. Required. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.dev_tag_mark_status = dev_tag_mark_status
        # The download audit switch for sensitive applications. Optional. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.download_audit_status = download_audit_status
        # The port ranges for the internal access application. Multiple port ranges must not be duplicated or overlap. You can specify up to 50 port ranges. This parameter takes effect and is verified only when Status is set to **Enabled**. If this parameter is not specified or an empty set is specified when Status is set to **Enabled**, the default ports 80, 443, 8080, and 465 are used. The effective ports are the intersection of the ports specified in this request and the configured port ranges of the internal access application.
        self.port_ranges = port_ranges
        # The source IP marking switch. Required. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.src_ip_mark_status = src_ip_mark_status
        # The master switch for the Layer 7 access switch of the internal access application. Required. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # 
        # When this parameter is set to **Disabled**, PortRanges is neither verified nor saved.
        self.status = status
        # The request timeout period in seconds. Valid values: 1 to 3600. Default value: 60. If this parameter is not specified or an invalid value is specified, the default value 60 is used.
        self.timeout_sec = timeout_sec
        # The URL list type of the application, which takes effect for all rule groups. Allow indicates a whitelist, which allows only requests that match any rule group. Block indicates a blacklist, which blocks only requests that match any rule group. If no valid rules exist, access is not restricted. If this parameter is not specified, the original list type is retained. For the first configuration, the default value is Allow.
        self.url_access_mode = url_access_mode
        # The URL access whitelist rules for the application. You can specify up to 20 rule groups. The size of the JSON-serialized string cannot exceed 2,048 bytes. This parameter takes effect only when Status is set to Enabled. A request passes the URL check only when both the path and the method match any rule group. Otherwise, the request is blocked. Requests that are already blocked by access policies are not allowed even if they pass the URL check. If this parameter is not specified or an empty array is specified, the original rules are cleared. The rules are also cleared when Status is set to Disabled.
        self.url_access_paths = url_access_paths
        # The list of URL access rule groups for the application, committed as a JSON array. You can specify up to 20 groups. This parameter takes effect only when application access hardening is enabled. A request matches a rule group only when both the request path and the request method meet the conditions of the same group. Do not specify this parameter and UrlAccessPaths at the same time. If you specify an empty array, omit both path parameters, or disable application access hardening, the original rules are cleared.
        self.url_access_paths_v2 = url_access_paths_v2
        # The user marking switch. Required. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.user_mark_status = user_mark_status
        # The host anti-bypass switch. Required. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.zero_trust_status = zero_trust_status

    def validate(self):
        if self.port_ranges:
            for v1 in self.port_ranges:
                 if v1:
                    v1.validate()
        if self.url_access_paths:
            for v1 in self.url_access_paths:
                 if v1:
                    v1.validate()
        if self.url_access_paths_v2:
            for v1 in self.url_access_paths_v2:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.dev_tag_mark_status is not None:
            result['DevTagMarkStatus'] = self.dev_tag_mark_status

        if self.download_audit_status is not None:
            result['DownloadAuditStatus'] = self.download_audit_status

        result['PortRanges'] = []
        if self.port_ranges is not None:
            for k1 in self.port_ranges:
                result['PortRanges'].append(k1.to_map() if k1 else None)

        if self.src_ip_mark_status is not None:
            result['SrcIpMarkStatus'] = self.src_ip_mark_status

        if self.status is not None:
            result['Status'] = self.status

        if self.timeout_sec is not None:
            result['TimeoutSec'] = self.timeout_sec

        if self.url_access_mode is not None:
            result['UrlAccessMode'] = self.url_access_mode

        result['UrlAccessPaths'] = []
        if self.url_access_paths is not None:
            for k1 in self.url_access_paths:
                result['UrlAccessPaths'].append(k1.to_map() if k1 else None)

        result['UrlAccessPathsV2'] = []
        if self.url_access_paths_v2 is not None:
            for k1 in self.url_access_paths_v2:
                result['UrlAccessPathsV2'].append(k1.to_map() if k1 else None)

        if self.user_mark_status is not None:
            result['UserMarkStatus'] = self.user_mark_status

        if self.zero_trust_status is not None:
            result['ZeroTrustStatus'] = self.zero_trust_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('DevTagMarkStatus') is not None:
            self.dev_tag_mark_status = m.get('DevTagMarkStatus')

        if m.get('DownloadAuditStatus') is not None:
            self.download_audit_status = m.get('DownloadAuditStatus')

        self.port_ranges = []
        if m.get('PortRanges') is not None:
            for k1 in m.get('PortRanges'):
                temp_model = main_models.UpdatePrivateAccessApplicationL7SwitchRequestPortRanges()
                self.port_ranges.append(temp_model.from_map(k1))

        if m.get('SrcIpMarkStatus') is not None:
            self.src_ip_mark_status = m.get('SrcIpMarkStatus')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TimeoutSec') is not None:
            self.timeout_sec = m.get('TimeoutSec')

        if m.get('UrlAccessMode') is not None:
            self.url_access_mode = m.get('UrlAccessMode')

        self.url_access_paths = []
        if m.get('UrlAccessPaths') is not None:
            for k1 in m.get('UrlAccessPaths'):
                temp_model = main_models.UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPaths()
                self.url_access_paths.append(temp_model.from_map(k1))

        self.url_access_paths_v2 = []
        if m.get('UrlAccessPathsV2') is not None:
            for k1 in m.get('UrlAccessPathsV2'):
                temp_model = main_models.UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPathsV2()
                self.url_access_paths_v2.append(temp_model.from_map(k1))

        if m.get('UserMarkStatus') is not None:
            self.user_mark_status = m.get('UserMarkStatus')

        if m.get('ZeroTrustStatus') is not None:
            self.zero_trust_status = m.get('ZeroTrustStatus')

        return self

class UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPathsV2(DaraModel):
    def __init__(
        self,
        allow_methods: List[str] = None,
        urls: List[str] = None,
    ):
        # The list of HTTP request methods to match in this group. A whitelist allows only matched requests, and a blacklist blocks matched requests. If only paths are specified, all request methods are matched. If both paths and request methods are empty, this group is ignored.
        self.allow_methods = allow_methods
        # The list of URL paths in this group. The number of paths in each group cannot exceed the value of UrlAccessPathLimit, and you can specify up to 20 wildcard paths. If only request methods are specified, all paths are matched.
        self.urls = urls

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_methods is not None:
            result['AllowMethods'] = self.allow_methods

        if self.urls is not None:
            result['Urls'] = self.urls

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowMethods') is not None:
            self.allow_methods = m.get('AllowMethods')

        if m.get('Urls') is not None:
            self.urls = m.get('Urls')

        return self

class UpdatePrivateAccessApplicationL7SwitchRequestUrlAccessPaths(DaraModel):
    def __init__(
        self,
        allow_methods: List[str] = None,
        urls: List[str] = None,
    ):
        # The list of HTTP request methods allowed for the paths in this group. You can specify up to 7 methods. If this parameter is not specified or an empty array is specified, the request methods are not restricted.
        self.allow_methods = allow_methods
        # The list of URL paths allowed for access in this group. You must specify at least 1 path and up to 20 paths. The paths match the path part of the request, excluding the protocol, domain name, and query parameters.
        self.urls = urls

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_methods is not None:
            result['AllowMethods'] = self.allow_methods

        if self.urls is not None:
            result['Urls'] = self.urls

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowMethods') is not None:
            self.allow_methods = m.get('AllowMethods')

        if m.get('Urls') is not None:
            self.urls = m.get('Urls')

        return self

class UpdatePrivateAccessApplicationL7SwitchRequestPortRanges(DaraModel):
    def __init__(
        self,
        begin: int = None,
        end: int = None,
    ):
        # The start port. The value must be less than or equal to the end port.
        self.begin = begin
        # The end port. The value must be greater than or equal to the start port.
        self.end = end

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin is not None:
            result['Begin'] = self.begin

        if self.end is not None:
            result['End'] = self.end

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Begin') is not None:
            self.begin = m.get('Begin')

        if m.get('End') is not None:
            self.end = m.get('End')

        return self

