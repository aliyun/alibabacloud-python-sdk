# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_aidge20260428 import models as main_models
from darabonba.model import DaraModel

class VideoGenerationRequest(DaraModel):
    def __init__(
        self,
        input: main_models.VideoGenerationRequestInput = None,
        intent: main_models.VideoGenerationRequestIntent = None,
        output: main_models.VideoGenerationRequestOutput = None,
    ):
        # The product input.
        # 
        # This parameter is required.
        self.input = input
        # The intent parameters. This parameter is currently unavailable.
        self.intent = intent
        # The output parameters.
        # 
        # This parameter is required.
        self.output = output

    def validate(self):
        if self.input:
            self.input.validate()
        if self.intent:
            self.intent.validate()
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.intent is not None:
            result['Intent'] = self.intent.to_map()

        if self.output is not None:
            result['Output'] = self.output.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            temp_model = main_models.VideoGenerationRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('Intent') is not None:
            temp_model = main_models.VideoGenerationRequestIntent()
            self.intent = temp_model.from_map(m.get('Intent'))

        if m.get('Output') is not None:
            temp_model = main_models.VideoGenerationRequestOutput()
            self.output = temp_model.from_map(m.get('Output'))

        return self

class VideoGenerationRequestOutput(DaraModel):
    def __init__(
        self,
        duration: int = None,
        quality: str = None,
        ratio: str = None,
    ):
        # The duration varies by Intent.Goal: auto_video supports 5 to 15 seconds, and scripted_video supports 5 to 30 seconds. In camera_motion mode, the effects of other durations cannot be guaranteed, so the video duration is not adjusted according to the user input. The default duration of 5 seconds per route is used, and no error is reported. When a single route is selected through Input.OrbitProfile, one 5-second video is generated. If this parameter is not passed, two 5-second videos are generated, totaling 10 seconds, and they are not spliced into one video.
        # 
        # This parameter is required.
        self.duration = duration
        # The output resolution.
        # 
        # This parameter is required.
        self.quality = quality
        # The aspect ratio varies by Intent.Goal: auto_video and scripted_video only support 9:16. camera_motion does not use this field to specify the aspect ratio. The output ratio follows the main image of the person, and no error is reported if the requested ratio differs from the recommended ratio. We recommend that you upload a 3:4 main image of the person. Other ratios such as 9:16 cannot guarantee the effect and are not recommended for now.
        self.ratio = ratio

    def validate(self):
        pass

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Quality') is not None:
            self.quality = m.get('Quality')

        if m.get('Ratio') is not None:
            self.ratio = m.get('Ratio')

        return self

class VideoGenerationRequestIntent(DaraModel):
    def __init__(
        self,
        channel: str = None,
        goal: str = None,
        script: str = None,
    ):
        # The delivery channel.
        self.channel = channel
        # The business goal. Valid values:
        # - camera_motion: The 360° display mode, which supports model spin and camera orbit. You can use Input.OrbitProfile to select the generation method.
        # - scripted_video: The scripted mode. You must provide a script that matches the product, and the system generates the video according to the script. **Non-apparel products must currently use this mode and fill in Script**.
        # - auto_video: The automatic script mode. Currently, only apparel products are supported. You do not need to provide a script. The system automatically plans the script and generates the video. **This mode is not currently supported for non-apparel products. Use scripted_video and provide a script**.
        self.goal = goal
        # The script or prompt.
        self.script = script

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['Channel'] = self.channel

        if self.goal is not None:
            result['Goal'] = self.goal

        if self.script is not None:
            result['Script'] = self.script

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Channel') is not None:
            self.channel = m.get('Channel')

        if m.get('Goal') is not None:
            self.goal = m.get('Goal')

        if m.get('Script') is not None:
            self.script = m.get('Script')

        return self

class VideoGenerationRequestInput(DaraModel):
    def __init__(
        self,
        asset_bindings: List[main_models.VideoGenerationRequestInputAssetBindings] = None,
        extra: Dict[str, Any] = None,
        images: List[str] = None,
        orbit_profile: str = None,
        title: str = None,
    ):
        # The asset binding list.
        self.asset_bindings = asset_bindings
        # The extended information.
        self.extra = extra
        # The list of product image URLs (1 to 8 images). The URLs must be accessible over the Internet.
        # 
        # This parameter is required.
        self.images = images
        # Optional only when Intent.Goal is set to camera_motion. Valid values:
        # - model-spin: The model spins.
        # - camera-orbit: The camera orbits 360°.
        # If this parameter is not passed, two videos are generated simultaneously: one for model spin and one for camera orbit, with each video lasting 5 seconds.
        self.orbit_profile = orbit_profile
        # The product title. A maximum of the first 60 characters are captured.
        # 
        # This parameter is required.
        self.title = title

    def validate(self):
        if self.asset_bindings:
            for v1 in self.asset_bindings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AssetBindings'] = []
        if self.asset_bindings is not None:
            for k1 in self.asset_bindings:
                result['AssetBindings'].append(k1.to_map() if k1 else None)

        if self.extra is not None:
            result['Extra'] = self.extra

        if self.images is not None:
            result['Images'] = self.images

        if self.orbit_profile is not None:
            result['OrbitProfile'] = self.orbit_profile

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.asset_bindings = []
        if m.get('AssetBindings') is not None:
            for k1 in m.get('AssetBindings'):
                temp_model = main_models.VideoGenerationRequestInputAssetBindings()
                self.asset_bindings.append(temp_model.from_map(k1))

        if m.get('Extra') is not None:
            self.extra = m.get('Extra')

        if m.get('Images') is not None:
            self.images = m.get('Images')

        if m.get('OrbitProfile') is not None:
            self.orbit_profile = m.get('OrbitProfile')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class VideoGenerationRequestInputAssetBindings(DaraModel):
    def __init__(
        self,
        asset_index: int = None,
        description: str = None,
        slot: str = None,
    ):
        # The asset index, such as 0, 1, 2, or 3. The value must be consistent with the index of the image URL.
        self.asset_index = asset_index
        # The description of the image. Examples:   
        # 1. Description for look_reference: front full-body outfit reference image of the person.   
        # 2. Description for scene_reference: specified apparel display scene.   
        # 3. Description for garment_reference:   
        # - Front of the top.   
        # - Back of the bottom.   
        # - Side of the shoes.
        self.description = description
        # The asset usage. Valid values:
        # - look_reference: Corresponds to the full outfit effect image of the person wearing the clothes (overall vision).
        # - scene_reference: Corresponds to the scene reference image (usually the cover main image).
        # - garment_reference: Corresponds to all product detail images, including partial close-ups such as the front, back, and side of clothes, shoes, and skirts.
        self.slot = slot

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_index is not None:
            result['AssetIndex'] = self.asset_index

        if self.description is not None:
            result['Description'] = self.description

        if self.slot is not None:
            result['Slot'] = self.slot

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetIndex') is not None:
            self.asset_index = m.get('AssetIndex')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Slot') is not None:
            self.slot = m.get('Slot')

        return self

