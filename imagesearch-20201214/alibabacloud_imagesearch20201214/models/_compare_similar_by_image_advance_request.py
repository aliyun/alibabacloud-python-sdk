# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class CompareSimilarByImageAdvanceRequest(DaraModel):
    def __init__(
        self,
        instance_name: str = None,
        primary_pic_content_object: BinaryIO = None,
        secondary_pic_content_object: BinaryIO = None,
    ):
        # The name of the Image Search instance. The name can be up to 20 characters in length.
        # If you have purchased an Image Search instance, you can log on to the <props="intl">[Image Search console](https://imagesearch.console.alibabacloud.com)<props="china">[Image Search console](https://imagesearch.console.aliyun.com) to view the instance name.
        # If you have not purchased an Image Search instance, refer to [Activate the service](https://help.aliyun.com/document_detail/179178.html) and [Create an instance](https://help.aliyun.com/document_detail/66569.html).
        # > The instance name here is not the instance ID. Distinguish between them when you use the instance.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The image content.
        # 
        # - The image size cannot exceed 4 MB.
        # - Image formats: PNG, JPG, JPEG, BMP, GIF, WEBP, TIFF, and PPM.
        # - The transmission wait time cannot exceed 5 seconds.
        # <props="china">
        # - When the service type is product image search, generic image search, furniture and home furnishing image search, or industrial hardware image search, the image width and height must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        # 
        # <props="china">
        # - When the service type is trademark image search, the image width and height must be greater than or equal to 200 pixels and less than 4,096 pixels.
        # 
        # <props="china">
        # - When the service type is fabric image search, the image width and height must be greater than or equal to 448 pixels and less than or equal to 4,096 pixels.
        # 
        # <props="intl">
        # - When the service type is product image search or generic image search, the image width and height must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        # 
        # - The image cannot contain rotation information.
        # 
        # > **To call the operation by using an SDK:** - Only SDK V3 is supported. You do not need to specify the PrimaryPicContent field. The SDK encapsulates this field into the PrimaryPicContentObject field and automatically converts it to Base64 encoding. For specific examples, refer to [Java SDK](https://help.aliyun.com/document_detail/179188.html). - The SDK does not support directly passing image URLs. SDK V3 provides an alternative method to upload images by URL. For specific examples, refer to [Java SDK](https://help.aliyun.com/document_detail/179188.html).
        # 
        # This parameter is required.
        self.primary_pic_content_object = primary_pic_content_object
        # The image content.
        # 
        # - The image size cannot exceed 4 MB.
        # - Image formats: PNG, JPG, JPEG, BMP, GIF, WEBP, TIFF, and PPM.
        # - The transmission wait time cannot exceed 5 seconds.
        # <props="china">
        # - When the service type is product image search, generic image search, furniture and home furnishing image search, or industrial hardware image search, the image width and height must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        # 
        # <props="china">
        # - When the service type is trademark image search, the image width and height must be greater than or equal to 200 pixels and less than 4,096 pixels.
        # 
        # <props="china">
        # - When the service type is fabric image search, the image width and height must be greater than or equal to 448 pixels and less than or equal to 4,096 pixels.
        # 
        # <props="intl">
        # - When the service type is product image search or generic image search, the image width and height must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        # 
        # - The image cannot contain rotation information.
        # 
        # > **To call the operation by using an SDK:** - Only SDK V3 is supported. You do not need to specify the PrimaryPicContent field. The SDK encapsulates this field into the PrimaryPicContentObject field and automatically converts it to Base64 encoding. For specific examples, refer to [Java SDK](https://help.aliyun.com/document_detail/179188.html). - The SDK does not support directly passing image URLs. SDK V3 provides an alternative method to upload images by URL. For specific examples, refer to [Java SDK](https://help.aliyun.com/document_detail/179188.html).
        # 
        # This parameter is required.
        self.secondary_pic_content_object = secondary_pic_content_object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.primary_pic_content_object is not None:
            result['PrimaryPicContent'] = self.primary_pic_content_object

        if self.secondary_pic_content_object is not None:
            result['SecondaryPicContent'] = self.secondary_pic_content_object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('PrimaryPicContent') is not None:
            self.primary_pic_content_object = m.get('PrimaryPicContent')

        if m.get('SecondaryPicContent') is not None:
            self.secondary_pic_content_object = m.get('SecondaryPicContent')

        return self

