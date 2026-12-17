# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryIProductionJobResponseBody(DaraModel):
    def __init__(
        self,
        function_name: str = None,
        input: str = None,
        job_id: str = None,
        job_params: str = None,
        output: str = None,
        pipeline_id: str = None,
        request_id: str = None,
        result: str = None,
        state: str = None,
        user_data: str = None,
    ):
        # The algorithm name. Valid values:
        # 
        # - **VideoH2V**: intelligent landscape-to-portrait.
        # 
        # - **VideoDelogo**: video logo removal.
        # 
        # - **Cover**: intelligent cover.
        # 
        # - **VideoClip**: video synopsis.
        # 
        # - **ImageH2V**: landscape-to-portrait.
        # 
        # - **ImageDelogo**: image logo removal.
        # 
        # - **CaptionExtraction**: caption extraction.
        # 
        # - **VideoDetext**: video caption removal.
        # 
        # - **VideoGreenScreenMatting**: image matting.
        # 
        # - **MusicSegmentDetect**: chorus detection.
        # 
        # - **AudioMixing**: audio mixing.
        # 
        # - **AudioBeatDetection**: beat detection.
        # 
        # - **ImageCartoonize**: 3D style and face stylization. To use the face stylization feature, contact the DingTalk account yuanzhigao1209.
        # 
        # - **AudioQualityAssessment**: audio quality assessment.
        # 
        #     > Audio quality assessment supports 16-bit quantized WAV audio files with mono or stereo channels and a sampling rate range of 8000 to 48000 Hz.
        self.function_name = function_name
        # The OSS bucket of the input file.
        self.input = input
        # The job ID.
        self.job_id = job_id
        # The algorithm job parameters.
        self.job_params = job_params
        # The OSS bucket of the output file.
        self.output = output
        # The MPS queue ID.
        self.pipeline_id = pipeline_id
        # The request ID.
        self.request_id = request_id
        # The detailed information about the job result. For more information, see [Supplementary description of intelligent production operation parameters](https://help.aliyun.com/document_detail/352026.html).
        self.result = result
        # The job status. Valid values:
        # 
        # - Queuing: The job is queued.
        # 
        # - Analysing: The job is being analyzed.
        # 
        # - Fail: The job failed.
        # 
        # - Success: The job succeeded.
        self.state = state
        # The user business data.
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

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.output is not None:
            result['Output'] = self.output

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result

        if self.state is not None:
            result['State'] = self.state

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

