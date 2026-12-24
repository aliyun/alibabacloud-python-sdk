# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class FaceVerifyIntlAdvanceRequest(DaraModel):
    def __init__(
        self,
        auto_registration: str = None,
        face_attribute_check: str = None,
        face_group_codes: str = None,
        face_quality_check: str = None,
        face_register_group_code: str = None,
        merchant_biz_id: str = None,
        merchant_user_id: str = None,
        product_code: str = None,
        return_faces: str = None,
        scene_id: str = None,
        source_face_picture: str = None,
        source_face_picture_file_object: BinaryIO = None,
        source_face_picture_url: str = None,
        target_face_picture: str = None,
        target_face_picture_file_object: BinaryIO = None,
        target_face_picture_url: str = None,
        update_face_if_user_exists: str = None,
        verify_model: str = None,
    ):
        # Required when ProductCode is set to FACE_IDU_MIN.
        # 
        # Specifies whether to automatically register the face to the specified face library when no duplicate face is retrieved. Valid values:
        # - 0: automatically register.
        # - 1: do not register. This is the default value.
        self.auto_registration = auto_registration
        # Specifies whether to return additional face attribute information. Valid values:
        # - N: do not return. This is the default value.
        # - Y: return. The result is included in Result.ExtFaceInfo.FaceAttributeInfo.
        self.face_attribute_check = face_attribute_check
        # Required when ProductCode is set to FACE_IDU_MIN.
        # 
        # The codes of the face libraries created by the customer in the console. You can query up to 10 face libraries at the same time. Separate multiple face library codes with commas.
        self.face_group_codes = face_group_codes
        # Specifies whether to check the quality of the face image. Valid values:
        # - Y: enabled.
        # - N: disabled. This is the default value.
        self.face_quality_check = face_quality_check
        # Required when ProductCode is set to FACE_IDU_MIN.
        # 
        # The code of the face library for face registration.
        self.face_register_group_code = face_register_group_code
        # The custom unique business identifier used for subsequent troubleshooting. The value must be a unique combination of up to 32 letters and digits.
        self.merchant_biz_id = merchant_biz_id
        # The custom user ID or another identifier that can identify a specific user, such as a mobile phone number or email address. Desensitize the value of this field in advance, such as by hashing the value.
        self.merchant_user_id = merchant_user_id
        # The product code. Valid values: FACE_VERIFY_MIN and FACE_IDU_MIN.
        # 
        # This parameter is required.
        self.product_code = product_code
        # Required when ProductCode is set to FACE_IDU_MIN.
        # 
        # The custom number of faces to return when multiple faces exceed the matching threshold. Default value: 1. Maximum value: 5.
        self.return_faces = return_faces
        self.scene_id = scene_id
        # The Base64-encoded portrait photo.
        # 
        # Note
        # 
        # - If you use this method to pass the portrait photo, check the photo size and do not pass oversized photos.
        # - Specify only one of the following parameters: SourceFacePicture, SourceFacePictureUrl, and SourceFacePictureFile.
        self.source_face_picture = source_face_picture
        # The file stream of the face image.
        self.source_face_picture_file_object = source_face_picture_file_object
        # The URL of the portrait image. The URL must be a publicly accessible HTTPS link.
        self.source_face_picture_url = source_face_picture_url
        # The Base64-encoded reference photo.
        # 
        # Note
        # 
        # - If you use this method to pass the reference photo, check the photo size and do not pass oversized photos.
        # - Specify only one of the following parameters: TargetFacePicture, TargetFacePictureUrl, and TargetFacePictureFile.
        self.target_face_picture = target_face_picture
        # The file stream of the reference face image.
        self.target_face_picture_file_object = target_face_picture_file_object
        # The HTTPS URL of the reference face image.
        self.target_face_picture_url = target_face_picture_url
        # Specifies whether to overwrite the existing face with the current face when the MerchantUserId already exists during automatic registration. Valid values:
        # - Y: overwrite.
        # - N: do not overwrite and return that the UserId already exists.
        self.update_face_if_user_exists = update_face_if_user_exists
        # Required when ProductCode is set to FACE_IDU_MIN.
        # 
        # The verification type. Valid values:
        # - 0: retrieval mode.
        # > - Feature: Passes the face library and the user face image (SourceFacePicture). The system automatically retrieves whether the specified face image (SourceFacePicture) already exists in the face library. Passive liveness detection can be enabled for the face image (SourceFacePicture).
        # > - Recommended scenario: Scenarios where real persons create an account and duplicate registrations are not allowed.
        # 
        # - 1: verification mode. This is the default value.
        # > - Feature: Passes the specified face image (SourceFacePicture) and the reference face image (TargetFacePicture). The system automatically verifies whether the faces match. Passive liveness detection can be enabled for the specified face image (SourceFacePicture).
        # > - Recommended scenario: Scenarios where you need to verify whether the operation is performed by the user in person when modifying logon or account information.
        # 
        # - 2: comprehensive mode.
        # > - Feature: Passes the face library, the specified face image (SourceFacePicture), and the reference face image (TargetFacePicture) at the same time. The system automatically retrieves whether the specified face image (SourceFacePicture) exists in the face library and whether it matches the reference face. Passive liveness detection can be enabled for the specified face image (SourceFacePicture).
        # > - Recommended scenario: Scenarios where you need to verify that the user is a new user and the operation is performed in person.
        self.verify_model = verify_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_registration is not None:
            result['AutoRegistration'] = self.auto_registration

        if self.face_attribute_check is not None:
            result['FaceAttributeCheck'] = self.face_attribute_check

        if self.face_group_codes is not None:
            result['FaceGroupCodes'] = self.face_group_codes

        if self.face_quality_check is not None:
            result['FaceQualityCheck'] = self.face_quality_check

        if self.face_register_group_code is not None:
            result['FaceRegisterGroupCode'] = self.face_register_group_code

        if self.merchant_biz_id is not None:
            result['MerchantBizId'] = self.merchant_biz_id

        if self.merchant_user_id is not None:
            result['MerchantUserId'] = self.merchant_user_id

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.return_faces is not None:
            result['ReturnFaces'] = self.return_faces

        if self.scene_id is not None:
            result['SceneId'] = self.scene_id

        if self.source_face_picture is not None:
            result['SourceFacePicture'] = self.source_face_picture

        if self.source_face_picture_file_object is not None:
            result['SourceFacePictureFile'] = self.source_face_picture_file_object

        if self.source_face_picture_url is not None:
            result['SourceFacePictureUrl'] = self.source_face_picture_url

        if self.target_face_picture is not None:
            result['TargetFacePicture'] = self.target_face_picture

        if self.target_face_picture_file_object is not None:
            result['TargetFacePictureFile'] = self.target_face_picture_file_object

        if self.target_face_picture_url is not None:
            result['TargetFacePictureUrl'] = self.target_face_picture_url

        if self.update_face_if_user_exists is not None:
            result['UpdateFaceIfUserExists'] = self.update_face_if_user_exists

        if self.verify_model is not None:
            result['VerifyModel'] = self.verify_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRegistration') is not None:
            self.auto_registration = m.get('AutoRegistration')

        if m.get('FaceAttributeCheck') is not None:
            self.face_attribute_check = m.get('FaceAttributeCheck')

        if m.get('FaceGroupCodes') is not None:
            self.face_group_codes = m.get('FaceGroupCodes')

        if m.get('FaceQualityCheck') is not None:
            self.face_quality_check = m.get('FaceQualityCheck')

        if m.get('FaceRegisterGroupCode') is not None:
            self.face_register_group_code = m.get('FaceRegisterGroupCode')

        if m.get('MerchantBizId') is not None:
            self.merchant_biz_id = m.get('MerchantBizId')

        if m.get('MerchantUserId') is not None:
            self.merchant_user_id = m.get('MerchantUserId')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ReturnFaces') is not None:
            self.return_faces = m.get('ReturnFaces')

        if m.get('SceneId') is not None:
            self.scene_id = m.get('SceneId')

        if m.get('SourceFacePicture') is not None:
            self.source_face_picture = m.get('SourceFacePicture')

        if m.get('SourceFacePictureFile') is not None:
            self.source_face_picture_file_object = m.get('SourceFacePictureFile')

        if m.get('SourceFacePictureUrl') is not None:
            self.source_face_picture_url = m.get('SourceFacePictureUrl')

        if m.get('TargetFacePicture') is not None:
            self.target_face_picture = m.get('TargetFacePicture')

        if m.get('TargetFacePictureFile') is not None:
            self.target_face_picture_file_object = m.get('TargetFacePictureFile')

        if m.get('TargetFacePictureUrl') is not None:
            self.target_face_picture_url = m.get('TargetFacePictureUrl')

        if m.get('UpdateFaceIfUserExists') is not None:
            self.update_face_if_user_exists = m.get('UpdateFaceIfUserExists')

        if m.get('VerifyModel') is not None:
            self.verify_model = m.get('VerifyModel')

        return self

