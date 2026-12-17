# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitIProductionJobRequest(DaraModel):
    def __init__(
        self,
        function_name: str = None,
        input: str = None,
        job_params: str = None,
        model_id: str = None,
        notify_url: str = None,
        output: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        schedule_params: str = None,
        user_data: str = None,
    ):
        # The name of the algorithm. For the regions supported by each algorithm, see [Regions](https://help.aliyun.com/document_detail/43248.html). Valid values:
        # 
        # - **VideoH2V**: intelligent landscape-to-portrait for video
        # 
        # - **VideoDelogo**: video logo removal
        # 
        # - **Cover**: intelligent cover
        # 
        # - **VideoClip**: video synopsis
        # 
        # - **ImageH2V**: intelligent landscape-to-portrait for image
        # 
        # - **ImageDelogo**: image logo removal
        # 
        # - **CaptionExtraction**: caption extraction (the algorithm takes the URL of the video to be processed as input and outputs the extracted caption file)
        # 
        # - **VideoDetext**: video caption removal
        # 
        # - **VideoGreenScreenMatting**: image matting (the algorithm takes the URL of the video to be matted and the URL of the replacement background image as input, and outputs the composited video)
        # 
        # - **MusicSegmentDetect**: chorus detection (takes the URL of the audio or video to be processed as input, and outputs the start and end times of each detected chorus segment. If no chorus is detected, an empty result is returned)
        # 
        # - **AudioMixing**: audio mixing
        # 
        # - **AudioBeatDetection**: beat detection (takes the URL of the audio or video to be processed as input, and outputs the detected beat time list BeatList and downbeat time list DownBeatList)
        # 
        # - **ImageCartoonize**: 3D style and face stylization (to use the face stylization feature, contact the DingTalk account yuanzhigao1209)
        # 
        # - **AudioQualityAssessment**: audio quality assessment
        # - **FaceBeauty**: video face beautification
        # - **SpeechDenoise**: intelligent noise reduction
        #     
        #     > Audio quality assessment supports 16-bit quantized WAV audio files, mono or stereo channels, and sampling rates ranging from 8000 to 48000 Hz.
        # 
        # This parameter is required.
        self.function_name = function_name
        # The OSS Bucket of the input file. Currently, only OSS paths are supported, and the region of the OSS bucket must be the same as the region of the current MPS service. You can obtain the path from the **MPS console** > **Media Management** > **Media Library** or by selecting the corresponding bucket in the OSS console.
        # 
        # > Depending on the algorithm, Input may be required in certain scenarios. Specify this parameter based on your business requirements.
        self.input = input
        # The algorithm job parameters. This is a JSON object, and the content varies depending on the algorithm. For more information, see [Supplementary description of intelligent production operation parameters](https://help.aliyun.com/document_detail/352026.html).
        self.job_params = job_params
        # The algorithm model ID. If this parameter is left empty, the default model for the corresponding algorithm is used. In most cases, leave this parameter empty to use the default model.
        self.model_id = model_id
        # The callback URL. Currently, only MNS MSMQ are supported. You can view the MSMQ path in the **MNS console** > **Queue List** > **Details**.
        self.notify_url = notify_url
        # The OSS Bucket of the output file. Currently, only OSS paths are supported. You can obtain the path from the **MPS console** > **Media Management** > **Media Library** or by selecting the corresponding bucket in the OSS console. The region of the OSS bucket must be the same as the region of the current MPS service.
        # 
        # > The format is `oss://example-****.oss-cn-shanghai.aliyuncs.com/iproduction/{source}-{timestamp}-{sequenceId}.srt`, where `{source}`, `{timestamp}`, and `{sequenceId}` are placeholders that are populated with the input file name, UNIX timestamp, and sequence number, respectively. The placeholders are not mandatory. However, for algorithms that produce multiple outputs, such as intelligent cover, include the sequence number placeholder to ensure unique output file paths. The file extension is user-defined.
        self.output = output
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ID of the MPS queue. You can obtain the ID from the **MPS console** > **Global Settings** > **MPS Queue**. This parameter is used to determine the job callback queue and provide tenant isolation. If this parameter is not specified, the default MPS queue is used, which supports a maximum of 10 concurrent jobs and is not bound to message notifications.
        self.pipeline_id = pipeline_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The job scheduling parameters for configuring task scheduling. This parameter is optional. Leave it empty if not needed.
        self.schedule_params = schedule_params
        # The custom business data that is returned in the callback message to the callback URL. This parameter is optional. Leave it empty if not needed.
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

        if self.input is not None:
            result['Input'] = self.input

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.notify_url is not None:
            result['NotifyUrl'] = self.notify_url

        if self.output is not None:
            result['Output'] = self.output

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.schedule_params is not None:
            result['ScheduleParams'] = self.schedule_params

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('NotifyUrl') is not None:
            self.notify_url = m.get('NotifyUrl')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('ScheduleParams') is not None:
            self.schedule_params = m.get('ScheduleParams')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

