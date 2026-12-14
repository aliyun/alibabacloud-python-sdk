# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SaveTaskForUpdatingRegistrantInfoByIdentityCredentialRequest(DaraModel):
    def __init__(
        self,
        address: str = None,
        city: str = None,
        country: str = None,
        domain_name: List[str] = None,
        email: str = None,
        identity_credential: str = None,
        identity_credential_no: str = None,
        identity_credential_type: str = None,
        lang: str = None,
        postal_code: str = None,
        province: str = None,
        registrant_name: str = None,
        registrant_organization: str = None,
        registrant_type: str = None,
        tel_area: str = None,
        tel_ext: str = None,
        telephone: str = None,
        transfer_out_prohibited: bool = None,
        user_client_ip: str = None,
        zh_address: str = None,
        zh_city: str = None,
        zh_province: str = None,
        zh_registrant_name: str = None,
        zh_registrant_organization: str = None,
    ):
        # The detailed address.
        self.address = address
        # The city.
        self.city = city
        # The country code, such as **CN** and **US**.
        self.country = country
        # The list of domain names.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The email address.
        self.email = email
        # The Base64-encoded image of the identity verification certificate. The image must meet the following requirements:
        # - The image is in **jpg** or **bmp** format.
        # - The size of the original image is **55 KB to 1 MB**.
        # 
        # This parameter is required.
        self.identity_credential = identity_credential
        # The number of the identity verification certificate, such as the ID card number or Unified Social Credit Code.
        # 
        # This parameter is required.
        self.identity_credential_no = identity_credential_no
        # The type of the identity verification certificate. Valid values:
        # - **SFZ**: ID card.
        # - **HZ**: Passport.
        # - **YYZZ**: Business license.
        # - **ORG**: Organization code certificate.
        # - **XYDM**: Unified Social Credit Code certificate.
        # - **TXZ**: Mainland Travel Permit for Hong Kong and Macao Residents.
        # 
        # If the certificate you use is not listed above, see [Supported identity verification certificate types](https://help.aliyun.com/document_detail/72209.html) for the values of the corresponding certificate types.
        # 
        # > Make sure that the selected certificate type matches the certificate you provide.
        # 
        # This parameter is required.
        self.identity_credential_type = identity_credential_type
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The postal code.
        self.postal_code = postal_code
        # The province.
        self.province = province
        # The name of the contact.
        self.registrant_name = registrant_name
        # The name of the domain name registrant.
        self.registrant_organization = registrant_organization
        # The type of the domain name registrant. Valid values:
        # - **1**: Individual.
        # - **2**: Enterprise.
        # 
        # This parameter is required.
        self.registrant_type = registrant_type
        # The country code for the telephone number.
        # 
        # This parameter is required.
        self.tel_area = tel_area
        # The extension number.
        self.tel_ext = tel_ext
        # The telephone number.
        # 
        # This parameter is required.
        self.telephone = telephone
        # Specifies whether to add a transfer prohibition lock, which restricts the domain name from being transferred out within 60 days after the registrant information is updated. Default value: **false**, which indicates that the transfer-out is not restricted.
        # 
        # This parameter is required.
        self.transfer_out_prohibited = transfer_out_prohibited
        # The IP address of the user.
        self.user_client_ip = user_client_ip
        # The address in Chinese.
        self.zh_address = zh_address
        # The city name in Chinese.
        self.zh_city = zh_city
        # The province name in Chinese.
        self.zh_province = zh_province
        # The name of the contact in Chinese.
        self.zh_registrant_name = zh_registrant_name
        # The name of the domain name registrant in Chinese.
        self.zh_registrant_organization = zh_registrant_organization

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.city is not None:
            result['City'] = self.city

        if self.country is not None:
            result['Country'] = self.country

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.email is not None:
            result['Email'] = self.email

        if self.identity_credential is not None:
            result['IdentityCredential'] = self.identity_credential

        if self.identity_credential_no is not None:
            result['IdentityCredentialNo'] = self.identity_credential_no

        if self.identity_credential_type is not None:
            result['IdentityCredentialType'] = self.identity_credential_type

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.postal_code is not None:
            result['PostalCode'] = self.postal_code

        if self.province is not None:
            result['Province'] = self.province

        if self.registrant_name is not None:
            result['RegistrantName'] = self.registrant_name

        if self.registrant_organization is not None:
            result['RegistrantOrganization'] = self.registrant_organization

        if self.registrant_type is not None:
            result['RegistrantType'] = self.registrant_type

        if self.tel_area is not None:
            result['TelArea'] = self.tel_area

        if self.tel_ext is not None:
            result['TelExt'] = self.tel_ext

        if self.telephone is not None:
            result['Telephone'] = self.telephone

        if self.transfer_out_prohibited is not None:
            result['TransferOutProhibited'] = self.transfer_out_prohibited

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        if self.zh_address is not None:
            result['ZhAddress'] = self.zh_address

        if self.zh_city is not None:
            result['ZhCity'] = self.zh_city

        if self.zh_province is not None:
            result['ZhProvince'] = self.zh_province

        if self.zh_registrant_name is not None:
            result['ZhRegistrantName'] = self.zh_registrant_name

        if self.zh_registrant_organization is not None:
            result['ZhRegistrantOrganization'] = self.zh_registrant_organization

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('City') is not None:
            self.city = m.get('City')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('IdentityCredential') is not None:
            self.identity_credential = m.get('IdentityCredential')

        if m.get('IdentityCredentialNo') is not None:
            self.identity_credential_no = m.get('IdentityCredentialNo')

        if m.get('IdentityCredentialType') is not None:
            self.identity_credential_type = m.get('IdentityCredentialType')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PostalCode') is not None:
            self.postal_code = m.get('PostalCode')

        if m.get('Province') is not None:
            self.province = m.get('Province')

        if m.get('RegistrantName') is not None:
            self.registrant_name = m.get('RegistrantName')

        if m.get('RegistrantOrganization') is not None:
            self.registrant_organization = m.get('RegistrantOrganization')

        if m.get('RegistrantType') is not None:
            self.registrant_type = m.get('RegistrantType')

        if m.get('TelArea') is not None:
            self.tel_area = m.get('TelArea')

        if m.get('TelExt') is not None:
            self.tel_ext = m.get('TelExt')

        if m.get('Telephone') is not None:
            self.telephone = m.get('Telephone')

        if m.get('TransferOutProhibited') is not None:
            self.transfer_out_prohibited = m.get('TransferOutProhibited')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        if m.get('ZhAddress') is not None:
            self.zh_address = m.get('ZhAddress')

        if m.get('ZhCity') is not None:
            self.zh_city = m.get('ZhCity')

        if m.get('ZhProvince') is not None:
            self.zh_province = m.get('ZhProvince')

        if m.get('ZhRegistrantName') is not None:
            self.zh_registrant_name = m.get('ZhRegistrantName')

        if m.get('ZhRegistrantOrganization') is not None:
            self.zh_registrant_organization = m.get('ZhRegistrantOrganization')

        return self

