# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class EkycMinVerifyAdvanceRequest(DaraModel):
    def __init__(
        self,
        authorization_time: str = None,
        authorize: str = None,
        doc_type: str = None,
        email: str = None,
        face_attribute_check: str = None,
        face_picture: str = None,
        face_picture_file_object: BinaryIO = None,
        face_picture_url: str = None,
        face_quality_check: str = None,
        id_ocr_picture: str = None,
        id_ocr_picture_file_object: BinaryIO = None,
        id_ocr_picture_url: str = None,
        id_spoof: str = None,
        id_threshold: str = None,
        merchant_user_id: str = None,
        mobile: str = None,
        ocr_value_standard: str = None,
    ):
        # The UNIX timestamp in seconds when the user agreed to share data with the official database. Ensure that a valid timestamp is provided. This parameter is required when Authorize is set to T and DocType is set to IDN01001.
        self.authorization_time = authorization_time
        # Specifies whether to enable verification against authoritative data sources. Valid values:
        # - T: Enable.
        # - F: Disable. This is the default value.
        # Description:
        # - Applicable ID document types: Chinese resident identity card (CHN01001) and Indonesian ID card (IDN01001). Verification against the Indonesian data source takes effect only when the call node is in the Indonesia region.
        # - Data transmission declaration: Enabling this parameter indicates that you agree to transmit the user\"s name and ID document number to the authoritative data source in the Chinese mainland or Indonesia for consistency verification.
        # - Additional fees: Calls to authoritative data sources incur additional fees. For more information, see Billing overview.
        # - Performance impact: After this parameter is enabled, the response time for Chinese mainland ID cards increases by about 1 to 2 seconds, and the response time for Indonesian ID cards increases by about 10 to 30 seconds. Adjust the timeout settings accordingly.
        # - Verification result: If the verification fails, SubCode returns 202, 207, 214, 215, 216, 217, or other values. For more information, see the description of Result.SubCode authentication result subcodes.
        self.authorize = authorize
        # [OCR configuration] The type of the ID document. Three input methods are supported:
        # 1. Specify a country or region: Pass a three-letter country encoding. The system automatically categorizes and recognizes the supported ID document types within this scope. Upon successful recognition, the specific ID document encoding (such as CHN, HKG, or GLB) is returned. For country encodings, see Country code abbreviations.
        # 2. Specify a country or region and an ID document category: Pass a three-letter country encoding followed by a two-digit ID document category number (such as MYS01) for automatic categorization and recognition. For ID document category encodings, see ID document type codes.
        # 3. Specify an exact ID document: Pass an 8-digit exact ID document encoding (a three-letter country encoding followed by a five-digit ID document number, such as CHN01001 for a Chinese mainland ID card or IDN01001 for an Indonesian ID card) to accurately recognize whether the ID document meets expectations. For ID document encodings, see the ID document encoding lookup table.
        # Important: Due to regional model limitations, the ID document types supported for recognition vary by region:
        # - Singapore and Hong Kong (China) regions: Support the recognition of ID documents listed in the ID document encoding lookup table.
        # - Indonesia region: Supports only Indonesian ID cards and global passports (IDN01001 and GLB03002).
        # - Malaysia region: Supports only Malaysian ID documents and global passports (MYS01001 to MYS01005, and GLB03002).
        # - The Indonesia and Malaysia regions do not support the automatic categorization patterns (Methods 1 and 2).
        self.doc_type = doc_type
        # The email address of the user. This parameter is required when Authorize is set to T and DocType is set to IDN01001. The value must be a valid email address.
        self.email = email
        # [Face verification configuration] Specifies whether to return additional face attributes. Valid values:
        # - Y: Return.
        # - N: Do not return. This is the default value.
        # For the output result, see Result.ExtFaceInfo.faceAttributeInfo.
        self.face_attribute_check = face_attribute_check
        # The Base64-encoded face photo. Specify only one of FacePicture, FacePictureUrl, and FacePictureFile.
        self.face_picture = face_picture
        # The file path of the face photo. You can obtain the file path by using the OpenAPI file upload feature. Specify only one of FacePicture, FacePictureUrl, and FacePictureFile.
        self.face_picture_file_object = face_picture_file_object
        # The URL of the face photo. The URL must be an image address that allows public network access. Specify only one of FacePicture, FacePictureUrl, and FacePictureFile.
        self.face_picture_url = face_picture_url
        # [Face verification configuration] Specifies whether to enable face quality check for the uploaded photo. Valid values:
        # - Y: Enable.
        # - N: Disable. This is the default value.
        # If enabled, unqualified face photos are directly blocked, and an UnqualifiedPhoto error is returned without billing. This parameter checks only the face photo. The ID document quality is determined during the ID document check phase.
        self.face_quality_check = face_quality_check
        # The Base64-encoded image of the portrait side of the ID document. Specify only one of IdOcrPicture, IdOcrPictureUrl, and IdOcrPictureFile.
        self.id_ocr_picture = id_ocr_picture
        # The file path of the image for the portrait side of the ID document. You can obtain the file path by using the OpenAPI file upload feature. Specify only one of IdOcrPicture, IdOcrPictureUrl, and IdOcrPictureFile.
        self.id_ocr_picture_file_object = id_ocr_picture_file_object
        # The URL of the image for the portrait side of the ID document. The URL must be an image address that allows public network access. Specify only one of IdOcrPicture, IdOcrPictureUrl, and IdOcrPictureFile.
        self.id_ocr_picture_url = id_ocr_picture_url
        # [OCR configuration] Specifies whether to enable ID document anti-spoofing check. Valid values:
        # - Y: Enable. This is the default value.
        # - N: Disable.
        # For the output result, see Result.ExtIdInfo.ocrIdInfoData.01.spoofInfo. If this parameter is set to N, spoofResult returns N and spoofType is empty.
        self.id_spoof = id_spoof
        # [OCR configuration] Specifies whether to enable ID document quality check. Valid values:
        # - 1: Enable strict mode.
        # - 2: Enable loose mode. This is the default value.
        # - 3: Disable.
        self.id_threshold = id_threshold
        # The user identifier on the merchant side. The value can be up to 32 characters in length and can contain only letters, digits, underscores (_), and hyphens (-). Desensitize or hash this field in advance.
        self.merchant_user_id = merchant_user_id
        # The Indonesian mobile phone number. The format is +62 followed by 9 to 11 digits. This parameter is required when Authorize is set to T and DocType is set to IDN01001.
        self.mobile = mobile
        # [OCR configuration] Specifies whether to return OCR standardized fields. Valid values:
        # - 0: No. This is the default value.
        # - 1: Yes.
        # For the output result, see Result.ExtIdInfo.ocrStandardData. These fields are returned only when the ID document type supports them.
        self.ocr_value_standard = ocr_value_standard

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_time is not None:
            result['AuthorizationTime'] = self.authorization_time

        if self.authorize is not None:
            result['Authorize'] = self.authorize

        if self.doc_type is not None:
            result['DocType'] = self.doc_type

        if self.email is not None:
            result['Email'] = self.email

        if self.face_attribute_check is not None:
            result['FaceAttributeCheck'] = self.face_attribute_check

        if self.face_picture is not None:
            result['FacePicture'] = self.face_picture

        if self.face_picture_file_object is not None:
            result['FacePictureFile'] = self.face_picture_file_object

        if self.face_picture_url is not None:
            result['FacePictureUrl'] = self.face_picture_url

        if self.face_quality_check is not None:
            result['FaceQualityCheck'] = self.face_quality_check

        if self.id_ocr_picture is not None:
            result['IdOcrPicture'] = self.id_ocr_picture

        if self.id_ocr_picture_file_object is not None:
            result['IdOcrPictureFile'] = self.id_ocr_picture_file_object

        if self.id_ocr_picture_url is not None:
            result['IdOcrPictureUrl'] = self.id_ocr_picture_url

        if self.id_spoof is not None:
            result['IdSpoof'] = self.id_spoof

        if self.id_threshold is not None:
            result['IdThreshold'] = self.id_threshold

        if self.merchant_user_id is not None:
            result['MerchantUserId'] = self.merchant_user_id

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.ocr_value_standard is not None:
            result['OcrValueStandard'] = self.ocr_value_standard

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationTime') is not None:
            self.authorization_time = m.get('AuthorizationTime')

        if m.get('Authorize') is not None:
            self.authorize = m.get('Authorize')

        if m.get('DocType') is not None:
            self.doc_type = m.get('DocType')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('FaceAttributeCheck') is not None:
            self.face_attribute_check = m.get('FaceAttributeCheck')

        if m.get('FacePicture') is not None:
            self.face_picture = m.get('FacePicture')

        if m.get('FacePictureFile') is not None:
            self.face_picture_file_object = m.get('FacePictureFile')

        if m.get('FacePictureUrl') is not None:
            self.face_picture_url = m.get('FacePictureUrl')

        if m.get('FaceQualityCheck') is not None:
            self.face_quality_check = m.get('FaceQualityCheck')

        if m.get('IdOcrPicture') is not None:
            self.id_ocr_picture = m.get('IdOcrPicture')

        if m.get('IdOcrPictureFile') is not None:
            self.id_ocr_picture_file_object = m.get('IdOcrPictureFile')

        if m.get('IdOcrPictureUrl') is not None:
            self.id_ocr_picture_url = m.get('IdOcrPictureUrl')

        if m.get('IdSpoof') is not None:
            self.id_spoof = m.get('IdSpoof')

        if m.get('IdThreshold') is not None:
            self.id_threshold = m.get('IdThreshold')

        if m.get('MerchantUserId') is not None:
            self.merchant_user_id = m.get('MerchantUserId')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('OcrValueStandard') is not None:
            self.ocr_value_standard = m.get('OcrValueStandard')

        return self

