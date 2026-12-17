# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_mts20140618 import models as main_models
from darabonba.model import DaraModel

class QueryMediaCensorJobDetailResponseBody(DaraModel):
    def __init__(
        self,
        media_censor_job_detail: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetail = None,
        request_id: str = None,
    ):
        # The list of content moderation job results.
        self.media_censor_job_detail = media_censor_job_detail
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.media_censor_job_detail:
            self.media_censor_job_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_censor_job_detail is not None:
            result['MediaCensorJobDetail'] = self.media_censor_job_detail.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaCensorJobDetail') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetail()
            self.media_censor_job_detail = temp_model.from_map(m.get('MediaCensorJobDetail'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetail(DaraModel):
    def __init__(
        self,
        audio_censor_result: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResult = None,
        barrage_censor_result: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailBarrageCensorResult = None,
        code: str = None,
        cover_image_censor_results: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResults = None,
        creation_time: str = None,
        desc_censor_result: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailDescCensorResult = None,
        finish_time: str = None,
        input: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailInput = None,
        job_id: str = None,
        message: str = None,
        pipeline_id: str = None,
        state: str = None,
        suggestion: str = None,
        title_censor_result: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailTitleCensorResult = None,
        user_data: str = None,
        vensor_censor_result: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResult = None,
        video_censor_config: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfig = None,
    ):
        # The audio moderation result.
        self.audio_censor_result = audio_censor_result
        # The live comment moderation result.
        self.barrage_censor_result = barrage_censor_result
        # The error code returned when the job fails. This parameter is not returned when the job is successful.
        self.code = code
        self.cover_image_censor_results = cover_image_censor_results
        # The creation time. The time is displayed in UTC and follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format.
        self.creation_time = creation_time
        # The description moderation result.
        self.desc_censor_result = desc_censor_result
        # The completion time in the YYYY-MM-DD format.
        self.finish_time = finish_time
        # The job input.
        self.input = input
        # The ID of the content moderation job.
        self.job_id = job_id
        # The error message returned when the job fails. This parameter is not returned when the job is successful.
        self.message = message
        # The ID of the MPS queue.
        self.pipeline_id = pipeline_id
        # The job status.
        self.state = state
        # The overall moderation result of the job. Valid values:
        # 
        # - **pass**: The content passes the moderation.
        # - **review**: The content requires manual review.
        # - **block**: The content is blocked.
        # 
        # If the moderation result of any category is review, the overall result is review. If the moderation result of any category is block, the overall result is block.
        self.suggestion = suggestion
        # The title moderation result.
        self.title_censor_result = title_censor_result
        # The custom user data.
        self.user_data = user_data
        # The video moderation result.
        self.vensor_censor_result = vensor_censor_result
        # The video moderation configuration.
        self.video_censor_config = video_censor_config

    def validate(self):
        if self.audio_censor_result:
            self.audio_censor_result.validate()
        if self.barrage_censor_result:
            self.barrage_censor_result.validate()
        if self.cover_image_censor_results:
            self.cover_image_censor_results.validate()
        if self.desc_censor_result:
            self.desc_censor_result.validate()
        if self.input:
            self.input.validate()
        if self.title_censor_result:
            self.title_censor_result.validate()
        if self.vensor_censor_result:
            self.vensor_censor_result.validate()
        if self.video_censor_config:
            self.video_censor_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_censor_result is not None:
            result['AudioCensorResult'] = self.audio_censor_result.to_map()

        if self.barrage_censor_result is not None:
            result['BarrageCensorResult'] = self.barrage_censor_result.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.cover_image_censor_results is not None:
            result['CoverImageCensorResults'] = self.cover_image_censor_results.to_map()

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.desc_censor_result is not None:
            result['DescCensorResult'] = self.desc_censor_result.to_map()

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.message is not None:
            result['Message'] = self.message

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.state is not None:
            result['State'] = self.state

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        if self.title_censor_result is not None:
            result['TitleCensorResult'] = self.title_censor_result.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.vensor_censor_result is not None:
            result['VensorCensorResult'] = self.vensor_censor_result.to_map()

        if self.video_censor_config is not None:
            result['VideoCensorConfig'] = self.video_censor_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioCensorResult') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResult()
            self.audio_censor_result = temp_model.from_map(m.get('AudioCensorResult'))

        if m.get('BarrageCensorResult') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailBarrageCensorResult()
            self.barrage_censor_result = temp_model.from_map(m.get('BarrageCensorResult'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CoverImageCensorResults') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResults()
            self.cover_image_censor_results = temp_model.from_map(m.get('CoverImageCensorResults'))

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('DescCensorResult') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailDescCensorResult()
            self.desc_censor_result = temp_model.from_map(m.get('DescCensorResult'))

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('Input') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        if m.get('TitleCensorResult') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailTitleCensorResult()
            self.title_censor_result = temp_model.from_map(m.get('TitleCensorResult'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VensorCensorResult') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResult()
            self.vensor_censor_result = temp_model.from_map(m.get('VensorCensorResult'))

        if m.get('VideoCensorConfig') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfig()
            self.video_censor_config = temp_model.from_map(m.get('VideoCensorConfig'))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfig(DaraModel):
    def __init__(
        self,
        biz_type: str = None,
        output_file: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfigOutputFile = None,
        video_censor: str = None,
    ):
        # The custom business type. Default value: common.
        self.biz_type = biz_type
        # The storage path of the video snapshot results.
        self.output_file = output_file
        # Specifies whether to moderate the video content. Default value: **true**. Valid values:
        # 
        # - **true**: Moderate the video content.
        # - **false**: Do not moderate the video content.
        self.video_censor = video_censor

    def validate(self):
        if self.output_file:
            self.output_file.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.output_file is not None:
            result['OutputFile'] = self.output_file.to_map()

        if self.video_censor is not None:
            result['VideoCensor'] = self.video_censor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('OutputFile') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfigOutputFile()
            self.output_file = temp_model.from_map(m.get('OutputFile'))

        if m.get('VideoCensor') is not None:
            self.video_censor = m.get('VideoCensor')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVideoCensorConfigOutputFile(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        location: str = None,
        object: str = None,
    ):
        # The OSS bucket where the snapshot output file is stored.
        self.bucket = bucket
        # The OSS location of the data center where the snapshot output OSS bucket resides.
        self.location = location
        # The OSS object of the snapshot output file.
        # 
        # > In the example, {Count} is a placeholder. The image objects are named in the format of `output00001-****.jpg`, `output00002-****.jpg`, and so on.
        self.object = object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.location is not None:
            result['Location'] = self.location

        if self.object is not None:
            result['Object'] = self.object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Object') is not None:
            self.object = m.get('Object')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResult(DaraModel):
    def __init__(
        self,
        censor_results: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResults = None,
        next_page_token: str = None,
        video_timelines: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelines = None,
    ):
        self.censor_results = censor_results
        # The token for the next page.
        self.next_page_token = next_page_token
        self.video_timelines = video_timelines

    def validate(self):
        if self.censor_results:
            self.censor_results.validate()
        if self.video_timelines:
            self.video_timelines.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.censor_results is not None:
            result['CensorResults'] = self.censor_results.to_map()

        if self.next_page_token is not None:
            result['NextPageToken'] = self.next_page_token

        if self.video_timelines is not None:
            result['VideoTimelines'] = self.video_timelines.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CensorResults') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResults()
            self.censor_results = temp_model.from_map(m.get('CensorResults'))

        if m.get('NextPageToken') is not None:
            self.next_page_token = m.get('NextPageToken')

        if m.get('VideoTimelines') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelines()
            self.video_timelines = temp_model.from_map(m.get('VideoTimelines'))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelines(DaraModel):
    def __init__(
        self,
        video_timeline: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimeline] = None,
    ):
        self.video_timeline = video_timeline

    def validate(self):
        if self.video_timeline:
            for v1 in self.video_timeline:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['VideoTimeline'] = []
        if self.video_timeline is not None:
            for k1 in self.video_timeline:
                result['VideoTimeline'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.video_timeline = []
        if m.get('VideoTimeline') is not None:
            for k1 in m.get('VideoTimeline'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimeline()
                self.video_timeline.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimeline(DaraModel):
    def __init__(
        self,
        censor_results: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResults = None,
        object: str = None,
        timestamp: str = None,
    ):
        self.censor_results = censor_results
        self.object = object
        self.timestamp = timestamp

    def validate(self):
        if self.censor_results:
            self.censor_results.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.censor_results is not None:
            result['CensorResults'] = self.censor_results.to_map()

        if self.object is not None:
            result['Object'] = self.object

        if self.timestamp is not None:
            result['Timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CensorResults') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResults()
            self.censor_results = temp_model.from_map(m.get('CensorResults'))

        if m.get('Object') is not None:
            self.object = m.get('Object')

        if m.get('Timestamp') is not None:
            self.timestamp = m.get('Timestamp')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResults(DaraModel):
    def __init__(
        self,
        censor_result: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResultsCensorResult] = None,
    ):
        self.censor_result = censor_result

    def validate(self):
        if self.censor_result:
            for v1 in self.censor_result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CensorResult'] = []
        if self.censor_result is not None:
            for k1 in self.censor_result:
                result['CensorResult'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.censor_result = []
        if m.get('CensorResult') is not None:
            for k1 in m.get('CensorResult'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResultsCensorResult()
                self.censor_result.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultVideoTimelinesVideoTimelineCensorResultsCensorResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        self.label = label
        self.rate = rate
        self.scene = scene
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResults(DaraModel):
    def __init__(
        self,
        censor_result: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResultsCensorResult] = None,
    ):
        self.censor_result = censor_result

    def validate(self):
        if self.censor_result:
            for v1 in self.censor_result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CensorResult'] = []
        if self.censor_result is not None:
            for k1 in self.censor_result:
                result['CensorResult'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.censor_result = []
        if m.get('CensorResult') is not None:
            for k1 in m.get('CensorResult'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResultsCensorResult()
                self.censor_result.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailVensorCensorResultCensorResultsCensorResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        self.label = label
        self.rate = rate
        self.scene = scene
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailTitleCensorResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        # The label of the moderation result. Valid values:
        # 
        # - **normal**: Normal.
        # - **spam**: Spam.
        # - **ad**: Advertisement.
        # - **politics**: Political content.
        # - **terrorism**: Terrorism.
        # - **abuse**: Abuse.
        # - **porn**: Pornography.
        # - **flood**: Flooding.
        # - **contraband**: Contraband.
        # - **meaningless**: Meaningless.
        # - **harmful**: Undesirable scene. This includes scenarios such as money worship, fan support, negative emotions, and negative inducement.
        self.label = label
        # The confidence score.
        self.rate = rate
        # The moderation scenario. Set the value to **antispam**, which indicates text anti-spam.
        self.scene = scene
        # The moderation suggestion. Valid values:
        # 
        # - **pass**: The content passes the moderation.
        # - **review**: The content requires manual review.
        # - **block**: The content is blocked.
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailInput(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        location: str = None,
        object: str = None,
    ):
        # The OSS bucket of the input file.
        self.bucket = bucket
        # The OSS location of the input file.
        self.location = location
        # The OSS object of the input file.
        self.object = object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.location is not None:
            result['Location'] = self.location

        if self.object is not None:
            result['Object'] = self.object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Object') is not None:
            self.object = m.get('Object')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailDescCensorResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        # The category of the moderation result. Valid values:
        # 
        # - **normal**: Normal.
        # - **spam**: Spam.
        # - **ad**: Advertisement.
        # - **politics**: Political content.
        # - **terrorism**: Terrorism.
        # - **abuse**: Abuse.
        # - **porn**: Pornography.
        # - **flood**: Flooding.
        # - **contraband**: Contraband.
        # - **meaningless**: Meaningless.
        # - **harmful**: Undesirable scene. This includes scenarios such as money worship, fan support, negative emotions, and negative inducement.
        self.label = label
        # The confidence score.
        self.rate = rate
        # The moderation scenario. Set the value to **antispam**, which indicates text anti-spam.
        self.scene = scene
        # The moderation suggestion. Valid values:
        # 
        # - **pass**: The content passes the moderation.
        # - **review**: The content requires manual review.
        # - **block**: The content is blocked.
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResults(DaraModel):
    def __init__(
        self,
        cover_image_censor_result: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResult] = None,
    ):
        self.cover_image_censor_result = cover_image_censor_result

    def validate(self):
        if self.cover_image_censor_result:
            for v1 in self.cover_image_censor_result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CoverImageCensorResult'] = []
        if self.cover_image_censor_result is not None:
            for k1 in self.cover_image_censor_result:
                result['CoverImageCensorResult'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cover_image_censor_result = []
        if m.get('CoverImageCensorResult') is not None:
            for k1 in m.get('CoverImageCensorResult'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResult()
                self.cover_image_censor_result.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResult(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        location: str = None,
        object: str = None,
        results: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResults = None,
    ):
        self.bucket = bucket
        self.location = location
        self.object = object
        self.results = results

    def validate(self):
        if self.results:
            self.results.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.location is not None:
            result['Location'] = self.location

        if self.object is not None:
            result['Object'] = self.object

        if self.results is not None:
            result['Results'] = self.results.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Object') is not None:
            self.object = m.get('Object')

        if m.get('Results') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResults()
            self.results = temp_model.from_map(m.get('Results'))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResults(DaraModel):
    def __init__(
        self,
        result: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResultsResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['Result'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('Result') is not None:
            for k1 in m.get('Result'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResultsResult()
                self.result.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailCoverImageCensorResultsCoverImageCensorResultResultsResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        self.label = label
        self.rate = rate
        self.scene = scene
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailBarrageCensorResult(DaraModel):
    def __init__(
        self,
        label: str = None,
        rate: str = None,
        scene: str = None,
        suggestion: str = None,
    ):
        # The category of the moderation result. Multiple categories are separated by commas (,). Valid values:
        # 
        # - **normal**: Normal.
        # - **spam**: Spam.
        # - **ad**: Advertisement.
        # - **politics**: Political content.
        # - **terrorism**: Terrorism.
        # - **abuse**: Abuse.
        # - **porn**: Pornography.
        # - **flood**: Flooding.
        # - **contraband**: Contraband.
        # - **meaningless**: Meaningless.
        # - **harmful**: Undesirable scene. This includes scenarios such as money worship, fan support, negative emotions, and negative inducement.
        self.label = label
        # The confidence score.
        self.rate = rate
        # The moderation scenario. Set the value to **antispam**, which indicates text anti-spam.
        self.scene = scene
        # The moderation suggestion. Valid values:
        # 
        # - **pass**: The content passes the moderation.
        # - **review**: The content requires manual review.
        # - **block**: The content is blocked.
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.rate is not None:
            result['Rate'] = self.rate

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Rate') is not None:
            self.rate = m.get('Rate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResult(DaraModel):
    def __init__(
        self,
        audio_detail_result_list: main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultList = None,
        label: str = None,
        suggestion: str = None,
    ):
        self.audio_detail_result_list = audio_detail_result_list
        # The category of the detection result. Valid values:
        # 
        # - **normal**: Normal text.
        # - **spam**: Spam.
        # - **ad**: Advertisement.
        # - **politics**: Political content.
        # - **terrorism**: Terrorism.
        # - **abuse**: Abuse.
        # - **porn**: Pornography.
        # - **flood**: Flooding.
        # - **contraband**: Contraband.
        # - **meaningless**: Meaningless.
        # - **harmful**: Undesirable scene. This includes scenarios such as money worship, fan support, negative emotions, and negative inducement.
        self.label = label
        # The moderation suggestion. Valid values:
        # 
        # - **pass**: The content passes the moderation.
        # - **review**: The content requires manual review.
        # - **block**: The content is blocked.
        self.suggestion = suggestion

    def validate(self):
        if self.audio_detail_result_list:
            self.audio_detail_result_list.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_detail_result_list is not None:
            result['AudioDetailResultList'] = self.audio_detail_result_list.to_map()

        if self.label is not None:
            result['Label'] = self.label

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioDetailResultList') is not None:
            temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultList()
            self.audio_detail_result_list = temp_model.from_map(m.get('AudioDetailResultList'))

        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultList(DaraModel):
    def __init__(
        self,
        audio_detail_result: List[main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultListAudioDetailResult] = None,
    ):
        self.audio_detail_result = audio_detail_result

    def validate(self):
        if self.audio_detail_result:
            for v1 in self.audio_detail_result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AudioDetailResult'] = []
        if self.audio_detail_result is not None:
            for k1 in self.audio_detail_result:
                result['AudioDetailResult'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.audio_detail_result = []
        if m.get('AudioDetailResult') is not None:
            for k1 in m.get('AudioDetailResult'):
                temp_model = main_models.QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultListAudioDetailResult()
                self.audio_detail_result.append(temp_model.from_map(k1))

        return self

class QueryMediaCensorJobDetailResponseBodyMediaCensorJobDetailAudioCensorResultAudioDetailResultListAudioDetailResult(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        label: str = None,
        start_time: int = None,
        text: str = None,
    ):
        self.end_time = end_time
        self.label = label
        self.start_time = start_time
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.label is not None:
            result['Label'] = self.label

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

