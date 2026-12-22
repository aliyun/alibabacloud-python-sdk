# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20211001 import models as main_models
from darabonba.model import DaraModel

class ModifyDefenseResourceXffRequest(DaraModel):
    def __init__(
        self,
        acw_cookie_status: int = None,
        acw_secure_status: int = None,
        acw_v3secure_status: int = None,
        cookie_config: main_models.ModifyDefenseResourceXffRequestCookieConfig = None,
        custom_headers: List[str] = None,
        description: str = None,
        instance_id: str = None,
        region_id: str = None,
        resource: str = None,
        resource_manager_resource_group_id: str = None,
        response_headers: List[main_models.ModifyDefenseResourceXffRequestResponseHeaders] = None,
        xff_status: int = None,
    ):
        # The status of the tracking cookie switch. Valid values:
        # 
        # - **0**: Disabled.
        # 
        # - **1** (default): Enabled.
        self.acw_cookie_status = acw_cookie_status
        # The status of the Secure attribute for the tracking cookie. Valid values:
        # 
        # - **0** (default): Disabled.
        # 
        # - **1**: Enabled.
        self.acw_secure_status = acw_secure_status
        # The status of the Secure attribute for the slider cookie. Valid values:
        # 
        # - **0** (default): Disabled.
        # 
        # - **1**: Enabled.
        self.acw_v3secure_status = acw_v3secure_status
        # The aggregated configuration of cookie attributes.
        self.cookie_config = cookie_config
        # The list of specified header fields.
        # 
        # > The first IP address in the specified header field is used as the source IP address of the client to prevent X-Forwarded-For (XFF) spoofing. If multiple headers are specified, the system attempts to obtain the source IP address in sequence. If the first header does not contain an IP address, the system checks the second header, and so on. If no IP address is found in any of the specified headers, the first IP address in the X-Forwarded-For header is used.
        self.custom_headers = custom_headers
        # The description of the protected object. The description can be up to 128 characters in length and can contain Chinese characters, English letters, digits, half-width spaces, underscores (_), colons (:), periods (.), and hyphens (-).
        self.description = description
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query instance ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The name of the protected object.
        # 
        # > The protected object must be added to WAF. You can call the [DescribeDefenseResources](https://help.aliyun.com/document_detail/461612.html) operation to query the name of the protected object.
        # 
        # This parameter is required.
        self.resource = resource
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id
        # The response header parameters.
        self.response_headers = response_headers
        # Specifies whether a Layer 7 proxy, such as Anti-DDoS or CDN, is enabled before WAF. Valid values:
        # 
        # - **0** (default): The proxy is disabled.
        # 
        # - **1**: The proxy is enabled.
        # 
        # This parameter is required.
        self.xff_status = xff_status

    def validate(self):
        if self.cookie_config:
            self.cookie_config.validate()
        if self.response_headers:
            for v1 in self.response_headers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acw_cookie_status is not None:
            result['AcwCookieStatus'] = self.acw_cookie_status

        if self.acw_secure_status is not None:
            result['AcwSecureStatus'] = self.acw_secure_status

        if self.acw_v3secure_status is not None:
            result['AcwV3SecureStatus'] = self.acw_v3secure_status

        if self.cookie_config is not None:
            result['CookieConfig'] = self.cookie_config.to_map()

        if self.custom_headers is not None:
            result['CustomHeaders'] = self.custom_headers

        if self.description is not None:
            result['Description'] = self.description

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource is not None:
            result['Resource'] = self.resource

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        result['ResponseHeaders'] = []
        if self.response_headers is not None:
            for k1 in self.response_headers:
                result['ResponseHeaders'].append(k1.to_map() if k1 else None)

        if self.xff_status is not None:
            result['XffStatus'] = self.xff_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcwCookieStatus') is not None:
            self.acw_cookie_status = m.get('AcwCookieStatus')

        if m.get('AcwSecureStatus') is not None:
            self.acw_secure_status = m.get('AcwSecureStatus')

        if m.get('AcwV3SecureStatus') is not None:
            self.acw_v3secure_status = m.get('AcwV3SecureStatus')

        if m.get('CookieConfig') is not None:
            temp_model = main_models.ModifyDefenseResourceXffRequestCookieConfig()
            self.cookie_config = temp_model.from_map(m.get('CookieConfig'))

        if m.get('CustomHeaders') is not None:
            self.custom_headers = m.get('CustomHeaders')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Resource') is not None:
            self.resource = m.get('Resource')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        self.response_headers = []
        if m.get('ResponseHeaders') is not None:
            for k1 in m.get('ResponseHeaders'):
                temp_model = main_models.ModifyDefenseResourceXffRequestResponseHeaders()
                self.response_headers.append(temp_model.from_map(k1))

        if m.get('XffStatus') is not None:
            self.xff_status = m.get('XffStatus')

        return self

class ModifyDefenseResourceXffRequestResponseHeaders(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the specified custom response header.
        self.key = key
        # The value of the specified custom response header.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ModifyDefenseResourceXffRequestCookieConfig(DaraModel):
    def __init__(
        self,
        acw_sc_v3same_site: str = None,
        acw_tc_same_site: str = None,
    ):
        # The SameSite policy of the slider cookie. Valid values:
        # 
        # - **None**: None.
        # 
        # - **Lax**: Lax.
        # 
        # - **Strict**: Strict.
        # 
        # > An empty string indicates that the SameSite attribute is not configured.   
        # If the SameSite policy is set to None, the Secure attribute must be enabled for the cookie.
        self.acw_sc_v3same_site = acw_sc_v3same_site
        # The SameSite policy of the tracking cookie. Valid values:
        # 
        # - **None**: None.
        # 
        # - **Lax**: Lax.
        # 
        # - **Strict**: Strict.
        # 
        # > An empty string indicates that the SameSite attribute is not configured.  
        # If the SameSite policy is set to None, the Secure attribute must be enabled for the cookie.
        self.acw_tc_same_site = acw_tc_same_site

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acw_sc_v3same_site is not None:
            result['AcwScV3SameSite'] = self.acw_sc_v3same_site

        if self.acw_tc_same_site is not None:
            result['AcwTcSameSite'] = self.acw_tc_same_site

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcwScV3SameSite') is not None:
            self.acw_sc_v3same_site = m.get('AcwScV3SameSite')

        if m.get('AcwTcSameSite') is not None:
            self.acw_tc_same_site = m.get('AcwTcSameSite')

        return self

