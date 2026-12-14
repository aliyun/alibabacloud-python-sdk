# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_domain20180129 import models as main_models
from darabonba.model import DaraModel

class RealNameContactData(DaraModel):
    def __init__(
        self,
        contactor: main_models.RealNameContactDataContactor = None,
        key: str = None,
        product_contacts: List[main_models.RealNameContactDataProductContacts] = None,
        real_name_credentials: List[main_models.RealNameContactDataRealNameCredentials] = None,
        real_name_evidence: main_models.RealNameContactDataRealNameEvidence = None,
    ):
        # The registrant and contact information, including names or organization names in Chinese and English, as well as telephone and fax numbers.
        # 
        # This parameter is required.
        self.contactor = contactor
        # The unique non-empty alias for the information within the current request, which is referenced by ContactInfoKey in the domain name details.
        # 
        # This parameter is required.
        self.key = key
        # The additional information provided by full suffix and optional target product. This parameter is optional if not needed.
        self.product_contacts = product_contacts
        # The existing set of real-name certificates for the contact.
        self.real_name_credentials = real_name_credentials
        # The existing real-name verification results of the contact. A single audit artifact comes from the same applicable successful result.
        self.real_name_evidence = real_name_evidence

    def validate(self):
        if self.contactor:
            self.contactor.validate()
        if self.product_contacts:
            for v1 in self.product_contacts:
                 if v1:
                    v1.validate()
        if self.real_name_credentials:
            for v1 in self.real_name_credentials:
                 if v1:
                    v1.validate()
        if self.real_name_evidence:
            self.real_name_evidence.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.contactor is not None:
            result['Contactor'] = self.contactor.to_map()

        if self.key is not None:
            result['Key'] = self.key

        result['ProductContacts'] = []
        if self.product_contacts is not None:
            for k1 in self.product_contacts:
                result['ProductContacts'].append(k1.to_map() if k1 else None)

        result['RealNameCredentials'] = []
        if self.real_name_credentials is not None:
            for k1 in self.real_name_credentials:
                result['RealNameCredentials'].append(k1.to_map() if k1 else None)

        if self.real_name_evidence is not None:
            result['RealNameEvidence'] = self.real_name_evidence.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Contactor') is not None:
            temp_model = main_models.RealNameContactDataContactor()
            self.contactor = temp_model.from_map(m.get('Contactor'))

        if m.get('Key') is not None:
            self.key = m.get('Key')

        self.product_contacts = []
        if m.get('ProductContacts') is not None:
            for k1 in m.get('ProductContacts'):
                temp_model = main_models.RealNameContactDataProductContacts()
                self.product_contacts.append(temp_model.from_map(k1))

        self.real_name_credentials = []
        if m.get('RealNameCredentials') is not None:
            for k1 in m.get('RealNameCredentials'):
                temp_model = main_models.RealNameContactDataRealNameCredentials()
                self.real_name_credentials.append(temp_model.from_map(k1))

        if m.get('RealNameEvidence') is not None:
            temp_model = main_models.RealNameContactDataRealNameEvidence()
            self.real_name_evidence = temp_model.from_map(m.get('RealNameEvidence'))

        return self

class RealNameContactDataRealNameEvidence(DaraModel):
    def __init__(
        self,
        results: List[main_models.RealNameContactDataRealNameEvidenceResults] = None,
        status: str = None,
    ):
        # The real-name verification results for each audit target, passed as a JSON array.
        # 
        # This parameter is required.
        self.results = results
        # The status of the entire set of real-name verification results, which uses the status values of Basic.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['Results'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.results = []
        if m.get('Results') is not None:
            for k1 in m.get('Results'):
                temp_model = main_models.RealNameContactDataRealNameEvidenceResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class RealNameContactDataRealNameEvidenceResults(DaraModel):
    def __init__(
        self,
        audit_interface: str = None,
        error_code: str = None,
        error_message: str = None,
        iana_id: int = None,
        registrant_id: str = None,
        registrar_audit_status: str = None,
        registry: str = None,
        result_id: str = None,
        rnvc: str = None,
        stage: str = None,
        status: str = None,
        vsp_contact_id: str = None,
    ):
        # The actual audit channel. Available successful results must include the channel.
        self.audit_interface = audit_interface
        # The failure category of the original audit result.
        self.error_code = error_code
        # The security failure description of the original audit result.
        self.error_message = error_message
        # The IANA ID of the registrar, keeping the actual value.
        self.iana_id = iana_id
        # The registry contact ID of the successful result.
        self.registrant_id = registrant_id
        # The initial audit status, which uses the Basic result.
        self.registrar_audit_status = registrar_audit_status
        # The registry to which the real-name verification result applies, such as cnnic and cnnic_intl.
        self.registry = registry
        # The identifier of the actual audit result. This parameter is optional if the result is not generated or is missing historically.
        self.result_id = result_id
        # The real-name verification code of the successful result.
        self.rnvc = rnvc
        # The actual audit stage of the audit target.
        self.stage = stage
        # The result status of the audit target, which uses the status values of Basic.
        # 
        # This parameter is required.
        self.status = status
        # The vendor contact ID of the successful result.
        self.vsp_contact_id = vsp_contact_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_interface is not None:
            result['AuditInterface'] = self.audit_interface

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.iana_id is not None:
            result['IanaId'] = self.iana_id

        if self.registrant_id is not None:
            result['RegistrantId'] = self.registrant_id

        if self.registrar_audit_status is not None:
            result['RegistrarAuditStatus'] = self.registrar_audit_status

        if self.registry is not None:
            result['Registry'] = self.registry

        if self.result_id is not None:
            result['ResultId'] = self.result_id

        if self.rnvc is not None:
            result['Rnvc'] = self.rnvc

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.status is not None:
            result['Status'] = self.status

        if self.vsp_contact_id is not None:
            result['VspContactId'] = self.vsp_contact_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditInterface') is not None:
            self.audit_interface = m.get('AuditInterface')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('IanaId') is not None:
            self.iana_id = m.get('IanaId')

        if m.get('RegistrantId') is not None:
            self.registrant_id = m.get('RegistrantId')

        if m.get('RegistrarAuditStatus') is not None:
            self.registrar_audit_status = m.get('RegistrarAuditStatus')

        if m.get('Registry') is not None:
            self.registry = m.get('Registry')

        if m.get('ResultId') is not None:
            self.result_id = m.get('ResultId')

        if m.get('Rnvc') is not None:
            self.rnvc = m.get('Rnvc')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VspContactId') is not None:
            self.vsp_contact_id = m.get('VspContactId')

        return self

