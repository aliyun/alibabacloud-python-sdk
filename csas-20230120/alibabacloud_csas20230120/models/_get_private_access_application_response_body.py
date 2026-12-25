# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class GetPrivateAccessApplicationResponseBody(DaraModel):
    def __init__(
        self,
        application: main_models.GetPrivateAccessApplicationResponseBodyApplication = None,
        request_id: str = None,
    ):
        # The private access application.
        self.application = application
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.application:
            self.application.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application is not None:
            result['Application'] = self.application.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Application') is not None:
            temp_model = main_models.GetPrivateAccessApplicationResponseBodyApplication()
            self.application = temp_model.from_map(m.get('Application'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetPrivateAccessApplicationResponseBodyApplication(DaraModel):
    def __init__(
        self,
        address_groups: List[main_models.AddressGroup] = None,
        addresses: List[str] = None,
        application_id: str = None,
        auto_generated: int = None,
        browser_access_status: str = None,
        config_mode: str = None,
        connector_ids: List[str] = None,
        create_time: str = None,
        description: str = None,
        download_control_policy_ids: List[str] = None,
        health_check_config: main_models.HealthCheckConfig = None,
        health_check_mode: str = None,
        l_7config: main_models.PAL7Config = None,
        l_7proxy_domain_automatic: str = None,
        l_7proxy_domain_custom: str = None,
        name: str = None,
        policy_ids: List[str] = None,
        port_ranges: List[main_models.GetPrivateAccessApplicationResponseBodyApplicationPortRanges] = None,
        portal_display: main_models.GetPrivateAccessApplicationResponseBodyApplicationPortalDisplay = None,
        protocol: str = None,
        status: str = None,
        tag_ids: List[str] = None,
        unauthorized_access_config: main_models.PAApplicationUnauthorizedAccessConfig = None,
    ):
        # The application address groups. This parameter is required when ConfigMode is set to Precise and cannot be specified when ConfigMode is an empty string.
        self.address_groups = address_groups
        # The addresses of the private access application.
        self.addresses = addresses
        # The ID of the private access application.
        self.application_id = application_id
        # Specifies whether the application is an automatic creation. Valid values:
        # * 0: Manual creation.
        # * 1: Automatic creation.
        self.auto_generated = auto_generated
        # The browser access mode. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.browser_access_status = browser_access_status
        # The configuration mode. Valid values:
        # * Empty string: Default mode.
        # * Precise: Precise mode.
        self.config_mode = config_mode
        # The IDs of the connectors.
        self.connector_ids = connector_ids
        # The time when the private access application was created. The time is in the YYYY-MM-DD HH:mm:ss format.
        self.create_time = create_time
        # The description of the private access application.
        self.description = description
        # The list of download control policy IDs associated with the application.
        self.download_control_policy_ids = download_control_policy_ids
        # The health check configuration. This parameter contains a valid configuration only when the health check mode is Continuous.
        self.health_check_config = health_check_config
        # The health check mode. Valid values:
        # * OnAccess: Checks upon access.
        # * Continuous: Checks continuously.
        self.health_check_mode = health_check_mode
        # The application configuration in browser access mode.
        self.l_7config = l_7config
        # The mapped proxy domain name in browser access mode.
        self.l_7proxy_domain_automatic = l_7proxy_domain_automatic
        # The custom proxy domain name in browser access mode.
        self.l_7proxy_domain_custom = l_7proxy_domain_custom
        # The name of the private access application.
        self.name = name
        # The IDs of the private access policies.
        self.policy_ids = policy_ids
        # The port ranges of the private access application. Multiple port ranges cannot be duplicate or overlap.
        self.port_ranges = port_ranges
        # The application portal display flag.
        self.portal_display = portal_display
        # The protocol of the private access application. Valid values:
        # - **All**: All protocols.
        # - **TCP**: TCP.
        # - **UDP**: UDP.
        self.protocol = protocol
        # The status of the private access application. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.status = status
        # The IDs of the private access tags.
        self.tag_ids = tag_ids
        # The configuration for unauthorized application access requests.
        self.unauthorized_access_config = unauthorized_access_config

    def validate(self):
        if self.address_groups:
            for v1 in self.address_groups:
                 if v1:
                    v1.validate()
        if self.health_check_config:
            self.health_check_config.validate()
        if self.l_7config:
            self.l_7config.validate()
        if self.port_ranges:
            for v1 in self.port_ranges:
                 if v1:
                    v1.validate()
        if self.portal_display:
            self.portal_display.validate()
        if self.unauthorized_access_config:
            self.unauthorized_access_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AddressGroups'] = []
        if self.address_groups is not None:
            for k1 in self.address_groups:
                result['AddressGroups'].append(k1.to_map() if k1 else None)

        if self.addresses is not None:
            result['Addresses'] = self.addresses

        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.auto_generated is not None:
            result['AutoGenerated'] = self.auto_generated

        if self.browser_access_status is not None:
            result['BrowserAccessStatus'] = self.browser_access_status

        if self.config_mode is not None:
            result['ConfigMode'] = self.config_mode

        if self.connector_ids is not None:
            result['ConnectorIds'] = self.connector_ids

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.download_control_policy_ids is not None:
            result['DownloadControlPolicyIds'] = self.download_control_policy_ids

        if self.health_check_config is not None:
            result['HealthCheckConfig'] = self.health_check_config.to_map()

        if self.health_check_mode is not None:
            result['HealthCheckMode'] = self.health_check_mode

        if self.l_7config is not None:
            result['L7Config'] = self.l_7config.to_map()

        if self.l_7proxy_domain_automatic is not None:
            result['L7ProxyDomainAutomatic'] = self.l_7proxy_domain_automatic

        if self.l_7proxy_domain_custom is not None:
            result['L7ProxyDomainCustom'] = self.l_7proxy_domain_custom

        if self.name is not None:
            result['Name'] = self.name

        if self.policy_ids is not None:
            result['PolicyIds'] = self.policy_ids

        result['PortRanges'] = []
        if self.port_ranges is not None:
            for k1 in self.port_ranges:
                result['PortRanges'].append(k1.to_map() if k1 else None)

        if self.portal_display is not None:
            result['PortalDisplay'] = self.portal_display.to_map()

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.status is not None:
            result['Status'] = self.status

        if self.tag_ids is not None:
            result['TagIds'] = self.tag_ids

        if self.unauthorized_access_config is not None:
            result['UnauthorizedAccessConfig'] = self.unauthorized_access_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.address_groups = []
        if m.get('AddressGroups') is not None:
            for k1 in m.get('AddressGroups'):
                temp_model = main_models.AddressGroup()
                self.address_groups.append(temp_model.from_map(k1))

        if m.get('Addresses') is not None:
            self.addresses = m.get('Addresses')

        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('AutoGenerated') is not None:
            self.auto_generated = m.get('AutoGenerated')

        if m.get('BrowserAccessStatus') is not None:
            self.browser_access_status = m.get('BrowserAccessStatus')

        if m.get('ConfigMode') is not None:
            self.config_mode = m.get('ConfigMode')

        if m.get('ConnectorIds') is not None:
            self.connector_ids = m.get('ConnectorIds')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DownloadControlPolicyIds') is not None:
            self.download_control_policy_ids = m.get('DownloadControlPolicyIds')

        if m.get('HealthCheckConfig') is not None:
            temp_model = main_models.HealthCheckConfig()
            self.health_check_config = temp_model.from_map(m.get('HealthCheckConfig'))

        if m.get('HealthCheckMode') is not None:
            self.health_check_mode = m.get('HealthCheckMode')

        if m.get('L7Config') is not None:
            temp_model = main_models.PAL7Config()
            self.l_7config = temp_model.from_map(m.get('L7Config'))

        if m.get('L7ProxyDomainAutomatic') is not None:
            self.l_7proxy_domain_automatic = m.get('L7ProxyDomainAutomatic')

        if m.get('L7ProxyDomainCustom') is not None:
            self.l_7proxy_domain_custom = m.get('L7ProxyDomainCustom')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PolicyIds') is not None:
            self.policy_ids = m.get('PolicyIds')

        self.port_ranges = []
        if m.get('PortRanges') is not None:
            for k1 in m.get('PortRanges'):
                temp_model = main_models.GetPrivateAccessApplicationResponseBodyApplicationPortRanges()
                self.port_ranges.append(temp_model.from_map(k1))

        if m.get('PortalDisplay') is not None:
            temp_model = main_models.GetPrivateAccessApplicationResponseBodyApplicationPortalDisplay()
            self.portal_display = temp_model.from_map(m.get('PortalDisplay'))

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TagIds') is not None:
            self.tag_ids = m.get('TagIds')

        if m.get('UnauthorizedAccessConfig') is not None:
            temp_model = main_models.PAApplicationUnauthorizedAccessConfig()
            self.unauthorized_access_config = temp_model.from_map(m.get('UnauthorizedAccessConfig'))

        return self

class GetPrivateAccessApplicationResponseBodyApplicationPortalDisplay(DaraModel):
    def __init__(
        self,
        client: bool = None,
        mobile: bool = None,
        web: bool = None,
    ):
        # Specifies whether to display the application on the desktop client portal.
        self.client = client
        # Specifies whether to display the application on the mobile client portal.
        self.mobile = mobile
        # Specifies whether to display the application on the portal website.
        self.web = web

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client is not None:
            result['Client'] = self.client

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.web is not None:
            result['Web'] = self.web

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Client') is not None:
            self.client = m.get('Client')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('Web') is not None:
            self.web = m.get('Web')

        return self

class GetPrivateAccessApplicationResponseBodyApplicationPortRanges(DaraModel):
    def __init__(
        self,
        begin: int = None,
        end: int = None,
    ):
        # The start port.
        self.begin = begin
        # The end port.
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

