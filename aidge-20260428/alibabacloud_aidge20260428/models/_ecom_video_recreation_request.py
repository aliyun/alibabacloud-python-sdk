# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aidge20260428 import models as main_models
from darabonba.model import DaraModel

class EcomVideoRecreationRequest(DaraModel):
    def __init__(
        self,
        input: main_models.EcomVideoRecreationRequestInput = None,
        output: main_models.EcomVideoRecreationRequestOutput = None,
    ):
        # The input parameters for video recreation.
        # 
        # This parameter is required.
        self.input = input
        # The output specifications and subtitle configuration for the final video.
        self.output = output

    def validate(self):
        if self.input:
            self.input.validate()
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.output is not None:
            result['Output'] = self.output.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            temp_model = main_models.EcomVideoRecreationRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('Output') is not None:
            temp_model = main_models.EcomVideoRecreationRequestOutput()
            self.output = temp_model.from_map(m.get('Output'))

        return self

class EcomVideoRecreationRequestOutput(DaraModel):
    def __init__(
        self,
        duration: int = None,
        quality: str = None,
        ratio: str = None,
        subtitles: main_models.EcomVideoRecreationRequestOutputSubtitles = None,
    ):
        # The target duration in seconds. In reference mode, the input value is ignored and forced to -1, following the original video duration. In rebuild mode, you can pass an integer from 5 to 60 seconds, or pass -1 for automatic duration.
        self.duration = duration
        # The output resolution. Default value: 720p.
        self.quality = quality
        # The output aspect ratio. Default value: auto (automatically matches the original video).
        self.ratio = ratio
        # The subtitle settings.
        self.subtitles = subtitles

    def validate(self):
        if self.subtitles:
            self.subtitles.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        if self.quality is not None:
            result['Quality'] = self.quality

        if self.ratio is not None:
            result['Ratio'] = self.ratio

        if self.subtitles is not None:
            result['Subtitles'] = self.subtitles.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Quality') is not None:
            self.quality = m.get('Quality')

        if m.get('Ratio') is not None:
            self.ratio = m.get('Ratio')

        if m.get('Subtitles') is not None:
            temp_model = main_models.EcomVideoRecreationRequestOutputSubtitles()
            self.subtitles = temp_model.from_map(m.get('Subtitles'))

        return self

class EcomVideoRecreationRequestOutputSubtitles(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable subtitles.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class EcomVideoRecreationRequestInput(DaraModel):
    def __init__(
        self,
        change_description: str = None,
        mode: str = None,
        person_reference_image_urls: List[str] = None,
        product_image_urls: List[str] = None,
        product_info: main_models.EcomVideoRecreationRequestInputProductInfo = None,
        recreate_mode: str = None,
        source_video_url: str = None,
    ):
        # The description or supplementary constraints for the target person during person replacement. Length: 1 to 500 characters. Required when PersonReferenceImageUrls is not provided.   
        # Example: The target person is an adult male, retaining the original clothing and actions.
        self.change_description = change_description
        # The replacement mode. Valid values: product_replacement (default) and person_replacement.
        self.mode = mode
        # The URLs of the reference images for the target person during person replacement. You can provide 1 to 5 images, which must be of the same person. We recommend arranging them in the order of facial close-up, front, 45-degree angle, side, and back.
        self.person_reference_image_urls = person_reference_image_urls
        # Required for product replacement. The URL of the target product image. You can upload 1 to 8 images for the same SKU. If more than 8 images are passed, only the first 8 images are used. We recommend that the subject is clear, unoccluded, and has a clean background.
        self.product_image_urls = product_image_urls
        # The target product information. We recommend that you fill in this field to improve voiceover accuracy.
        self.product_info = product_info
        # The generation mode. Default value: reference. Valid values: reference (directly references the original video) and rebuild (deconstructs the original video before regenerating). The reference mode only supports input videos up to 60 seconds.
        self.recreate_mode = recreate_mode
        # The HTTP(S) URL of the reference video. The duration ranges from 2 to 360 seconds. The URL must remain accessible during task execution. We recommend a validity period of no less than 24 hours.
        # 
        # This parameter is required.
        self.source_video_url = source_video_url

    def validate(self):
        if self.product_info:
            self.product_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.change_description is not None:
            result['ChangeDescription'] = self.change_description

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.person_reference_image_urls is not None:
            result['PersonReferenceImageUrls'] = self.person_reference_image_urls

        if self.product_image_urls is not None:
            result['ProductImageUrls'] = self.product_image_urls

        if self.product_info is not None:
            result['ProductInfo'] = self.product_info.to_map()

        if self.recreate_mode is not None:
            result['RecreateMode'] = self.recreate_mode

        if self.source_video_url is not None:
            result['SourceVideoUrl'] = self.source_video_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChangeDescription') is not None:
            self.change_description = m.get('ChangeDescription')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('PersonReferenceImageUrls') is not None:
            self.person_reference_image_urls = m.get('PersonReferenceImageUrls')

        if m.get('ProductImageUrls') is not None:
            self.product_image_urls = m.get('ProductImageUrls')

        if m.get('ProductInfo') is not None:
            temp_model = main_models.EcomVideoRecreationRequestInputProductInfo()
            self.product_info = temp_model.from_map(m.get('ProductInfo'))

        if m.get('RecreateMode') is not None:
            self.recreate_mode = m.get('RecreateMode')

        if m.get('SourceVideoUrl') is not None:
            self.source_video_url = m.get('SourceVideoUrl')

        return self

class EcomVideoRecreationRequestInputProductInfo(DaraModel):
    def __init__(
        self,
        category: str = None,
        detail: str = None,
        title: str = None,
    ):
        # The product category.  
        # Example: Women\"s clothing/Sun protection clothing
        self.category = category
        # The actual product information (such as SKU, brand, color, material, size, specifications, logo, and usage instructions), used to constrain voiceover facts.  
        # Example: Pale yellow, cooling fabric, sun protection down to the back of the hand, UPF50+
        self.detail = detail
        # Required for product replacement. The name of the target product to be replaced. Maximum length: 200 characters.  
        # Example: Pale yellow cooling sun protection clothing
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.detail is not None:
            result['Detail'] = self.detail

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Detail') is not None:
            self.detail = m.get('Detail')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

