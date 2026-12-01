# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_appstream_center20210220 import models as main_models
from darabonba.model import DaraModel

class FindIdpListByLoginIdentifierResponseBody(DaraModel):
    def __init__(
        self,
        idp_infos: List[main_models.FindIdpListByLoginIdentifierResponseBodyIdpInfos] = None,
        office_site_info: main_models.FindIdpListByLoginIdentifierResponseBodyOfficeSiteInfo = None,
        pop_region_config: Dict[str, str] = None,
        profile_region: str = None,
        request_id: str = None,
        tenant_alias_info: main_models.FindIdpListByLoginIdentifierResponseBodyTenantAliasInfo = None,
    ):
        # The identity provider information.
        self.idp_infos = idp_infos
        # The queried office network information.
        self.office_site_info = office_site_info
        # The central service request URL, used for service high availability scenarios.
        self.pop_region_config = pop_region_config
        # The site to which the account belongs.
        self.profile_region = profile_region
        # The request ID.
        self.request_id = request_id
        # The enterprise identifier information.
        self.tenant_alias_info = tenant_alias_info

    def validate(self):
        if self.idp_infos:
            for v1 in self.idp_infos:
                 if v1:
                    v1.validate()
        if self.office_site_info:
            self.office_site_info.validate()
        if self.tenant_alias_info:
            self.tenant_alias_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['IdpInfos'] = []
        if self.idp_infos is not None:
            for k1 in self.idp_infos:
                result['IdpInfos'].append(k1.to_map() if k1 else None)

        if self.office_site_info is not None:
            result['OfficeSiteInfo'] = self.office_site_info.to_map()

        if self.pop_region_config is not None:
            result['PopRegionConfig'] = self.pop_region_config

        if self.profile_region is not None:
            result['ProfileRegion'] = self.profile_region

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.tenant_alias_info is not None:
            result['TenantAliasInfo'] = self.tenant_alias_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.idp_infos = []
        if m.get('IdpInfos') is not None:
            for k1 in m.get('IdpInfos'):
                temp_model = main_models.FindIdpListByLoginIdentifierResponseBodyIdpInfos()
                self.idp_infos.append(temp_model.from_map(k1))

        if m.get('OfficeSiteInfo') is not None:
            temp_model = main_models.FindIdpListByLoginIdentifierResponseBodyOfficeSiteInfo()
            self.office_site_info = temp_model.from_map(m.get('OfficeSiteInfo'))

        if m.get('PopRegionConfig') is not None:
            self.pop_region_config = m.get('PopRegionConfig')

        if m.get('ProfileRegion') is not None:
            self.profile_region = m.get('ProfileRegion')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TenantAliasInfo') is not None:
            temp_model = main_models.FindIdpListByLoginIdentifierResponseBodyTenantAliasInfo()
            self.tenant_alias_info = temp_model.from_map(m.get('TenantAliasInfo'))

        return self

class FindIdpListByLoginIdentifierResponseBodyTenantAliasInfo(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        is_login_by_cipher_param: str = None,
        prefer_vpc_access: bool = None,
        tenant_alias: str = None,
        vpc_access_address: str = None,
    ):
        # The allowed network connectivity for the client.
        self.access_type = access_type
        # Specifies whether to use ciphertext parameters for logon.
        self.is_login_by_cipher_param = is_login_by_cipher_param
        # Specifies whether to prefer VPC access.
        self.prefer_vpc_access = prefer_vpc_access
        # The enterprise identifier.
        self.tenant_alias = tenant_alias
        # The VPC access address.
        self.vpc_access_address = vpc_access_address

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.is_login_by_cipher_param is not None:
            result['IsLoginByCipherParam'] = self.is_login_by_cipher_param

        if self.prefer_vpc_access is not None:
            result['PreferVpcAccess'] = self.prefer_vpc_access

        if self.tenant_alias is not None:
            result['TenantAlias'] = self.tenant_alias

        if self.vpc_access_address is not None:
            result['VpcAccessAddress'] = self.vpc_access_address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('IsLoginByCipherParam') is not None:
            self.is_login_by_cipher_param = m.get('IsLoginByCipherParam')

        if m.get('PreferVpcAccess') is not None:
            self.prefer_vpc_access = m.get('PreferVpcAccess')

        if m.get('TenantAlias') is not None:
            self.tenant_alias = m.get('TenantAlias')

        if m.get('VpcAccessAddress') is not None:
            self.vpc_access_address = m.get('VpcAccessAddress')

        return self

