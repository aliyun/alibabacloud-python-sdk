# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class ListAiGenerationWithSuperResolutionJobResponseBody(DaraModel):
    def __init__(
        self,
        jobs: List[main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobs] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total: int = None,
    ):
        # The tasks on the current page, sorted in descending order by creation time. An empty array is returned if no matching records are found.
        # 
        # This parameter is required.
        self.jobs = jobs
        # The current page number.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The maximum number of tasks returned per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The unique identifier of the request.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. Check the task status for the execution result of the task.
        # 
        # This parameter is required.
        self.success = success
        # The total number of tasks that match the filter conditions.
        # 
        # This parameter is required.
        self.total = total

    def validate(self):
        if self.jobs:
            for v1 in self.jobs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Jobs'] = []
        if self.jobs is not None:
            for k1 in self.jobs:
                result['Jobs'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.jobs = []
        if m.get('Jobs') is not None:
            for k1 in m.get('Jobs'):
                temp_model = main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobs()
                self.jobs.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListAiGenerationWithSuperResolutionJobResponseBodyJobs(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        duration: int = None,
        error_message: str = None,
        gmt_create_time: str = None,
        input_assets: List[main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsInputAssets] = None,
        job_id: str = None,
        job_params: main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsJobParams = None,
        job_type: str = None,
        model: str = None,
        outputs: List[main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsOutputs] = None,
        prompt: str = None,
        resolution: str = None,
        status: str = None,
        super_resolution: main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsSuperResolution = None,
    ):
        # The aspect ratio setting of the original video.
        # 
        # This parameter is required.
        self.aspect_ratio = aspect_ratio
        # The duration of the original video, in seconds.
        # 
        # This parameter is required.
        self.duration = duration
        # The English error message returned when the task fails.
        self.error_message = error_message
        # The time when the task was created, in ISO 8601 format with a time zone.
        # 
        # This parameter is required.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_create_time = gmt_create_time
        # The assets used for this generation. An empty array is returned for text-to-video.
        # 
        # This parameter is required.
        self.input_assets = input_assets
        # The ID of the task returned when the task is submitted.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The model parameters used for this generation.
        # 
        # This parameter is required.
        self.job_params = job_params
        # The actual generation method.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The model used to generate the original video.
        # 
        # This parameter is required.
        self.model = model
        # The list of final videos. It contains one video when the task status is Finished and an empty array in other states.
        # 
        # This parameter is required.
        self.outputs = outputs
        # The task prompt.
        # 
        # This parameter is required.
        self.prompt = prompt
        # The resolution of the original video.
        # 
        # This parameter is required.
        self.resolution = resolution
        # The task status. Created indicates that the task is created. Executing indicates that the task is being processed. Finished indicates that the task is completed. Failed indicates that the task has failed.
        # 
        # This parameter is required.
        self.status = status
        # The actual configuration used for this super-resolution.
        # 
        # This parameter is required.
        self.super_resolution = super_resolution

    def validate(self):
        if self.input_assets:
            for v1 in self.input_assets:
                 if v1:
                    v1.validate()
        if self.job_params:
            self.job_params.validate()
        if self.outputs:
            for v1 in self.outputs:
                 if v1:
                    v1.validate()
        if self.super_resolution:
            self.super_resolution.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aspect_ratio is not None:
            result['AspectRatio'] = self.aspect_ratio

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        result['InputAssets'] = []
        if self.input_assets is not None:
            for k1 in self.input_assets:
                result['InputAssets'].append(k1.to_map() if k1 else None)

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_params is not None:
            result['JobParams'] = self.job_params.to_map()

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.model is not None:
            result['Model'] = self.model

        result['Outputs'] = []
        if self.outputs is not None:
            for k1 in self.outputs:
                result['Outputs'].append(k1.to_map() if k1 else None)

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.status is not None:
            result['Status'] = self.status

        if self.super_resolution is not None:
            result['SuperResolution'] = self.super_resolution.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        self.input_assets = []
        if m.get('InputAssets') is not None:
            for k1 in m.get('InputAssets'):
                temp_model = main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsInputAssets()
                self.input_assets.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobParams') is not None:
            temp_model = main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsJobParams()
            self.job_params = temp_model.from_map(m.get('JobParams'))

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        self.outputs = []
        if m.get('Outputs') is not None:
            for k1 in m.get('Outputs'):
                temp_model = main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsOutputs()
                self.outputs.append(temp_model.from_map(k1))

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SuperResolution') is not None:
            temp_model = main_models.ListAiGenerationWithSuperResolutionJobResponseBodyJobsSuperResolution()
            self.super_resolution = temp_model.from_map(m.get('SuperResolution'))

        return self

class ListAiGenerationWithSuperResolutionJobResponseBodyJobsSuperResolution(DaraModel):
    def __init__(
        self,
        algo_type: str = None,
        strength: str = None,
        target_resolution: int = None,
    ):
        # The effective super-resolution algorithm.
        # 
        # This parameter is required.
        self.algo_type = algo_type
        # The enhancement strength. This parameter has a value only for the pro algorithm.
        self.strength = strength
        # The target number of pixels for the short side of the final video.
        # 
        # This parameter is required.
        self.target_resolution = target_resolution

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algo_type is not None:
            result['AlgoType'] = self.algo_type

        if self.strength is not None:
            result['Strength'] = self.strength

        if self.target_resolution is not None:
            result['TargetResolution'] = self.target_resolution

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgoType') is not None:
            self.algo_type = m.get('AlgoType')

        if m.get('Strength') is not None:
            self.strength = m.get('Strength')

        if m.get('TargetResolution') is not None:
            self.target_resolution = m.get('TargetResolution')

        return self

class ListAiGenerationWithSuperResolutionJobResponseBodyJobsOutputs(DaraModel):
    def __init__(
        self,
        media_id: str = None,
        media_url: str = None,
    ):
        # The media asset ID of the video after super-resolution.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The temporary playback or download URL of the final video. This field can be null if the URL is temporarily unavailable.
        self.media_url = media_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_url is not None:
            result['MediaUrl'] = self.media_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaUrl') is not None:
            self.media_url = m.get('MediaUrl')

        return self

class ListAiGenerationWithSuperResolutionJobResponseBodyJobsJobParams(DaraModel):
    def __init__(
        self,
        enable_audio: bool = None,
        prompt_extend: bool = None,
        seed: int = None,
        watermark: bool = None,
    ):
        # Specifies whether to generate audio.
        self.enable_audio = enable_audio
        # Specifies whether to automatically expand the prompt. This parameter applies only to the Wan 3.0 series.
        self.prompt_extend = prompt_extend
        # The random seed. This parameter applies only to the Wan 3.0 series.
        self.seed = seed
        # Specifies whether to enable the model watermark when generating the original video.
        self.watermark = watermark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_audio is not None:
            result['EnableAudio'] = self.enable_audio

        if self.prompt_extend is not None:
            result['PromptExtend'] = self.prompt_extend

        if self.seed is not None:
            result['Seed'] = self.seed

        if self.watermark is not None:
            result['Watermark'] = self.watermark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableAudio') is not None:
            self.enable_audio = m.get('EnableAudio')

        if m.get('PromptExtend') is not None:
            self.prompt_extend = m.get('PromptExtend')

        if m.get('Seed') is not None:
            self.seed = m.get('Seed')

        if m.get('Watermark') is not None:
            self.watermark = m.get('Watermark')

        return self

class ListAiGenerationWithSuperResolutionJobResponseBodyJobsInputAssets(DaraModel):
    def __init__(
        self,
        index: int = None,
        media_id: str = None,
        slot: str = None,
        upload_record_id: str = None,
    ):
        # The asset index. Indexes under the same purpose are unique.
        # 
        # This parameter is required.
        self.index = index
        # The ID of the asset used to generate the original video.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The purpose of this asset in the video generation process.
        # 
        # This parameter is required.
        self.slot = slot
        # The ID of the upload record provided when the task is submitted.
        self.upload_record_id = upload_record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index is not None:
            result['Index'] = self.index

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.slot is not None:
            result['Slot'] = self.slot

        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Index') is not None:
            self.index = m.get('Index')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Slot') is not None:
            self.slot = m.get('Slot')

        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

