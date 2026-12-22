# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAtiRegistrantRequest(DaraModel):
    def __init__(
        self,
        cc: str = None,
        city: str = None,
        client_token: str = None,
        document_code: str = None,
        document_image: str = None,
        document_type: str = None,
        email: str = None,
        name: str = None,
        phone: str = None,
        state: str = None,
        street: str = None,
    ):
        # The country or region to which the registrant belongs. Specify a two-letter country or region code based on GB/T 2659.1-2022.
        # 
        # This parameter is required.
        self.cc = cc
        # The city where the registrant is located. The city name can be up to 255 characters in length. If the country is China, the city name must comply with GB/T 2260-2007.
        # 
        # This parameter is required.
        self.city = city
        # Ensures the idempotence of the request. Generate a unique value from your client to ensure that the value is unique across different requests. ClientToken supports only ASCII characters and can be up to 64 characters in length.
        # 
        # > If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request may vary.
        self.client_token = client_token
        # The identity document number of the registrant. The number can be up to 50 characters in length.
        # 
        # This parameter is required.
        self.document_code = document_code
        # The Base64-encoded image of the identity document of the registrant. The original file size must be 50 KB to 3 MB.
        # 
        # This parameter is required.
        self.document_image = document_image
        # The type of the identity document of the registrant.
        # | Field | Description |
        # | --- | --- |
        # | SFZ | Resident Identity Card |
        # | HZ | Passport |
        # | ORG | Organization Code Certificate |
        # | YYZZ | Business License |
        # | BDDM | Military Unit Code |
        # | CHNSHXYD | Unified Social Credit Code Certificate of the People\"s Republic of China |
        # | GAJMTX | Mainland Travel Permit for Hong Kong and Macao Residents |
        # | GAJZZ | Residence Permit for Hong Kong and Macao Residents |
        # | GATLYCZD | Approval and Registration Certificate for Resident Representative Offices of Tourism Departments in Hong Kong, Macao, and Taiwan Regions |
        # | GAXWZNDJ | Registration Certificate for Resident Journalist Offices of Hong Kong and Macao News Agencies in the Mainland |
        # | GZJGZY | Notary Public Practice Certificate |
        # | JDDWFW | License for Paid External Services of Military Units |
        # | JGZ | Military Officer Certificate |
        # | JJHFR | Registration Certificate for Foundation Legal Persons |
        # | LSZY | Law Firm Practice License |
        # | MBFQY | Registration Certificate for Private Non-Enterprise Units |
        # | MBXXBX | School Running License for Private Schools |
        # | NCJTJJZZ | Registration Certificate for Rural Collective Economic Organizations |
        # | QTTYDM | Other - Unified Social Credit Code |
        # | SFJD | Judicial Appraisal License |
        # | SHTTFR | Registration Certificate for Social Group Legal Persons |
        # | SHFWJG | Registration Certificate for Social Service Agencies |
        # | SYDWFR | Legal Person Certificate for Public Institutions |
        # | TYDM | Unified Social Credit Code Certificate |
        # | YLJGZY | Medical Institution Practice License |
        # | ZCWYHDJZ | Registration Certificate for Arbitration Commissions |
        # | ZJCS | Registration Certificate for Religious Activity Venues |
        # | BJWSXX | School Running License for Children\"s Schools of Foreign Diplomatic Missions in Beijing |
        # | JWJG | Certificate of Overseas Institution |
        # | JWFZFDBJ | Registration Certificate for Representative Offices of Overseas Non-Governmental Organizations |
        # | WGCZJG | Registration Certificate for Resident Representative Offices of Foreign Enterprises |
        # | WGZHWH | Registration Certificate for Foreign Cultural Centers in China |
        # | WGZHXWJG | Certificate for Foreign News Agencies in China |
        # | WJLSFZ | Foreign Permanent Resident ID Card |
        # | WLCZJG | Approval and Registration Certificate for Resident Representative Offices of Foreign Government Tourism Departments |
        # | QT | Other |
        # 
        # This parameter is required.
        self.document_type = document_type
        # The email address. The email address can be up to 300 characters in length.
        # 
        # This parameter is required.
        self.email = email
        # The name of the registrant. The name can be up to 255 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The contact phone number of the registrant. The phone number can be up to 128 characters in length. If the country is China, the area code for non-mobile phone numbers must match the city.
        # 
        # This parameter is required.
        self.phone = phone
        # The province where the registrant is located. The province name can be up to 255 characters in length. If the country is China, the province name must comply with GB/T 2260-2007.
        # 
        # This parameter is required.
        self.state = state
        # The street address of the registrant. The address can be up to 255 characters in length.
        self.street = street

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cc is not None:
            result['Cc'] = self.cc

        if self.city is not None:
            result['City'] = self.city

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.document_code is not None:
            result['DocumentCode'] = self.document_code

        if self.document_image is not None:
            result['DocumentImage'] = self.document_image

        if self.document_type is not None:
            result['DocumentType'] = self.document_type

        if self.email is not None:
            result['Email'] = self.email

        if self.name is not None:
            result['Name'] = self.name

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.state is not None:
            result['State'] = self.state

        if self.street is not None:
            result['Street'] = self.street

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cc') is not None:
            self.cc = m.get('Cc')

        if m.get('City') is not None:
            self.city = m.get('City')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DocumentCode') is not None:
            self.document_code = m.get('DocumentCode')

        if m.get('DocumentImage') is not None:
            self.document_image = m.get('DocumentImage')

        if m.get('DocumentType') is not None:
            self.document_type = m.get('DocumentType')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Street') is not None:
            self.street = m.get('Street')

        return self

