# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class UpdateSmsQualificationRequest(DaraModel):
    def __init__(
        self,
        admin_idcard_exp_date: str = None,
        admin_idcard_front_face: str = None,
        admin_idcard_no: str = None,
        admin_idcard_pic: str = None,
        admin_idcard_type: str = None,
        admin_name: str = None,
        admin_phone_no: str = None,
        business_license_pics: List[main_models.UpdateSmsQualificationRequestBusinessLicensePics] = None,
        bussiness_license_exp_date: str = None,
        certify_code: str = None,
        company_name: str = None,
        legal_person_idcard_no: str = None,
        legal_person_idcard_type: str = None,
        legal_person_id_card_back_side: str = None,
        legal_person_id_card_eff_time: str = None,
        legal_person_id_card_front_side: str = None,
        legal_person_name: str = None,
        order_id: int = None,
        other_files: List[main_models.UpdateSmsQualificationRequestOtherFiles] = None,
        owner_id: int = None,
        qualification_group_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The validity period of the administrator\"s ID card. Format: YYYY-MM-DD~YYYY-MM-DD.
        # > If the ID card has a long-term validity period, you can set the end date to 2099-12-31.
        self.admin_idcard_exp_date = admin_idcard_exp_date
        # The front photo of the administrator\"s ID card (the side with the national emblem). Only JPG, PNG, GIF, and JPEG formats are supported. The image size cannot exceed 5 MB. Specify the file path of the image uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        # 
        # >Notice: 
        # Color originals of the certificate do not require a seal. If you upload a photocopy or a black-and-white photo, you must affix the official red seal of the enterprise on the photocopy and upload a photo of it.
        self.admin_idcard_front_face = admin_idcard_front_face
        # The ID card number of the administrator.
        self.admin_idcard_no = admin_idcard_no
        # The back photo of the administrator\"s ID card (the side with the portrait). Only JPG, PNG, GIF, and JPEG formats are supported. The image size cannot exceed 5 MB. Specify the file path of the image uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        # 
        # >Notice: 
        # Color originals of the certificate do not require a seal. If you upload a photocopy or a black-and-white photo, you must affix the official red seal of the enterprise on the photocopy and upload a photo of it.
        self.admin_idcard_pic = admin_idcard_pic
        # The ID card type of the administrator. Valid values:
        # 
        # - identityCard: Resident identity card.
        # - passport: Passport.
        # - homeReturnPermit: Mainland Travel Permit for Hong Kong and Macao Residents.
        # - TaiwanCompatriotPermit: Mainland Travel Permit for Taiwan Residents.
        # - residencePermit: Residence Permit for Hong Kong, Macao, and Taiwan Residents.
        # - other: Other.
        self.admin_idcard_type = admin_idcard_type
        # The name of the administrator.
        # 
        # > The administrator (also known as the handler) refers to the person who logs on to the Alibaba Cloud account and manages the SMS business. This is typically the operations personnel who manages the qualifications, signatures, and templates under the Alibaba Cloud account, sends SMS messages, and can receive verification codes on their mobile phone. The administrator is not necessarily the account administrator of the Alibaba Cloud account, and the administrator can be the same person as the legal representative of the enterprise.
        self.admin_name = admin_name
        # The mobile phone number of the administrator. Format: a mobile phone number with the +, +86, 0086, or 86 prefix, or without any prefix, such as 1390000****.
        # 
        # This parameter is required.
        self.admin_phone_no = admin_phone_no
        # The enterprise business certificate information. This parameter is required when the purpose of the qualification to be modified is for third-party use.
        self.business_license_pics = business_license_pics
        # The validity period of the business certificate. Format: YYYY-MM-DD~YYYY-MM-DD.
        # > If the certificate has a long-term validity period, you can set the end date to 2099-12-31.
        self.bussiness_license_exp_date = bussiness_license_exp_date
        # The mobile phone verification code. Call the [RequiredPhoneCode](~~RequiredPhoneCode~~) operation and pass in the **administrator mobile phone number**, and then enter the received SMS verification code here.
        # 
        # > You can use [ValidPhoneCode](~~ValidPhoneCode~~) to verify whether the SMS verification code is correct before passing it in.
        # 
        # This parameter is required.
        self.certify_code = certify_code
        # The enterprise name. Supported symbols include the middle dot (·), Chinese brackets (【】 and （）), English parentheses (()), and spaces. The name cannot contain other symbols or consist only of digits. The maximum length is 150 characters.
        self.company_name = company_name
        # The ID card number of the legal representative.
        self.legal_person_idcard_no = legal_person_idcard_no
        # The ID card type of the legal representative. Valid values:
        # 
        # - identityCard: Resident identity card.
        # - passport: Passport.
        # - homeReturnPermit: Mainland Travel Permit for Hong Kong and Macao Residents.
        # - TaiwanCompatriotPermit: Mainland Travel Permit for Taiwan Residents.
        # - residencePermit: Residence Permit for Hong Kong, Macao, and Taiwan Residents.
        # - other: Other.
        self.legal_person_idcard_type = legal_person_idcard_type
        # The back photo of the legal representative\"s ID card (the side with the portrait). Only JPG, PNG, GIF, and JPEG formats are supported. The image size cannot exceed 5 MB. Specify the file path of the image uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        # > The system verifies the information based on the legal representative\"s name and ID card number that you provide. If the verification fails, you must upload the photo of the legal representative\"s ID card.
        self.legal_person_id_card_back_side = legal_person_id_card_back_side
        # The validity period of the legal representative\"s ID card. Format: YYYY-MM-DD~YYYY-MM-DD.
        # > If the ID card has a long-term validity period, you can set the end date to 2099-12-31.
        self.legal_person_id_card_eff_time = legal_person_id_card_eff_time
        # The front photo of the legal representative\"s ID card (the side with the national emblem). Only JPG, PNG, GIF, and JPEG formats are supported. The image size cannot exceed 5 MB. Specify the file path of the image uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        # > The system verifies the information based on the legal representative\"s name and ID card number that you provide. If the verification fails, you must upload the photo of the legal representative\"s ID card.
        self.legal_person_id_card_front_side = legal_person_id_card_front_side
        # The name of the legal representative.
        # 
        # > - If the organization certificate does not contain information about the legal representative but contains information about the person in charge or chief representative, prepare the ID card photo of the corresponding person in charge or chief representative on the certificate.
        # > - If the organization certificate does not contain information about the legal representative or any person in charge, prepare the name and ID card photo of the primary person in charge of the business.
        self.legal_person_name = legal_person_name
        # The review order ID. You can obtain the qualifications and their corresponding review order IDs under the current account by [querying the qualification list](~~QuerySmsQualificationRecord~~).
        # 
        # This parameter is required.
        self.order_id = order_id
        # The additional materials. If you have other supporting documents, remark materials, or photos, you can upload them here.
        self.other_files = other_files
        self.owner_id = owner_id
        # The qualification ID, which is the ID returned when you [apply for an SMS qualification](~~SubmitSmsQualification~~). You can obtain the qualification IDs under the current account by [querying the qualification list](~~QuerySmsQualificationRecord~~).
        # 
        # This parameter is required.
        self.qualification_group_id = qualification_group_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        if self.business_license_pics:
            for v1 in self.business_license_pics:
                 if v1:
                    v1.validate()
        if self.other_files:
            for v1 in self.other_files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.admin_idcard_exp_date is not None:
            result['AdminIDCardExpDate'] = self.admin_idcard_exp_date

        if self.admin_idcard_front_face is not None:
            result['AdminIDCardFrontFace'] = self.admin_idcard_front_face

        if self.admin_idcard_no is not None:
            result['AdminIDCardNo'] = self.admin_idcard_no

        if self.admin_idcard_pic is not None:
            result['AdminIDCardPic'] = self.admin_idcard_pic

        if self.admin_idcard_type is not None:
            result['AdminIDCardType'] = self.admin_idcard_type

        if self.admin_name is not None:
            result['AdminName'] = self.admin_name

        if self.admin_phone_no is not None:
            result['AdminPhoneNo'] = self.admin_phone_no

        result['BusinessLicensePics'] = []
        if self.business_license_pics is not None:
            for k1 in self.business_license_pics:
                result['BusinessLicensePics'].append(k1.to_map() if k1 else None)

        if self.bussiness_license_exp_date is not None:
            result['BussinessLicenseExpDate'] = self.bussiness_license_exp_date

        if self.certify_code is not None:
            result['CertifyCode'] = self.certify_code

        if self.company_name is not None:
            result['CompanyName'] = self.company_name

        if self.legal_person_idcard_no is not None:
            result['LegalPersonIDCardNo'] = self.legal_person_idcard_no

        if self.legal_person_idcard_type is not None:
            result['LegalPersonIDCardType'] = self.legal_person_idcard_type

        if self.legal_person_id_card_back_side is not None:
            result['LegalPersonIdCardBackSide'] = self.legal_person_id_card_back_side

        if self.legal_person_id_card_eff_time is not None:
            result['LegalPersonIdCardEffTime'] = self.legal_person_id_card_eff_time

        if self.legal_person_id_card_front_side is not None:
            result['LegalPersonIdCardFrontSide'] = self.legal_person_id_card_front_side

        if self.legal_person_name is not None:
            result['LegalPersonName'] = self.legal_person_name

        if self.order_id is not None:
            result['OrderId'] = self.order_id

        result['OtherFiles'] = []
        if self.other_files is not None:
            for k1 in self.other_files:
                result['OtherFiles'].append(k1.to_map() if k1 else None)

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.qualification_group_id is not None:
            result['QualificationGroupId'] = self.qualification_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdminIDCardExpDate') is not None:
            self.admin_idcard_exp_date = m.get('AdminIDCardExpDate')

        if m.get('AdminIDCardFrontFace') is not None:
            self.admin_idcard_front_face = m.get('AdminIDCardFrontFace')

        if m.get('AdminIDCardNo') is not None:
            self.admin_idcard_no = m.get('AdminIDCardNo')

        if m.get('AdminIDCardPic') is not None:
            self.admin_idcard_pic = m.get('AdminIDCardPic')

        if m.get('AdminIDCardType') is not None:
            self.admin_idcard_type = m.get('AdminIDCardType')

        if m.get('AdminName') is not None:
            self.admin_name = m.get('AdminName')

        if m.get('AdminPhoneNo') is not None:
            self.admin_phone_no = m.get('AdminPhoneNo')

        self.business_license_pics = []
        if m.get('BusinessLicensePics') is not None:
            for k1 in m.get('BusinessLicensePics'):
                temp_model = main_models.UpdateSmsQualificationRequestBusinessLicensePics()
                self.business_license_pics.append(temp_model.from_map(k1))

        if m.get('BussinessLicenseExpDate') is not None:
            self.bussiness_license_exp_date = m.get('BussinessLicenseExpDate')

        if m.get('CertifyCode') is not None:
            self.certify_code = m.get('CertifyCode')

        if m.get('CompanyName') is not None:
            self.company_name = m.get('CompanyName')

        if m.get('LegalPersonIDCardNo') is not None:
            self.legal_person_idcard_no = m.get('LegalPersonIDCardNo')

        if m.get('LegalPersonIDCardType') is not None:
            self.legal_person_idcard_type = m.get('LegalPersonIDCardType')

        if m.get('LegalPersonIdCardBackSide') is not None:
            self.legal_person_id_card_back_side = m.get('LegalPersonIdCardBackSide')

        if m.get('LegalPersonIdCardEffTime') is not None:
            self.legal_person_id_card_eff_time = m.get('LegalPersonIdCardEffTime')

        if m.get('LegalPersonIdCardFrontSide') is not None:
            self.legal_person_id_card_front_side = m.get('LegalPersonIdCardFrontSide')

        if m.get('LegalPersonName') is not None:
            self.legal_person_name = m.get('LegalPersonName')

        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        self.other_files = []
        if m.get('OtherFiles') is not None:
            for k1 in m.get('OtherFiles'):
                temp_model = main_models.UpdateSmsQualificationRequestOtherFiles()
                self.other_files.append(temp_model.from_map(k1))

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('QualificationGroupId') is not None:
            self.qualification_group_id = m.get('QualificationGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

class UpdateSmsQualificationRequestOtherFiles(DaraModel):
    def __init__(
        self,
        license_pic: str = None,
    ):
        # The additional material file. Only PNG, JPG, JPEG, DOC, DOCX, and PDF formats are supported. The file size cannot exceed 5 MB. Specify the file path of the file uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        self.license_pic = license_pic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.license_pic is not None:
            result['LicensePic'] = self.license_pic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LicensePic') is not None:
            self.license_pic = m.get('LicensePic')

        return self

class UpdateSmsQualificationRequestBusinessLicensePics(DaraModel):
    def __init__(
        self,
        license_pic: str = None,
        type: str = None,
    ):
        # The business certificate image. Only JPG, PNG, GIF, and JPEG formats are supported. The image size cannot exceed 5 MB. Specify the file path of the image uploaded to OSS. The file name cannot contain Chinese characters or special characters. For more information about the upload operation, see [Upload objects to OSS](https://help.aliyun.com/document_detail/2833114.html).
        # 
        # >Notice: 
        # Color originals of the certificate do not require a seal. If you upload a photocopy or a black-and-white photo, you must affix the official red seal of the enterprise on the photocopy and upload a photo of it.
        self.license_pic = license_pic
        # The business certificate type. Valid values:
        # 
        # - socialCreditLicense: Social credit code certificate.
        # - businessLicense: Enterprise business license.
        # - signLegalLicense: Legal person certificate of a public institution.
        # - otherLicense: Other.
        # 
        # Upload one of the preceding certificates. The certificate must contain the enterprise name, unified social credit code, and certificate validity period.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.license_pic is not None:
            result['LicensePic'] = self.license_pic

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LicensePic') is not None:
            self.license_pic = m.get('LicensePic')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