class RealNameContactDataRealNameCredentials(DaraModel):
    def __init__(
        self,
        credentials_file_content: str = None,
        credentials_file_name: str = None,
        credentials_no: str = None,
        credentials_type: str = None,
        real_name_role: str = None,
    ):
        # The standard Base64 content of the original file bytes, encoded in a single line.
        # 
        # This parameter is required.
        self.credentials_file_content = credentials_file_content
        # The file name of the material, including the file name extension. This parameter is optional if the original material has no name.
        self.credentials_file_name = credentials_file_name
        # The certificate number. This parameter is optional for SQB and QT, but required for other types.
        self.credentials_no = credentials_no
        # The code of the original certificate type, validated against the types supported by the common module.
        # 
        # This parameter is required.
        self.credentials_type = credentials_type
        # The existing certificate purpose for the current material. For registration, you can pass SUBJECT, CONTACT, or SUPPLEMENT. This parameter is optional if missing.
        self.real_name_role = real_name_role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credentials_file_content is not None:
            result['CredentialsFileContent'] = self.credentials_file_content

        if self.credentials_file_name is not None:
            result['CredentialsFileName'] = self.credentials_file_name

        if self.credentials_no is not None:
            result['CredentialsNo'] = self.credentials_no

        if self.credentials_type is not None:
            result['CredentialsType'] = self.credentials_type

        if self.real_name_role is not None:
            result['RealNameRole'] = self.real_name_role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CredentialsFileContent') is not None:
            self.credentials_file_content = m.get('CredentialsFileContent')

        if m.get('CredentialsFileName') is not None:
            self.credentials_file_name = m.get('CredentialsFileName')

        if m.get('CredentialsNo') is not None:
            self.credentials_no = m.get('CredentialsNo')

        if m.get('CredentialsType') is not None:
            self.credentials_type = m.get('CredentialsType')

        if m.get('RealNameRole') is not None:
            self.real_name_role = m.get('RealNameRole')

        return self

class RealNameContactDataProductContacts(DaraModel):
    def __init__(
        self,
        extensions: Dict[str, Any] = None,
        product_id: str = None,
        suffix: str = None,
    ):
        # The extension fields for the suffix and applicable product, passed as a JSON object while retaining the value types and nested structure.
        self.extensions = extensions
        # The optional target product ID. An empty value indicates general information for the suffix, and a non-empty value indicates product-specific information.
        self.product_id = product_id
        # The full domain name suffix without a leading dot, such as com and com.cn.
        # 
        # This parameter is required.
        self.suffix = suffix

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extensions is not None:
            result['Extensions'] = self.extensions

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.suffix is not None:
            result['Suffix'] = self.suffix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Extensions') is not None:
            self.extensions = m.get('Extensions')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Suffix') is not None:
            self.suffix = m.get('Suffix')

        return self



