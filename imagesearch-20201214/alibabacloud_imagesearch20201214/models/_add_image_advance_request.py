# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class AddImageAdvanceRequest(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        crop: bool = None,
        custom_content: str = None,
        instance_name: str = None,
        int_attr: int = None,
        int_attr_2: int = None,
        int_attr_3: int = None,
        int_attr_4: int = None,
        pic_content_object: BinaryIO = None,
        pic_name: str = None,
        product_id: str = None,
        region: str = None,
        str_attr: str = None,
        str_attr_2: str = None,
        str_attr_3: str = None,
        str_attr_4: str = None,
    ):
        # The image category. For more information, see [Category reference](https://help.aliyun.com/document_detail/179184.html).
        # > - For product image search, if you specify a category, the specified category is used. If you do not specify a category, the system predicts the category. You can obtain the predicted category from the response.
        # <props="china">
        # - For fabric, trademark, generic, furniture and home decor, and industrial hardware image search, the system sets the category to 88888888 regardless of whether you specify a category.
        # 
        # - For generic image search, the system sets the category to 88888888 regardless of whether you specify a category.
        self.category_id = category_id
        # Specifies whether to perform subject identification. Default value: true.
        #  - true: The system performs subject identification and searches based on the identified subject. You can obtain the subject identification result from the response.
        # - false: The system does not perform subject identification and searches based on the entire image.
        # 
        # <props="china">For fabric image search, this parameter is ignored and the system searches based on the entire image.
        self.crop = crop
        # The custom content. The content can be up to 4,096 characters in length.
        # > This parameter is returned in query results. For example, you can add text such as the image description.
        self.custom_content = custom_content
        # The name of the Image Search instance. The name can be up to 20 characters in length.
        # If you have already purchased an Image Search instance, you can log on to the [Image Search console](https://imagesearch.console.aliyun.com/) to view the instance name.
        # If you have not purchased an Image Search instance, refer to [Activate the service](https://help.aliyun.com/document_detail/179178.html) and [Create an instance](https://help.aliyun.com/document_detail/66569.html).
        # > The instance name is different from the instance ID. Make sure to distinguish between them.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The integer attribute. You can use this parameter to filter query results. This parameter is returned in query results.
        self.int_attr = int_attr
        # The integer attribute. You can use this parameter to filter query results. This parameter is returned in query results.
        self.int_attr_2 = int_attr_2
        # The integer attribute. You can use this parameter to filter query results. This parameter is returned in query results.
        self.int_attr_3 = int_attr_3
        # The integer attribute. You can use this parameter to filter query results. This parameter is returned in query results.
        self.int_attr_4 = int_attr_4
        # The image content.
        #  - The image size cannot exceed 4 MB.
        #  - Supported image formats: PNG, JPG, JPEG, BMP, GIF, WEBP, TIFF, and PPM.
        #  - The transmission timeout period cannot exceed 5 seconds.
        # <props="china">
        #  - If the service type is product image search, generic image search, furniture and home decor image search, or industrial hardware image search, the width and height of the image must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        #   If the service type is trademark image search, the width and height of the image must be greater than or equal to 200 pixels and less than 4,096 pixels.
        #  If the service type is fabric image search, the width and height of the image must be greater than or equal to 448 pixels and less than or equal to 4,096 pixels.
        # 
        # <props="intl">
        #  - If the service type is product image search or generic image search, the width and height of the image must be greater than or equal to 100 pixels and less than or equal to 4,096 pixels.
        # 
        # - The image cannot contain rotation information.
        # 
        # > - **Call the operation by using an SDK:**
        #   - If you use SDK V3, you do not need to specify the PicContent parameter. The SDK encapsulates this parameter into the PicContentObject parameter and automatically converts it to Base64 encoding. For specific examples, refer to [SDK for Java](https://help.aliyun.com/document_detail/179188.html).
        #   - The SDK does not support passing an image URL directly. SDK V3 provides an alternative method to upload an image by URL. For specific examples, refer to [SDK for Java](https://help.aliyun.com/document_detail/179188.html).
        # - **Call the operation by using the Alibaba Cloud OpenAPI portal:**
        #   - If you use the **2019-03-25** version, specify the **Base64** encoding of the image in the **PicContent** parameter.
        #   - If you use the **2020-12-14** version, click Upload in the **PicContent** parameter to upload the image directly.
        # 
        # This parameter is required.
        self.pic_content_object = pic_content_object
        # The image name. The name can be up to 256 characters in length.
        # > - The combination of ProductId and PicName uniquely identifies an image.
        # - If you add images with the same ProductId and PicName multiple times, the last added image overwrites the previously added images.
        # 
        # This parameter is required.
        self.pic_name = pic_name
        # The product ID. The ID can be up to 256 characters in length.
        # 
        # > A product can have multiple images.
        # 
        # This parameter is required.
        self.product_id = product_id
        # The subject area of the image. The format is `x1,x2,y1,y2`, where `x1,y1` specifies the upper-left corner and `x2,y2` specifies the lower-right corner.
        # > - If you specify the Region parameter, the system searches based on the specified region regardless of the value of the Crop parameter.
        # <props="china">
        # - For fabric image search, this parameter is ignored and the system searches based on the entire image.
        # 
        # - The Region parameter is unitless and is marked based on the width and height of the image in pixels. If the image is scaled, the value of the Region parameter must be scaled proportionally.
        self.region = region
        # The string attribute. The attribute can be up to 128 characters in length. You can use this parameter to filter query results. This parameter is returned in query results.
        # > Special characters such as \¥$&% are not supported.
        self.str_attr = str_attr
        # The string attribute. The attribute can be up to 128 characters in length. You can use this parameter to filter query results. This parameter is returned in query results.
        # > Special characters such as \¥$&% are not supported.
        self.str_attr_2 = str_attr_2
        # The string attribute. The attribute can be up to 128 characters in length. You can use this parameter to filter query results. This parameter is returned in query results.
        # > Special characters such as \¥$&% are not supported.
        self.str_attr_3 = str_attr_3
        # The string attribute. The attribute can be up to 128 characters in length. You can use this parameter to filter query results. This parameter is returned in query results.
        # > Special characters such as \¥$&% are not supported.
        self.str_attr_4 = str_attr_4

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.crop is not None:
            result['Crop'] = self.crop

        if self.custom_content is not None:
            result['CustomContent'] = self.custom_content

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.int_attr is not None:
            result['IntAttr'] = self.int_attr

        if self.int_attr_2 is not None:
            result['IntAttr2'] = self.int_attr_2

        if self.int_attr_3 is not None:
            result['IntAttr3'] = self.int_attr_3

        if self.int_attr_4 is not None:
            result['IntAttr4'] = self.int_attr_4

        if self.pic_content_object is not None:
            result['PicContent'] = self.pic_content_object

        if self.pic_name is not None:
            result['PicName'] = self.pic_name

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.region is not None:
            result['Region'] = self.region

        if self.str_attr is not None:
            result['StrAttr'] = self.str_attr

        if self.str_attr_2 is not None:
            result['StrAttr2'] = self.str_attr_2

        if self.str_attr_3 is not None:
            result['StrAttr3'] = self.str_attr_3

        if self.str_attr_4 is not None:
            result['StrAttr4'] = self.str_attr_4

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('Crop') is not None:
            self.crop = m.get('Crop')

        if m.get('CustomContent') is not None:
            self.custom_content = m.get('CustomContent')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('IntAttr') is not None:
            self.int_attr = m.get('IntAttr')

        if m.get('IntAttr2') is not None:
            self.int_attr_2 = m.get('IntAttr2')

        if m.get('IntAttr3') is not None:
            self.int_attr_3 = m.get('IntAttr3')

        if m.get('IntAttr4') is not None:
            self.int_attr_4 = m.get('IntAttr4')

        if m.get('PicContent') is not None:
            self.pic_content_object = m.get('PicContent')

        if m.get('PicName') is not None:
            self.pic_name = m.get('PicName')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('StrAttr') is not None:
            self.str_attr = m.get('StrAttr')

        if m.get('StrAttr2') is not None:
            self.str_attr_2 = m.get('StrAttr2')

        if m.get('StrAttr3') is not None:
            self.str_attr_3 = m.get('StrAttr3')

        if m.get('StrAttr4') is not None:
            self.str_attr_4 = m.get('StrAttr4')

        return self

