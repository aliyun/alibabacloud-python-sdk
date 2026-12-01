# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitSceneMediaSelectionJobRequest(DaraModel):
    def __init__(
        self,
        editing_config: str = None,
        input_config: str = None,
        job_type: str = None,
        output_config: str = None,
        user_data: str = None,
    ):
        # The editing configuration, which is the same as the EditingConfig parameter for the intelligent graphic matching and highlight mashup features of one-click video production.
        # - When JobType is set to Smart_Mix_Media_Select, see [Intelligent graphic matching parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Media_Select, see [Highlight mashup parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        self.editing_config = editing_config
        # The input configuration, which is the same as the InputConfig parameter for the intelligent graphic matching and highlight mashup features of one-click video production.
        # - When JobType is set to Smart_Mix_Media_Select, see [Intelligent graphic matching parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Media_Select, see [Highlight mashup parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        # 
        # This parameter is required.
        self.input_config = input_config
        # The task type. Valid values:
        # - Smart_Mix_Media_Select: intelligent matching material selection.
        # - Screen_Media_Highlights_Media_Select: highlight mashup material selection.
        # 
        # Differences between the two scenarios:
        # - Intelligent matching: You input voiceover scripts along with video and image materials. The system selects the most matching video and image materials based on the voiceover script content and returns the matching results. This scenario includes two sub-scenarios: general edition and film and television highlight edition. The general edition is suitable for daily general-purpose materials such as lifestyle, travel, and marketing. The film and television highlight edition is more suitable for plot-driven materials such as TV series and movies.
        # - Highlight mashup: You input video materials (typically multi-episode short dramas). The system automatically selects appropriate highlight segments based on highlight definitions or storylines for subsequent mashup production.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The output configuration, which is the same as the OutputConfig parameter for the intelligent graphic matching and highlight mashup features of one-click video production.
        # - When JobType is set to Smart_Mix_Media_Select, see [Intelligent graphic matching parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Media_Select, see [Highlight mashup parameter settings](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        # 
        # This parameter is required.
        self.output_config = output_config
        # The user business and callback configurations. For more information about the structure, see [UserData configuration](~~357745#section-urj-v3f-0s1~~).
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.editing_config is not None:
            result['EditingConfig'] = self.editing_config

        if self.input_config is not None:
            result['InputConfig'] = self.input_config

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.output_config is not None:
            result['OutputConfig'] = self.output_config

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EditingConfig') is not None:
            self.editing_config = m.get('EditingConfig')

        if m.get('InputConfig') is not None:
            self.input_config = m.get('InputConfig')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('OutputConfig') is not None:
            self.output_config = m.get('OutputConfig')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

