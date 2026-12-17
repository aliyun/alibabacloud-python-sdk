# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImAuditRequest(DaraModel):
    def __init__(
        self,
        biz_type: str = None,
        contents: str = None,
        images: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scenes: str = None,
    ):
        # The business type. Default value: public configuration.
        self.biz_type = biz_type
        # The JSON array of text content. This is a user-defined array. By default, a maximum of five text segments are processed. Each text segment can contain up to 10,000 characters, including punctuation marks. Specify at least one of the Images and Contents parameters.
        self.contents = contents
        # The JSON array of image URLs. By default, a maximum of five images are processed. You can obtain the URLs by choosing **MPS console** > **media management** > **media list**. Specify at least one of the Images and Contents parameters. The image files to be moderated must meet the following limits. Otherwise, the job may fail:
        # 
        # - The size of an image does not exceed 20 MB, the height or width does not exceed 30,000 pixels, and the total number of pixels does not exceed 250 million.
        # 
        # - (Recommended) The resolution of an image is no less than 256 × 256 pixels. A low resolution may affect the moderation results.
        self.images = images
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The moderation scenarios. You can specify multiple scenarios and separate them with commas (,). For example, {"porn","terrorism"} indicates that the images are moderated for both pornographic content and terrorist and political content. Valid values:
        # 
        # - porn: intelligent detection of pornographic content in images.
        # 
        # - terrorism: detection of terrorist and political content in images.
        # 
        # - ad: detection of ad violations in images and text.
        # 
        # - qrcode: detection of QR codes in images.
        # 
        # - live: detection of undesirable scenes in images.
        # 
        # - logo: detection of logos in images.
        # 
        # - antispam: text anti-spam. This value applies only to text.
        # 
        # This parameter is required.
        self.scenes = scenes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.contents is not None:
            result['Contents'] = self.contents

        if self.images is not None:
            result['Images'] = self.images

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scenes is not None:
            result['Scenes'] = self.scenes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('Contents') is not None:
            self.contents = m.get('Contents')

        if m.get('Images') is not None:
            self.images = m.get('Images')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Scenes') is not None:
            self.scenes = m.get('Scenes')

        return self

