# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class FaceSearchAdvanceRequest(DaraModel):
    def __init__(
        self,
        face_group_codes: str = None,
        face_quality_check: str = None,
        merchant_user_id: str = None,
        return_faces: str = None,
        source_face_picture: str = None,
        source_face_picture_file_object: BinaryIO = None,
        source_face_picture_url: str = None,
    ):
        # The codes of the face databases created in the console. You can query up to 10 face databases at a time. Separate multiple face database codes with commas.
        # 
        # This parameter is required.
        self.face_group_codes = face_group_codes
        # Specifies whether to enable the face quality check feature. By default, this feature is disabled. Valid values:
        # 
        # - N: disabled
        # - Y: enabled
        self.face_quality_check = face_quality_check
        # The custom user identifier defined by the merchant, or other identifiers that can identify the user, such as a phone number or email address. Desensitize or hash this field in advance.
        self.merchant_user_id = merchant_user_id
        # The number of faces to return when multiple faces exceed the matching threshold.
        # - Default value: 1.
        # - Maximum value: 5.
        self.return_faces = return_faces
        # The Base64-encoded string of the image. If you pass the face image as a Base64-encoded string, check the image size and do not upload oversized images.
        self.source_face_picture = source_face_picture
        # The file stream of the face image.
        self.source_face_picture_file_object = source_face_picture_file_object
        # The URL of the face image. The URL must be a publicly accessible HTTPS link.
        self.source_face_picture_url = source_face_picture_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.face_group_codes is not None:
            result['FaceGroupCodes'] = self.face_group_codes

        if self.face_quality_check is not None:
            result['FaceQualityCheck'] = self.face_quality_check

        if self.merchant_user_id is not None:
            result['MerchantUserId'] = self.merchant_user_id

        if self.return_faces is not None:
            result['ReturnFaces'] = self.return_faces

        if self.source_face_picture is not None:
            result['SourceFacePicture'] = self.source_face_picture

        if self.source_face_picture_file_object is not None:
            result['SourceFacePictureFile'] = self.source_face_picture_file_object

        if self.source_face_picture_url is not None:
            result['SourceFacePictureUrl'] = self.source_face_picture_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FaceGroupCodes') is not None:
            self.face_group_codes = m.get('FaceGroupCodes')

        if m.get('FaceQualityCheck') is not None:
            self.face_quality_check = m.get('FaceQualityCheck')

        if m.get('MerchantUserId') is not None:
            self.merchant_user_id = m.get('MerchantUserId')

        if m.get('ReturnFaces') is not None:
            self.return_faces = m.get('ReturnFaces')

        if m.get('SourceFacePicture') is not None:
            self.source_face_picture = m.get('SourceFacePicture')

        if m.get('SourceFacePictureFile') is not None:
            self.source_face_picture_file_object = m.get('SourceFacePictureFile')

        if m.get('SourceFacePictureUrl') is not None:
            self.source_face_picture_url = m.get('SourceFacePictureUrl')

        return self

