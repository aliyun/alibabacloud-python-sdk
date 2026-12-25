# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GeneralImageGenerationShrinkRequest(DaraModel):
    def __init__(
        self,
        job_type: str = None,
        mode: str = None,
        n: int = None,
        operation: str = None,
        prompt: str = None,
        prompt_extend: bool = None,
        ratio: str = None,
        reference_url_shrink: str = None,
        resolution: str = None,
        scene: str = None,
        watermark: bool = None,
    ):
        # The task type. Select the generation method.   
        # text_to_image: Generate images using only text descriptions.   
        # image_to_image: Generate or edit images based on existing images.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The generation mode. The lite mode is faster and more cost-effective. The plus mode provides finer image effects and supports more reference images.
        # 
        # This parameter is required.
        self.mode = mode
        # The number of images generated per request. Valid values: 1 to 4. Default value: 1.
        self.n = n
        # The specific operation for image generation or editing. Only one operation can be selected. Valid values:   
        # [general] scenario
        # *   general_generate (General generation)
        #     
        # *   outpaint (AI outpainting)
        #     
        # [product_ecommerce] scenario
        #     
        # *   scene_generate (Scene image generation)
        #     
        # *   product_replace (Product replacement)
        #     
        # [cloth_ecommerce] scenario
        #     
        # *   model_generate (Model image generation)
        #     
        # [product_ecommerce] and [cloth_ecommerce] scenarios
        #     
        # *   detail_generate (Detail image generation)
        #     
        # *   selling_point_generate (Selling point image generation)
        #     
        # *   scene_variation (Scene variation)
        #     
        # *   subject_extract (Subject extraction)
        #     
        # *   recolor (Recolor)
        # 
        # This parameter is required.
        self.operation = operation
        # The content of the image you want to generate. Enter only one prompt, up to 5,000 characters.
        # 
        # This parameter is required.
        self.prompt = prompt
        # Specifies whether automatic optimization is applied to the entered prompt. When enabled, image details are completed to make the generated effect closer to the description. Default value: true.
        self.prompt_extend = prompt_extend
        # The aspect ratio of the image. Valid values: 1:1, 2:3, 3:2, 4:3, 3:4, 16:9, and 9:16. Default value: 1:1.
        self.ratio = ratio
        # The URLs of the reference images. Enter publicly accessible links.
        # Used only for image-to-image generation. Not supported for text-to-image generation.
        # The number of images that can be uploaded varies by mode: up to 3 images in lite mode and up to 9 images in plus mode.
        self.reference_url_shrink = reference_url_shrink
        # The resolution of the output image. Valid values: 1K and 2K. Default value: 1K.
        self.resolution = resolution
        # The scenario. Scenarios are divided into general (general scenario), product_ecommerce (general product scenario), and cloth_ecommerce (apparel and accessories scenario). Only one scenario can be selected.
        # *   If the task type is text_to_image, only general is supported.
        #     
        # *   If the task type is image_to_image, general, product_ecommerce, and cloth_ecommerce are supported.
        # 
        # This parameter is required.
        self.scene = scene
        # Specifies whether to add a watermark to the generated image. Default value: false.
        self.watermark = watermark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.n is not None:
            result['N'] = self.n

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.prompt_extend is not None:
            result['PromptExtend'] = self.prompt_extend

        if self.ratio is not None:
            result['Ratio'] = self.ratio

        if self.reference_url_shrink is not None:
            result['ReferenceUrl'] = self.reference_url_shrink

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.watermark is not None:
            result['Watermark'] = self.watermark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('N') is not None:
            self.n = m.get('N')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('PromptExtend') is not None:
            self.prompt_extend = m.get('PromptExtend')

        if m.get('Ratio') is not None:
            self.ratio = m.get('Ratio')

        if m.get('ReferenceUrl') is not None:
            self.reference_url_shrink = m.get('ReferenceUrl')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Watermark') is not None:
            self.watermark = m.get('Watermark')

        return self

