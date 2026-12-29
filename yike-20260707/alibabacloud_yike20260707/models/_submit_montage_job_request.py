# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitMontageJobRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        input: str = None,
        project_id: str = None,
    ):
        # Required. Pass a JSON string. To use the default configuration, specify `{}`.
        # 
        # - DurationTarget specifies the target duration in seconds. Valid values: 1.5 to 600. AspectRatio specifies the aspect ratio. Valid values: `9:16` (default), `16:9`, or `1:1`.
        # - Voiceover configures the voiceover settings. SubtitleEnabled specifies whether to enable voiceover subtitles. PreserveOriginalAudio specifies whether to preserve the original audio of the source materials. By default, voiceover is enabled, while automatic subtitles and original audio preservation are disabled.
        # - OutputMediaConfig specifies the width, height, and frame rate. AutoRepair configures the automatic repair settings.
        # - Shots, Supplement, and Assemble configure the storyboard, supplementary materials, and editing, respectively. To retrieve only the timeline, specify `{"Assemble":{"RenderEnabled":false}}`. For reference editing, use ReferenceEditing.
        # 
        # For the default values, conditions, and examples of each subfield, refer to the operation description.
        # 
        # This parameter is required.
        self.config = config
        # Required. A JSON string that contains at least `Media` and `Prompt`.
        # 
        # - `Media` is an array of 1 to 50 media assets. For each asset, specify `MediaId` or `MediaUrl`. You cannot specify both. If you specify a URL, you must set `Type` to `video` or `image`. You can use `Description` to describe the asset.
        # - `Prompt` specifies the editing requirements and must be 1 to 20,000 characters in length. You must specify this parameter even if a voiceover script is provided.
        # - `CreativeScript` specifies the voiceover script. If you specify this parameter, only one storyboard is generated.
        # - You can use `Products` to provide products and selling points, use `StructureDescription` to describe the narrative structure, and use `ReferenceMedia` to specify an independent reference video.
        # 
        # This parameter is required.
        self.input = input
        # Optional. The ID of an existing editing project. The ID must be 1 to 64 characters in length. You can omit this parameter for the first use. The system automatically creates a project and returns the ProjectId. To query the task progress, use the returned JobId.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.input is not None:
            result['Input'] = self.input

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

