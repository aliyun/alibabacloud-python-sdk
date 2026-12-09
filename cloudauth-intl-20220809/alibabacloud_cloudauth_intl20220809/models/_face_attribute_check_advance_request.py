# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class FaceAttributeCheckAdvanceRequest(DaraModel):
    def __init__(
        self,
        merchant_user_id: str = None,
        source_face_picture: str = None,
        source_face_picture_file_object: BinaryIO = None,
        source_face_picture_url: str = None,
    ):
        # The custom user ID or another identifier that identifies a specific user, such as a phone number or email address. Mask the value of this field in advance, such as by hashing the value.
        self.merchant_user_id = merchant_user_id
        # The Base64-encoded image. If you pass the face image by using Base64 encoding, check the image size and do not pass oversized images.
        self.source_face_picture = source_face_picture
        # The portrait image, transmitted as a file stream.
        self.source_face_picture_file_object = source_face_picture_file_object
        # The URL of the portrait image, which must be an HTTP or HTTPS link accessible over the Internet.
        self.source_face_picture_url = source_face_picture_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.merchant_user_id is not None:
            result['MerchantUserId'] = self.merchant_user_id

        if self.source_face_picture is not None:
            result['SourceFacePicture'] = self.source_face_picture

        if self.source_face_picture_file_object is not None:
            result['SourceFacePictureFile'] = self.source_face_picture_file_object

        if self.source_face_picture_url is not None:
            result['SourceFacePictureUrl'] = self.source_face_picture_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MerchantUserId') is not None:
            self.merchant_user_id = m.get('MerchantUserId')

        if m.get('SourceFacePicture') is not None:
            self.source_face_picture = m.get('SourceFacePicture')

        if m.get('SourceFacePictureFile') is not None:
            self.source_face_picture_file_object = m.get('SourceFacePictureFile')

        if m.get('SourceFacePictureUrl') is not None:
            self.source_face_picture_url = m.get('SourceFacePictureUrl')

        return self

