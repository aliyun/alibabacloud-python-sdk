# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SubmitIProductionJobRequest(DaraModel):
    def __init__(
        self,
        function_name: str = None,
        input: main_models.SubmitIProductionJobRequestInput = None,
        job_params: str = None,
        model_id: str = None,
        name: str = None,
        output: main_models.SubmitIProductionJobRequestOutput = None,
        schedule_config: main_models.SubmitIProductionJobRequestScheduleConfig = None,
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
        self.input = input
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
        self.output = output
        # The job scheduling configuration.
        self.schedule_config = schedule_config
        # The template ID.
        self.template_id = template_id
        # The custom user data. The data is returned as is when the result is obtained. The value can be up to 256 characters in length.
        self.user_data = user_data

    def validate(self):
        if self.input:
            self.input.validate()
        if self.output:
            self.output.validate()
        if self.schedule_config:
            self.schedule_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function_name is not None:
            result['FunctionName'] = self.function_name

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.output is not None:
            result['Output'] = self.output.to_map()

        if self.schedule_config is not None:
            result['ScheduleConfig'] = self.schedule_config.to_map()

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
            temp_model = main_models.SubmitIProductionJobRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            temp_model = main_models.SubmitIProductionJobRequestOutput()
            self.output = temp_model.from_map(m.get('Output'))

        if m.get('ScheduleConfig') is not None:
            temp_model = main_models.SubmitIProductionJobRequestScheduleConfig()
            self.schedule_config = temp_model.from_map(m.get('ScheduleConfig'))

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class SubmitIProductionJobRequestScheduleConfig(DaraModel):
    def __init__(
        self,
        pipeline_id: str = None,
        priority: int = None,
    ):
        # The pipeline ID.
        self.pipeline_id = pipeline_id
        # The priority of the job. Valid values: 1 to 10. A smaller value indicates a higher priority.
        self.priority = priority

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.priority is not None:
            result['Priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class SubmitIProductionJobRequestOutput(DaraModel):
    def __init__(
        self,
        biz: str = None,
        media: str = None,
        output_url: str = None,
        type: str = None,
    ):
        # The business to which the media asset belongs.
        self.biz = biz
        # This parameter is required.
        self.media = media
        # The OSS URL of the output file. This parameter is required when Type is set to Media. The bucket must be registered in IMS or ApsaraVideo VOD.
        self.output_url = output_url
        # The media type. Valid values:
        # 
        # - OSS: OSS path
        # 
        # - Media: media asset ID
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz is not None:
            result['Biz'] = self.biz

        if self.media is not None:
            result['Media'] = self.media

        if self.output_url is not None:
            result['OutputUrl'] = self.output_url

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Biz') is not None:
            self.biz = m.get('Biz')

        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('OutputUrl') is not None:
            self.output_url = m.get('OutputUrl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SubmitIProductionJobRequestInput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The input media. Both OSS URLs and media asset IDs are supported.
        # OSS URL rules (choose one of the following two formats):
        # 1. oss://bucket/object
        # 2. http(s)://bucket.oss-[regionId].aliyuncs.com/object
        # where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        # 
        # To use a media asset ID, you must first register the file as an Intelligent Media Services (IMS) media asset. You can upload media assets in the console or call the [RegisterMediaInfo](https://help.aliyun.com/document_detail/441152.html) operation to register a file in OSS as a media asset. The returned MediaId is the media asset ID. A media asset ID is only an identifier for the file. The file itself is still stored in OSS.
        # 
        # This parameter is required.
        self.media = media
        # The media type. Valid values:
        # 
        # - OSS: OSS path
        # 
        # - Media: media asset ID
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

