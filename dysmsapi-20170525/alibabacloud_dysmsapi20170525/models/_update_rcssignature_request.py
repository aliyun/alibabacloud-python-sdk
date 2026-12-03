# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateRCSSignatureRequest(DaraModel):
    def __init__(
        self,
        category: int = None,
        description: str = None,
        latitude: str = None,
        logo: str = None,
        longitude: str = None,
        office_address: str = None,
        service_email: str = None,
        service_phone: str = None,
        service_terms: str = None,
        service_website: str = None,
        sign_name: str = None,
    ):
        # The industry type code. Valid values:
        # 
        # - 01: Agriculture, forestry, animal husbandry, and fishery.
        # - 02: Mining.
        # - 03: Manufacturing.
        # - 04: Production and supply of electricity, gas, and water.
        # - 05: Construction.
        # - 06: Transportation, storage, and postal services.
        # - 07: Information transmission, software, and information technology services.
        # - 08: Wholesale and retail.
        # - 09: Accommodation and catering.
        # - 10: Finance.
        # - 11: Real estate.
        # - 12: Leasing and business services.
        # - 13: Scientific research and technology services.
        # - 14: Water conservancy, environment, and public facilities management.
        # - 15: Residential services, repairs, and other services.
        # - 16: Education.
        # - 17: Health, social security, and social welfare.
        # - 18: Culture, sports, and entertainment.
        # - 19: Public administration and social organizations.
        # - 20: International organizations.
        # - 21: National defense.
        # 
        # This parameter is required.
        self.category = category
        # The description. English double quotation marks, backslashes, and emoji characters are not allowed.
        # 
        # This parameter is required.
        self.description = description
        # The latitude of the address location. The value must be in numeric format with up to three decimal places.
        self.latitude = latitude
        # The fileKey of the logo image.
        # 
        # - Call the [GetOSSInfoForUploadFile](~~GetOSSInfoForUploadFile~~) operation to retrieve OSS configuration information. Set the BusinessType parameter to fcMediasms, upload the image to OSS, and then obtain the fileKey. For more information, see [Upload files through OSS](https://www.alibabacloud.com/help/en/sms/upload-files-through-oss).
        # 
        # - The logo image must not exceed 50 KB in size and must be 400 × 400 pixels.
        # 
        # This parameter is required.
        self.logo = logo
        # The longitude of the address location. The value must be in numeric format with up to three decimal places.
        self.longitude = longitude
        # The office address. Chinese or English square brackets are not allowed.
        self.office_address = office_address
        # The service email address. Chinese characters are not allowed.
        self.service_email = service_email
        # The service phone number. Chinese characters are not allowed.
        self.service_phone = service_phone
        # The URL of the terms of service. The value must start with http:// or https://.
        self.service_terms = service_terms
        # The URL of the service website. The value must start with http:// or https://.
        self.service_website = service_website
        # The signature name. The signature name cannot be modified. It is used only to locate the 5G signature to edit. The value must be an existing, active text SMS signature.
        # 
        # This parameter is required.
        self.sign_name = sign_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.description is not None:
            result['Description'] = self.description

        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.logo is not None:
            result['Logo'] = self.logo

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        if self.office_address is not None:
            result['OfficeAddress'] = self.office_address

        if self.service_email is not None:
            result['ServiceEmail'] = self.service_email

        if self.service_phone is not None:
            result['ServicePhone'] = self.service_phone

        if self.service_terms is not None:
            result['ServiceTerms'] = self.service_terms

        if self.service_website is not None:
            result['ServiceWebsite'] = self.service_website

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('Logo') is not None:
            self.logo = m.get('Logo')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        if m.get('OfficeAddress') is not None:
            self.office_address = m.get('OfficeAddress')

        if m.get('ServiceEmail') is not None:
            self.service_email = m.get('ServiceEmail')

        if m.get('ServicePhone') is not None:
            self.service_phone = m.get('ServicePhone')

        if m.get('ServiceTerms') is not None:
            self.service_terms = m.get('ServiceTerms')

        if m.get('ServiceWebsite') is not None:
            self.service_website = m.get('ServiceWebsite')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        return self