class RealNameContactDataContactor(DaraModel):
    def __init__(
        self,
        address: str = None,
        city: str = None,
        company_pinyin: str = None,
        company_suoxie: str = None,
        company_type: str = None,
        country: str = None,
        email: str = None,
        fax_area: str = None,
        fax_ext: str = None,
        fax_number: str = None,
        fax_zone: str = None,
        first_name: str = None,
        last_name: str = None,
        leader: str = None,
        mobile: str = None,
        postal_code: str = None,
        province: str = None,
        purpose: str = None,
        registrant_organization: str = None,
        registrant_type: str = None,
        tel_area: str = None,
        tel_ext: str = None,
        tel_zone: str = None,
        telephone: str = None,
        url: str = None,
        zh_address: str = None,
        zh_city: str = None,
        zh_province: str = None,
        zh_registrant_name: str = None,
        zh_registrant_organization: str = None,
    ):
        # The address in English.
        self.address = address
        # The city in English.
        self.city = city
        # The pinyin of the registrant name.
        self.company_pinyin = company_pinyin
        # The abbreviation of the registrant name.
        self.company_suoxie = company_suoxie
        # The organization type.
        self.company_type = company_type
        # The country or region code.
        self.country = country
        # The email address of the new registrant.
        self.email = email
        # The international area code of the fax number.
        self.fax_area = fax_area
        # The fax extension number.
        self.fax_ext = fax_ext
        # The fax number.
        self.fax_number = fax_number
        # The regional area code of the fax number.
        self.fax_zone = fax_zone
        # The first name of the contact in English.
        self.first_name = first_name
        # The last name of the contact in English.
        self.last_name = last_name
        # The person in charge.
        self.leader = leader
        # The mobile phone number.
        self.mobile = mobile
        # The postal code.
        self.postal_code = postal_code
        # The province in English.
        self.province = province
        # The purpose of the domain name.
        self.purpose = purpose
        # The name of the registrant in English.
        self.registrant_organization = registrant_organization
        # The registrant type. Valid values: 1: Individual. 2: Enterprise.
        self.registrant_type = registrant_type
        # The international area code of the telephone number.
        self.tel_area = tel_area
        # The telephone extension number.
        self.tel_ext = tel_ext
        # The regional area code of the telephone number.
        self.tel_zone = tel_zone
        # The telephone number.
        self.telephone = telephone
        # The website address.
        self.url = url
        # The address in Chinese.
        self.zh_address = zh_address
        # The city in Chinese.
        self.zh_city = zh_city
        # The province in Chinese.
        self.zh_province = zh_province
        # The name of the contact in Chinese.
        self.zh_registrant_name = zh_registrant_name
        # The name of the registrant in Chinese.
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

        if self.company_pinyin is not None:
            result['CompanyPinyin'] = self.company_pinyin

        if self.company_suoxie is not None:
            result['CompanySuoxie'] = self.company_suoxie

        if self.company_type is not None:
            result['CompanyType'] = self.company_type

        if self.country is not None:
            result['Country'] = self.country

        if self.email is not None:
            result['Email'] = self.email

        if self.fax_area is not None:
            result['FaxArea'] = self.fax_area

        if self.fax_ext is not None:
            result['FaxExt'] = self.fax_ext

        if self.fax_number is not None:
            result['FaxNumber'] = self.fax_number

        if self.fax_zone is not None:
            result['FaxZone'] = self.fax_zone

        if self.first_name is not None:
            result['FirstName'] = self.first_name

        if self.last_name is not None:
            result['LastName'] = self.last_name

        if self.leader is not None:
            result['Leader'] = self.leader

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.postal_code is not None:
            result['PostalCode'] = self.postal_code

        if self.province is not None:
            result['Province'] = self.province

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.registrant_organization is not None:
            result['RegistrantOrganization'] = self.registrant_organization

        if self.registrant_type is not None:
            result['RegistrantType'] = self.registrant_type

        if self.tel_area is not None:
            result['TelArea'] = self.tel_area

        if self.tel_ext is not None:
            result['TelExt'] = self.tel_ext

        if self.tel_zone is not None:
            result['TelZone'] = self.tel_zone

        if self.telephone is not None:
            result['Telephone'] = self.telephone

        if self.url is not None:
            result['Url'] = self.url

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

        if m.get('CompanyPinyin') is not None:
            self.company_pinyin = m.get('CompanyPinyin')

        if m.get('CompanySuoxie') is not None:
            self.company_suoxie = m.get('CompanySuoxie')

        if m.get('CompanyType') is not None:
            self.company_type = m.get('CompanyType')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('FaxArea') is not None:
            self.fax_area = m.get('FaxArea')

        if m.get('FaxExt') is not None:
            self.fax_ext = m.get('FaxExt')

        if m.get('FaxNumber') is not None:
            self.fax_number = m.get('FaxNumber')

        if m.get('FaxZone') is not None:
            self.fax_zone = m.get('FaxZone')

        if m.get('FirstName') is not None:
            self.first_name = m.get('FirstName')

        if m.get('LastName') is not None:
            self.last_name = m.get('LastName')

        if m.get('Leader') is not None:
            self.leader = m.get('Leader')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('PostalCode') is not None:
            self.postal_code = m.get('PostalCode')

        if m.get('Province') is not None:
            self.province = m.get('Province')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('RegistrantOrganization') is not None:
            self.registrant_organization = m.get('RegistrantOrganization')

        if m.get('RegistrantType') is not None:
            self.registrant_type = m.get('RegistrantType')

        if m.get('TelArea') is not None:
            self.tel_area = m.get('TelArea')

        if m.get('TelExt') is not None:
            self.tel_ext = m.get('TelExt')

        if m.get('TelZone') is not None:
            self.tel_zone = m.get('TelZone')

        if m.get('Telephone') is not None:
            self.telephone = m.get('Telephone')

        if m.get('Url') is not None:
            self.url = m.get('Url')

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

