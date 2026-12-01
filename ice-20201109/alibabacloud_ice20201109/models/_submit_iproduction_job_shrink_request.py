# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitIProductionJobShrinkRequest(DaraModel):
    def __init__(
        self,
        function_name: str = None,
        input_shrink: str = None,
        job_params: str = None,
        model_id: str = None,
        name: str = None,
        output_shrink: str = None,
        schedule_config_shrink: str = None,
        template_id: str = None,
        user_data: str = None,
    ):
        # The name of the algorithm feature to be used. Valid values:
        # 
        # - **Cover**: intelligent cover
        # - **VideoClip**: video synopsis
        # - **VideoDelogo**: video icon removal
        # - **VideoDetext**: video subtitle removal
        # - **CaptionExtraction**: subtitle fetch
        # - **VideoGreenScreenMatting**: image matting
        # - **FaceBeauty**: video face beautification
        # - **VideoH2V**: video horizontal-to-vertical conversion
        # - **MusicSegmentDetect**: chorus detection
        # - **AudioBeatDetection**: audio beat detection
        # - **AudioQualityAssessment**: audio quality assessment
        # - **SpeechDenoise**: speech denoising
        # - **AudioMixing**: audio mixing
        # - **MusicDemix**: vocal and accompaniment separation
        # 
        # This parameter is required.
        self.function_name = function_name
        # The input media. OSS paths and media asset IDs are supported.
        # 
        # The file requirements for the Input parameter vary based on the algorithm feature. For more information, see the supplementary instructions below.
        # 
        # This parameter is required.
        self.input_shrink = input_shrink
        # The algorithm job parameters. The value is a JSON object. The parameters vary based on the algorithm. For more information, see the supplementary instructions.
        self.job_params = job_params
        # The algorithm model ID. If this parameter is left empty, the default model for the corresponding feature is selected. You can leave this parameter empty and use the default model.
        # 
        # Currently, the following algorithm features support non-default models:
        # * VideoDetext
        #   * ModelId = algo-video-detext-new: a subtitle removal algorithm with better effects. It is slower and more expensive than the default algorithm.
        self.model_id = model_id
        # The name of the job. The name can be up to 100 characters in length.
        self.name = name
        # The output media. OSS paths and media asset IDs are supported.
        # 
        # The output files for the Output parameter vary based on the algorithm feature. For more information, see the supplementary instructions below.
        # 
        # This parameter is required.
        self.output_shrink = output_shrink
        # The job scheduling configuration.
        self.schedule_config_shrink = schedule_config_shrink
        # The template ID.
        self.template_id = template_id
        # The custom user data. The data is returned as is when the result is obtained. The value can be up to 256 characters in length.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function_name is not None:
            result['FunctionName'] = self.function_name

        if self.input_shrink is not None:
            result['Input'] = self.input_shrink

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.output_shrink is not None:
            result['Output'] = self.output_shrink

        if self.schedule_config_shrink is not None:
            result['ScheduleConfig'] = self.schedule_config_shrink

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')

        if m.get('Input') is not None:
            self.input_shrink = m.get('Input')

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            self.output_shrink = m.get('Output')

        if m.get('ScheduleConfig') is not None:
            self.schedule_config_shrink = m.get('ScheduleConfig')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

