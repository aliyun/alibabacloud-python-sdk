# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class CreateViralReplicaTaskRequest(DaraModel):
    def __init__(
        self,
        input: main_models.CreateViralReplicaTaskRequestInput = None,
        parameters: main_models.CreateViralReplicaTaskRequestParameters = None,
    ):
        # The input materials and customization requirements for the replication task. You must provide a main reference video and product images. You can also add character materials, brand logos, other reference images, and text descriptions.
        # 
        # This parameter is required.
        self.input = input
        # The output requirements for the replicated video. You must specify the resolution, aspect ratio, language, and subtitle toggle. You can also specify the target duration.
        # 
        # This parameter is required.
        self.parameters = parameters

    def validate(self):
        if self.input:
            self.input.validate()
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['input'] = self.input.to_map()

        if self.parameters is not None:
            result['parameters'] = self.parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('input') is not None:
            temp_model = main_models.CreateViralReplicaTaskRequestInput()
            self.input = temp_model.from_map(m.get('input'))

        if m.get('parameters') is not None:
            temp_model = main_models.CreateViralReplicaTaskRequestParameters()
            self.parameters = temp_model.from_map(m.get('parameters'))

        return self

class CreateViralReplicaTaskRequestParameters(DaraModel):
    def __init__(
        self,
        ai_watermark: bool = None,
        brand_watermark: bool = None,
        duration: int = None,
        language: str = None,
        resolution: str = None,
        size: str = None,
        subtitle: bool = None,
    ):
        # Specifies whether to add an AI watermark to the output video. Set to true to enable this feature, or set to false or omit this parameter to disable it. This feature can be enabled simultaneously with brandWatermark.
        self.ai_watermark = ai_watermark
        # Specifies whether to add a brand watermark to the output video. Set to true to enable this feature, or set to false or omit this parameter to disable it. This feature can be enabled simultaneously with aiWatermark.
        self.brand_watermark = brand_watermark
        # The target video duration in seconds. Valid values: integers from 1 to 60. If this parameter is omitted, the duration of the main reference video is rounded up to the nearest whole second.
        self.duration = duration
        # The language or dialect used in the replicated video. Valid values: zh-CN, yue, dongbei, chongqing, en, ja, ko, es, pt, id, taiwan, shaanxi, sichuan, shanghai, fr, and ar.
        # 
        # This parameter is required.
        self.language = language
        # The resolution of the output video. Valid values: 720P and 1080P.
        # 
        # This parameter is required.
        self.resolution = resolution
        # The aspect ratio of the output video. Valid values: 9:16, 16:9, 3:4, 4:3, and 1:1.
        # 
        # This parameter is required.
        self.size = size
        # Specifies whether to generate subtitles. Pass a JSON boolean value. true indicates that subtitles are generated, and false indicates that subtitles are not generated.
        # 
        # This parameter is required.
        self.subtitle = subtitle

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_watermark is not None:
            result['aiWatermark'] = self.ai_watermark

        if self.brand_watermark is not None:
            result['brandWatermark'] = self.brand_watermark

        if self.duration is not None:
            result['duration'] = self.duration

        if self.language is not None:
            result['language'] = self.language

        if self.resolution is not None:
            result['resolution'] = self.resolution

        if self.size is not None:
            result['size'] = self.size

        if self.subtitle is not None:
            result['subtitle'] = self.subtitle

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiWatermark') is not None:
            self.ai_watermark = m.get('aiWatermark')

        if m.get('brandWatermark') is not None:
            self.brand_watermark = m.get('brandWatermark')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('language') is not None:
            self.language = m.get('language')

        if m.get('resolution') is not None:
            self.resolution = m.get('resolution')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('subtitle') is not None:
            self.subtitle = m.get('subtitle')

        return self

