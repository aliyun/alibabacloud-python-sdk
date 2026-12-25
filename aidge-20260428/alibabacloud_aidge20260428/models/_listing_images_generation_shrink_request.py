# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListingImagesGenerationShrinkRequest(DaraModel):
    def __init__(
        self,
        first_image_white_background: bool = None,
        image_url_shrink: str = None,
        mode: str = None,
        product_description: str = None,
        product_title: str = None,
        ratio: str = None,
        reference_image_url_shrink: str = None,
        requested_image_count: int = None,
        resolution: str = None,
        suite_type: str = None,
        target_language: str = None,
    ):
        # Specifies whether the first image has a white background. This parameter takes effect only when the suite type is mainImage and no reference images are provided. If set to true, the first image is generated with a white background. If reference images are provided, this parameter does not take effect. Default value: false.
        self.first_image_white_background = first_image_white_background
        # The product image URLs. Supports multiple specifications or angles for the same product. The lite mode supports up to 2 images, and the plus mode supports up to 5 images. We recommend using white-background images. The URLs must be publicly accessible over HTTP or HTTPS. Supported formats: JPG, JPEG, PNG, BMP, and WEBP. Resolution: 256 to 2,049 pixels per side. Maximum file size: 10 MB.
        # 
        # This parameter is required.
        self.image_url_shrink = image_url_shrink
        # The generation mode. Valid values:
        # - plus: The only supported value.
        # 
        # This parameter is required.
        self.mode = mode
        # The product description. The length is 1 to 2,000 characters. It can include materials, specifications, usage, and actual selling points, which are used to generate the suite content.
        self.product_description = product_description
        # The product title. The length is 1 to 200 characters.
        # 
        # This parameter is required.
        self.product_title = product_title
        # The aspect ratio. Valid values: 1:1, 2:3, 3:2, 3:4, 4:3, 9:16, and 16:9. This parameter takes effect only for main images and detail images. Both A+ types use fixed sizes, so this parameter does not take effect for A+ images. Default value: 1:1.
        self.ratio = ratio
        # The layout reference images for each page. If specified, the number of images must equal RequestedImageCount, and the images correspond to each page in array order. Currently, this parameter references the structural layout, while the overall style is provided by separate style text. Upload as many images as you need to generate. Maximum number of images: 8.
        self.reference_image_url_shrink = reference_image_url_shrink
        # The number of images to generate. When no reference images are provided, the valid values are integers from 4 to 8. Default value: 6.
        self.requested_image_count = requested_image_count
        # The resolution. Valid values:
        # - 1K: 1K resolution.
        # - 2K: 2K resolution.
        # This parameter is required for non-A+ suites. It does not take effect when SuiteType is set to aplus or aplusProWeb.
        self.resolution = resolution
        # The suite image type. Valid values:
        # - mainImage: Main image.
        # - detailImage: Detail image.
        # - aplus: Standard A+ image.
        # - aplusProWeb: Premium A+ image for web.
        # 
        # This parameter is required.
        self.suite_type = suite_type
        # The target language code. Valid values:
        # - zh: Chinese.
        # - en: English.
        # - de: German.
        # - fr: French.
        # - ru: Russian.
        # - it: Italian.
        # - es: Spanish.
        # - ko: Korean.
        # - th: Thai.
        # - pt: Portuguese.
        # - ms: Malay.
        # - nl: Dutch.
        # - pl: Polish.
        # - sv: Swedish.
        # - tr: Turkish.
        # - ja: Japanese.
        # 
        # This parameter is required.
        self.target_language = target_language

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.first_image_white_background is not None:
            result['FirstImageWhiteBackground'] = self.first_image_white_background

        if self.image_url_shrink is not None:
            result['ImageUrl'] = self.image_url_shrink

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.product_description is not None:
            result['ProductDescription'] = self.product_description

        if self.product_title is not None:
            result['ProductTitle'] = self.product_title

        if self.ratio is not None:
            result['Ratio'] = self.ratio

        if self.reference_image_url_shrink is not None:
            result['ReferenceImageUrl'] = self.reference_image_url_shrink

        if self.requested_image_count is not None:
            result['RequestedImageCount'] = self.requested_image_count

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.suite_type is not None:
            result['SuiteType'] = self.suite_type

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirstImageWhiteBackground') is not None:
            self.first_image_white_background = m.get('FirstImageWhiteBackground')

        if m.get('ImageUrl') is not None:
            self.image_url_shrink = m.get('ImageUrl')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ProductDescription') is not None:
            self.product_description = m.get('ProductDescription')

        if m.get('ProductTitle') is not None:
            self.product_title = m.get('ProductTitle')

        if m.get('Ratio') is not None:
            self.ratio = m.get('Ratio')

        if m.get('ReferenceImageUrl') is not None:
            self.reference_image_url_shrink = m.get('ReferenceImageUrl')

        if m.get('RequestedImageCount') is not None:
            self.requested_image_count = m.get('RequestedImageCount')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('SuiteType') is not None:
            self.suite_type = m.get('SuiteType')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        return self

