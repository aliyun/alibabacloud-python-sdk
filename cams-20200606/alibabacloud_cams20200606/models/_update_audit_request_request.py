# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cams20200606 import models as main_models
from darabonba.model import DaraModel

class UpdateAuditRequestRequest(DaraModel):
    def __init__(
        self,
        audit_record: main_models.UpdateAuditRequestRequestAuditRecord = None,
        audit_result: str = None,
        cust_space_id: str = None,
        owner_id: int = None,
        request_no: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The Viber audit items.
        # 
        # This parameter is required.
        self.audit_record = audit_record
        # The audit result.
        self.audit_result = audit_result
        # The space ID or instance ID of the ISV sub-customer. This is the channel ID. You can view it on the [Channel Management](https://chatapp.console.aliyun.com/ChannelsManagement) page.
        # 
        # This parameter is required.
        self.cust_space_id = cust_space_id
        self.owner_id = owner_id
        # The request number to update.
        # 
        # This parameter is required.
        self.request_no = request_no
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        if self.audit_record:
            self.audit_record.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_record is not None:
            result['AuditRecord'] = self.audit_record.to_map()

        if self.audit_result is not None:
            result['AuditResult'] = self.audit_result

        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.request_no is not None:
            result['RequestNo'] = self.request_no

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditRecord') is not None:
            temp_model = main_models.UpdateAuditRequestRequestAuditRecord()
            self.audit_record = temp_model.from_map(m.get('AuditRecord'))

        if m.get('AuditResult') is not None:
            self.audit_result = m.get('AuditResult')

        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RequestNo') is not None:
            self.request_no = m.get('RequestNo')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

class UpdateAuditRequestRequestAuditRecord(DaraModel):
    def __init__(
        self,
        age_limit: str = None,
        apply_reason: str = None,
        business_account_name: str = None,
        business_license_registration_number: str = None,
        company_address: List[main_models.UpdateAuditRequestRequestAuditRecordCompanyAddress] = None,
        company_english_name: str = None,
        company_legal_name: str = None,
        company_legal_person: str = None,
        company_profile: str = None,
        company_registered_country: str = None,
        company_tel: List[main_models.UpdateAuditRequestRequestAuditRecordCompanyTel] = None,
        complete_address_of_headquarters: str = None,
        contact_email: str = None,
        contact_mail: str = None,
        contact_name: str = None,
        contact_phone: str = None,
        contact_position: str = None,
        enable_auto_reply: str = None,
        industry_description: str = None,
        industry_involved: str = None,
        letter_guarantee: str = None,
        logo: List[str] = None,
        message_destination_country: List[str] = None,
        message_destination_international_country: List[str] = None,
        message_dialogue_introduction: str = None,
        message_enable_date: str = None,
        message_session_name: str = None,
        other_letter_guarantee: str = None,
        recovery_date: str = None,
        reply_content: str = None,
        suspension_date: str = None,
        web_address: str = None,
    ):
        # The age limit.
        self.age_limit = age_limit
        # The reason for the application.
        self.apply_reason = apply_reason
        # The business account name.
        self.business_account_name = business_account_name
        # The business license registration number.
        self.business_license_registration_number = business_license_registration_number
        # The company address.
        self.company_address = company_address
        # The English name of the company.
        self.company_english_name = company_english_name
        # The legal name of the company.
        self.company_legal_name = company_legal_name
        # The name of the legal representative of the company.
        self.company_legal_person = company_legal_person
        # The company profile.
        self.company_profile = company_profile
        # The country or region where the company is registered.
        self.company_registered_country = company_registered_country
        # The company telephone number.
        self.company_tel = company_tel
        # The complete address of the headquarters.
        self.complete_address_of_headquarters = complete_address_of_headquarters
        # The email address of the contact.
        self.contact_email = contact_email
        # The contact email address.
        self.contact_mail = contact_mail
        # The name of the contact.
        self.contact_name = contact_name
        # The phone number of the contact.
        self.contact_phone = contact_phone
        # The position of the contact.
        self.contact_position = contact_position
        # Specifies whether to enable auto-reply. This field is deprecated.
        self.enable_auto_reply = enable_auto_reply
        # The industry description.
        self.industry_description = industry_description
        # The industry to which the company belongs.
        self.industry_involved = industry_involved
        # The letter of guarantee (download URL).
        self.letter_guarantee = letter_guarantee
        # logo
        self.logo = logo
        # The local destination countries or regions.
        self.message_destination_country = message_destination_country
        # The international destination countries and regions.
        self.message_destination_international_country = message_destination_international_country
        # The introduction to the business message dialogue.
        self.message_dialogue_introduction = message_dialogue_introduction
        # The date on which business messaging is enabled (GMT time zone).
        self.message_enable_date = message_enable_date
        # The business message session name.
        self.message_session_name = message_session_name
        # The URL of the supplementary document.
        self.other_letter_guarantee = other_letter_guarantee
        # The recovery date, in YYYY-MM-DD format.
        self.recovery_date = recovery_date
        # The reply content. This field is deprecated.
        self.reply_content = reply_content
        # This field is deprecated.
        self.suspension_date = suspension_date
        # The company web address.
        self.web_address = web_address

    def validate(self):
        if self.company_address:
            for v1 in self.company_address:
                 if v1:
                    v1.validate()
        if self.company_tel:
            for v1 in self.company_tel:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.age_limit is not None:
            result['AgeLimit'] = self.age_limit

        if self.apply_reason is not None:
            result['ApplyReason'] = self.apply_reason

        if self.business_account_name is not None:
            result['BusinessAccountName'] = self.business_account_name

        if self.business_license_registration_number is not None:
            result['BusinessLicenseRegistrationNumber'] = self.business_license_registration_number

        result['CompanyAddress'] = []
        if self.company_address is not None:
            for k1 in self.company_address:
                result['CompanyAddress'].append(k1.to_map() if k1 else None)

        if self.company_english_name is not None:
            result['CompanyEnglishName'] = self.company_english_name

        if self.company_legal_name is not None:
            result['CompanyLegalName'] = self.company_legal_name

        if self.company_legal_person is not None:
            result['CompanyLegalPerson'] = self.company_legal_person

        if self.company_profile is not None:
            result['CompanyProfile'] = self.company_profile

        if self.company_registered_country is not None:
            result['CompanyRegisteredCountry'] = self.company_registered_country

        result['CompanyTel'] = []
        if self.company_tel is not None:
            for k1 in self.company_tel:
                result['CompanyTel'].append(k1.to_map() if k1 else None)

        if self.complete_address_of_headquarters is not None:
            result['CompleteAddressOfHeadquarters'] = self.complete_address_of_headquarters

        if self.contact_email is not None:
            result['ContactEmail'] = self.contact_email

        if self.contact_mail is not None:
            result['ContactMail'] = self.contact_mail

        if self.contact_name is not None:
            result['ContactName'] = self.contact_name

        if self.contact_phone is not None:
            result['ContactPhone'] = self.contact_phone

        if self.contact_position is not None:
            result['ContactPosition'] = self.contact_position

        if self.enable_auto_reply is not None:
            result['EnableAutoReply'] = self.enable_auto_reply

        if self.industry_description is not None:
            result['IndustryDescription'] = self.industry_description

        if self.industry_involved is not None:
            result['IndustryInvolved'] = self.industry_involved

        if self.letter_guarantee is not None:
            result['LetterGuarantee'] = self.letter_guarantee

        if self.logo is not None:
            result['Logo'] = self.logo

        if self.message_destination_country is not None:
            result['MessageDestinationCountry'] = self.message_destination_country

        if self.message_destination_international_country is not None:
            result['MessageDestinationInternationalCountry'] = self.message_destination_international_country

        if self.message_dialogue_introduction is not None:
            result['MessageDialogueIntroduction'] = self.message_dialogue_introduction

        if self.message_enable_date is not None:
            result['MessageEnableDate'] = self.message_enable_date

        if self.message_session_name is not None:
            result['MessageSessionName'] = self.message_session_name

        if self.other_letter_guarantee is not None:
            result['OtherLetterGuarantee'] = self.other_letter_guarantee

        if self.recovery_date is not None:
            result['RecoveryDate'] = self.recovery_date

        if self.reply_content is not None:
            result['ReplyContent'] = self.reply_content

        if self.suspension_date is not None:
            result['SuspensionDate'] = self.suspension_date

        if self.web_address is not None:
            result['WebAddress'] = self.web_address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgeLimit') is not None:
            self.age_limit = m.get('AgeLimit')

        if m.get('ApplyReason') is not None:
            self.apply_reason = m.get('ApplyReason')

        if m.get('BusinessAccountName') is not None:
            self.business_account_name = m.get('BusinessAccountName')

        if m.get('BusinessLicenseRegistrationNumber') is not None:
            self.business_license_registration_number = m.get('BusinessLicenseRegistrationNumber')

        self.company_address = []
        if m.get('CompanyAddress') is not None:
            for k1 in m.get('CompanyAddress'):
                temp_model = main_models.UpdateAuditRequestRequestAuditRecordCompanyAddress()
                self.company_address.append(temp_model.from_map(k1))

        if m.get('CompanyEnglishName') is not None:
            self.company_english_name = m.get('CompanyEnglishName')

        if m.get('CompanyLegalName') is not None:
            self.company_legal_name = m.get('CompanyLegalName')

        if m.get('CompanyLegalPerson') is not None:
            self.company_legal_person = m.get('CompanyLegalPerson')

        if m.get('CompanyProfile') is not None:
            self.company_profile = m.get('CompanyProfile')

        if m.get('CompanyRegisteredCountry') is not None:
            self.company_registered_country = m.get('CompanyRegisteredCountry')

        self.company_tel = []
        if m.get('CompanyTel') is not None:
            for k1 in m.get('CompanyTel'):
                temp_model = main_models.UpdateAuditRequestRequestAuditRecordCompanyTel()
                self.company_tel.append(temp_model.from_map(k1))

        if m.get('CompleteAddressOfHeadquarters') is not None:
            self.complete_address_of_headquarters = m.get('CompleteAddressOfHeadquarters')

        if m.get('ContactEmail') is not None:
            self.contact_email = m.get('ContactEmail')

        if m.get('ContactMail') is not None:
            self.contact_mail = m.get('ContactMail')

        if m.get('ContactName') is not None:
            self.contact_name = m.get('ContactName')

        if m.get('ContactPhone') is not None:
            self.contact_phone = m.get('ContactPhone')

        if m.get('ContactPosition') is not None:
            self.contact_position = m.get('ContactPosition')

        if m.get('EnableAutoReply') is not None:
            self.enable_auto_reply = m.get('EnableAutoReply')

        if m.get('IndustryDescription') is not None:
            self.industry_description = m.get('IndustryDescription')

        if m.get('IndustryInvolved') is not None:
            self.industry_involved = m.get('IndustryInvolved')

        if m.get('LetterGuarantee') is not None:
            self.letter_guarantee = m.get('LetterGuarantee')

        if m.get('Logo') is not None:
            self.logo = m.get('Logo')

        if m.get('MessageDestinationCountry') is not None:
            self.message_destination_country = m.get('MessageDestinationCountry')

        if m.get('MessageDestinationInternationalCountry') is not None:
            self.message_destination_international_country = m.get('MessageDestinationInternationalCountry')

        if m.get('MessageDialogueIntroduction') is not None:
            self.message_dialogue_introduction = m.get('MessageDialogueIntroduction')

        if m.get('MessageEnableDate') is not None:
            self.message_enable_date = m.get('MessageEnableDate')

        if m.get('MessageSessionName') is not None:
            self.message_session_name = m.get('MessageSessionName')

        if m.get('OtherLetterGuarantee') is not None:
            self.other_letter_guarantee = m.get('OtherLetterGuarantee')

        if m.get('RecoveryDate') is not None:
            self.recovery_date = m.get('RecoveryDate')

        if m.get('ReplyContent') is not None:
            self.reply_content = m.get('ReplyContent')

        if m.get('SuspensionDate') is not None:
            self.suspension_date = m.get('SuspensionDate')

        if m.get('WebAddress') is not None:
            self.web_address = m.get('WebAddress')

        return self

class UpdateAuditRequestRequestAuditRecordCompanyTel(DaraModel):
    def __init__(
        self,
        company_tel_number: str = None,
        company_tel_title: str = None,
    ):
        # The company telephone number.
        self.company_tel_number = company_tel_number
        # The telephone number title.
        self.company_tel_title = company_tel_title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.company_tel_number is not None:
            result['CompanyTelNumber'] = self.company_tel_number

        if self.company_tel_title is not None:
            result['CompanyTelTitle'] = self.company_tel_title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompanyTelNumber') is not None:
            self.company_tel_number = m.get('CompanyTelNumber')

        if m.get('CompanyTelTitle') is not None:
            self.company_tel_title = m.get('CompanyTelTitle')

        return self

class UpdateAuditRequestRequestAuditRecordCompanyAddress(DaraModel):
    def __init__(
        self,
        company_address: str = None,
        company_address_title: str = None,
    ):
        # The company address.
        self.company_address = company_address
        # The company address title.
        self.company_address_title = company_address_title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.company_address is not None:
            result['CompanyAddress'] = self.company_address

        if self.company_address_title is not None:
            result['CompanyAddressTitle'] = self.company_address_title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompanyAddress') is not None:
            self.company_address = m.get('CompanyAddress')

        if m.get('CompanyAddressTitle') is not None:
            self.company_address_title = m.get('CompanyAddressTitle')

        return self

