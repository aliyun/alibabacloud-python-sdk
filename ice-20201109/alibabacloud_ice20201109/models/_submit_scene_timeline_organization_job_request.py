# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitSceneTimelineOrganizationJobRequest(DaraModel):
    def __init__(
        self,
        editing_config: str = None,
        input_config: str = None,
        job_type: str = None,
        media_select_result: str = None,
        output_config: str = None,
        user_data: str = None,
    ):
        # The editing configuration. This parameter is the same as the EditingConfig parameter for the one-click video generation intelligent graphic matching and high-energy mashup features.
        # - When JobType is set to Smart_Mix_Timeline_Organize, see [Parameter settings for intelligent graphic matching](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Timeline_Organize, see [Parameter settings for high-energy mashup](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        self.editing_config = editing_config
        # The input configuration. This parameter is the same as the InputConfig parameter for the one-click video generation intelligent graphic matching and high-energy mashup features.
        # - When JobType is set to Smart_Mix_Timeline_Organize, see [Parameter settings for intelligent graphic matching](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Timeline_Organize, see [Parameter settings for high-energy mashup](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        # 
        # This parameter is required.
        self.input_config = input_config
        # The task type. Valid values:
        # - Smart_Mix_Timeline_Organize: intelligent matching timeline orchestration.
        # - Screen_Media_Highlights_Timeline_Organize: high-energy mashup timeline orchestration.
        # 
        # Differences between the two scenarios:
        # - Intelligent matching: automatically organizes one or more timelines for final videos based on the material selection results of the intelligent matching scenario (the matching results of voiceover scripts and materials). This scenario is mostly applicable to batch marketing and general mashup scenarios.
        # - High-energy mashup: automatically organizes one or more timelines for final videos based on the material selection results of the high-energy mashup scenario (the selection results of high-energy clips). This scenario is mostly applicable to high-energy mashup scenarios for short dramas.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The material selection results. You can call SubmitSceneMediaSelectionJob to submit a material selection task and call GetBatchMediaProducingJob to obtain the selection results.
        # 
        # This parameter is required.
        self.media_select_result = media_select_result
        # The output configuration. This parameter is the same as the OutputConfig parameter for the one-click video generation intelligent graphic matching and high-energy mashup features.
        # - When JobType is set to Smart_Mix_Timeline_Organize, see [Parameter settings for intelligent graphic matching](https://www.alibabacloud.com/help/en/ims/use-cases/intelligent-graphic-matching-into-a-piece/).
        # - When JobType is set to Screen_Media_Highlights_Timeline_Organize, see [Parameter settings for high-energy mashup](https://www.alibabacloud.com/help/en/ims/use-cases/create-highlight-videos).
        # 
        # This parameter is required.
        self.output_config = output_config
        # The user business and callback configurations. For more information about the structure, see [UserData configuration instructions](~~357745#section-urj-v3f-0s1~~).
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

        if self.media_select_result is not None:
            result['MediaSelectResult'] = self.media_select_result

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

        if m.get('MediaSelectResult') is not None:
            self.media_select_result = m.get('MediaSelectResult')

        if m.get('OutputConfig') is not None:
            self.output_config = m.get('OutputConfig')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