class FindIdpListByLoginIdentifierResponseBodyOfficeSiteInfo(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        office_site_id: str = None,
        prefer_vpc_access: bool = None,
        provider_id: str = None,
        region_id: str = None,
        sso_service_url: str = None,
        vpc_access_address: str = None,
    ):
        # The allowed network connectivity for the client.
        self.access_type = access_type
        # The office network ID.
        self.office_site_id = office_site_id
        # Specifies whether to prefer VPC access.
        self.prefer_vpc_access = prefer_vpc_access
        # The BID of the account to which the office network belongs.
        self.provider_id = provider_id
        # The region ID.
        self.region_id = region_id
        # The SSO service URL.
        self.sso_service_url = sso_service_url
        # The VPC access address.
        self.vpc_access_address = vpc_access_address

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.prefer_vpc_access is not None:
            result['PreferVpcAccess'] = self.prefer_vpc_access

        if self.provider_id is not None:
            result['ProviderId'] = self.provider_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sso_service_url is not None:
            result['SsoServiceUrl'] = self.sso_service_url

        if self.vpc_access_address is not None:
            result['VpcAccessAddress'] = self.vpc_access_address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('PreferVpcAccess') is not None:
            self.prefer_vpc_access = m.get('PreferVpcAccess')

        if m.get('ProviderId') is not None:
            self.provider_id = m.get('ProviderId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SsoServiceUrl') is not None:
            self.sso_service_url = m.get('SsoServiceUrl')

        if m.get('VpcAccessAddress') is not None:
            self.vpc_access_address = m.get('VpcAccessAddress')

        return self



class FindIdpListByLoginIdentifierResponseBodyIdpInfos(DaraModel):
    def __init__(
        self,
        account_type: str = None,
        cookies: str = None,
        idp_id: str = None,
        idp_name: str = None,
        idp_name_en: str = None,
        idp_provider: str = None,
        jump_switch: str = None,
        sso_protocol: str = None,
        sso_service_url: str = None,
    ):
        # The account type.
        self.account_type = account_type
        # The cookies that the client needs to write to the application to implement in-app single sign-on by using cookies.
        self.cookies = cookies
        # The configuration ID of the identity provider to which the user belongs.
        self.idp_id = idp_id
        # The name of the user identity provider.
        self.idp_name = idp_name
        # The English name.
        self.idp_name_en = idp_name_en
        # The resource provider to which the application belongs.
        self.idp_provider = idp_provider
        # Specifies whether to redirect to the browser for logon.
        self.jump_switch = jump_switch
        # The SSO protocol type.
        self.sso_protocol = sso_protocol
        # The SSO service URL.
        self.sso_service_url = sso_service_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_type is not None:
            result['AccountType'] = self.account_type

        if self.cookies is not None:
            result['Cookies'] = self.cookies

        if self.idp_id is not None:
            result['IdpId'] = self.idp_id

        if self.idp_name is not None:
            result['IdpName'] = self.idp_name

        if self.idp_name_en is not None:
            result['IdpNameEN'] = self.idp_name_en

        if self.idp_provider is not None:
            result['IdpProvider'] = self.idp_provider

        if self.jump_switch is not None:
            result['JumpSwitch'] = self.jump_switch

        if self.sso_protocol is not None:
            result['SsoProtocol'] = self.sso_protocol

        if self.sso_service_url is not None:
            result['SsoServiceUrl'] = self.sso_service_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountType') is not None:
            self.account_type = m.get('AccountType')

        if m.get('Cookies') is not None:
            self.cookies = m.get('Cookies')

        if m.get('IdpId') is not None:
            self.idp_id = m.get('IdpId')

        if m.get('IdpName') is not None:
            self.idp_name = m.get('IdpName')

        if m.get('IdpNameEN') is not None:
            self.idp_name_en = m.get('IdpNameEN')

        if m.get('IdpProvider') is not None:
            self.idp_provider = m.get('IdpProvider')

        if m.get('JumpSwitch') is not None:
            self.jump_switch = m.get('JumpSwitch')

        if m.get('SsoProtocol') is not None:
            self.sso_protocol = m.get('SsoProtocol')

        if m.get('SsoServiceUrl') is not None:
            self.sso_service_url = m.get('SsoServiceUrl')

        return self