class CreateViralReplicaTaskRequestInput(DaraModel):
    def __init__(
        self,
        logo_image: main_models.CreateViralReplicaTaskRequestInputLogoImage = None,
        other_image: main_models.CreateViralReplicaTaskRequestInputOtherImage = None,
        product_images: List[main_models.CreateViralReplicaTaskRequestInputProductImages] = None,
        prompt: str = None,
        role_materials: List[main_models.CreateViralReplicaTaskRequestInputRoleMaterials] = None,
        video_url: str = None,
    ):
        # The optional brand logo image, provided through the url.
        self.logo_image = logo_image
        # The optional other reference image, such as a scene image, provided through the url.
        self.other_image = other_image
        # The list of product images to be displayed in the replicated video. This parameter is required. You can specify 1 to 5 images. For each item, provide the url of the image.
        # 
        # This parameter is required.
        self.product_images = product_images
        # The supplementary requirements for the replicated video, such as the product features to be highlighted. This parameter is optional and can contain up to 1,000 characters.
        self.prompt = prompt
        # The optional list of character reference materials. You can specify up to 3 items in total, including at most 1 video. The remaining items can be images.
        self.role_materials = role_materials
        # The public HTTP or HTTPS URL of the main reference video used to guide the replication. The duration must be greater than 0 and no more than 60 seconds. The file size must not exceed 200 MiB.
        # 
        # This parameter is required.
        self.video_url = video_url

    def validate(self):
        if self.logo_image:
            self.logo_image.validate()
        if self.other_image:
            self.other_image.validate()
        if self.product_images:
            for v1 in self.product_images:
                 if v1:
                    v1.validate()
        if self.role_materials:
            for v1 in self.role_materials:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.logo_image is not None:
            result['logoImage'] = self.logo_image.to_map()

        if self.other_image is not None:
            result['otherImage'] = self.other_image.to_map()

        result['productImages'] = []
        if self.product_images is not None:
            for k1 in self.product_images:
                result['productImages'].append(k1.to_map() if k1 else None)

        if self.prompt is not None:
            result['prompt'] = self.prompt

        result['roleMaterials'] = []
        if self.role_materials is not None:
            for k1 in self.role_materials:
                result['roleMaterials'].append(k1.to_map() if k1 else None)

        if self.video_url is not None:
            result['videoUrl'] = self.video_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('logoImage') is not None:
            temp_model = main_models.CreateViralReplicaTaskRequestInputLogoImage()
            self.logo_image = temp_model.from_map(m.get('logoImage'))

        if m.get('otherImage') is not None:
            temp_model = main_models.CreateViralReplicaTaskRequestInputOtherImage()
            self.other_image = temp_model.from_map(m.get('otherImage'))

        self.product_images = []
        if m.get('productImages') is not None:
            for k1 in m.get('productImages'):
                temp_model = main_models.CreateViralReplicaTaskRequestInputProductImages()
                self.product_images.append(temp_model.from_map(k1))

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        self.role_materials = []
        if m.get('roleMaterials') is not None:
            for k1 in m.get('roleMaterials'):
                temp_model = main_models.CreateViralReplicaTaskRequestInputRoleMaterials()
                self.role_materials.append(temp_model.from_map(k1))

        if m.get('videoUrl') is not None:
            self.video_url = m.get('videoUrl')

        return self

class CreateViralReplicaTaskRequestInputRoleMaterials(DaraModel):
    def __init__(
        self,
        type: str = None,
        url: str = None,
    ):
        # The type of the character reference material. image indicates an image, and video indicates a video.
        # 
        # This parameter is required.
        self.type = type
        # The public HTTP or HTTPS URL of the character reference material. The size of an image must not exceed 20 MiB. The size of a video must not exceed 200 MiB, and its duration must not exceed 15 seconds.
        # 
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['type'] = self.type

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class CreateViralReplicaTaskRequestInputProductImages(DaraModel):
    def __init__(
        self,
        url: str = None,
    ):
        # The public HTTP or HTTPS URL of the product image. The size of a single image must not exceed 20 MiB.
        # 
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class CreateViralReplicaTaskRequestInputOtherImage(DaraModel):
    def __init__(
        self,
        url: str = None,
    ):
        # The public HTTP or HTTPS URL of the other reference image. The file size must not exceed 20 MiB.
        # 
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class CreateViralReplicaTaskRequestInputLogoImage(DaraModel):
    def __init__(
        self,
        url: str = None,
    ):
        # The public HTTP or HTTPS URL of the brand logo image. The file size must not exceed 20 MiB.
        # 
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')

        return self

