# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class CreateMediaConvertTaskRequest(DaraModel):
    def __init__(
        self,
        alignment_index: int = None,
        credential_config: main_models.CredentialConfig = None,
        notification: main_models.Notification = None,
        project_name: str = None,
        sources: List[main_models.CreateMediaConvertTaskRequestSources] = None,
        tags: Dict[str, Any] = None,
        target_groups: List[main_models.CreateMediaConvertTaskRequestTargetGroups] = None,
        targets: List[main_models.CreateMediaConvertTaskRequestTargets] = None,
        user_data: str = None,
    ):
        # The index of the primary media file in the concatenation list during media concatenation. The primary media file provides the default transcoding parameters such as resolution and frame rate in Video and Audio. Default value: 0, which aligns with the first media file in the concatenation list.
        self.alignment_index = alignment_index
        # **Leave this parameter empty unless otherwise required.**
        # 
        # The chained authorization configurations. For more information, see [Use chained authorization to access resources of other entities](https://help.aliyun.com/document_detail/465340.html).
        self.credential_config = credential_config
        # The message notification configurations. For more information, click Notification. For the format of asynchronous notification messages, see [Asynchronous notification message format](https://help.aliyun.com/document_detail/2743997.html).
        self.notification = notification
        # The name of the project. For more information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name
        # The list of media files. If the list contains more than one element, the concatenation feature is enabled. The concatenation order is the same as the order of the input video file URIs.
        # 
        # This parameter is required.
        self.sources = sources
        # The custom tags used to search and filter asynchronous tasks.
        self.tags = tags
        # The list of media packaging tasks. Input media files are converted and packaged into HLS outputs. Each TargetGroup corresponds to an HLS Master Playlist. Multiple tasks can be configured.
        self.target_groups = target_groups
        # The list of media processing tasks. Multiple tasks can be configured.
        self.targets = targets
        # The custom user information. This information is returned in asynchronous message notifications to help you associate and process message notifications in your system. Maximum length: 2048 bytes.
        self.user_data = user_data

    def validate(self):
        if self.credential_config:
            self.credential_config.validate()
        if self.notification:
            self.notification.validate()
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()
        if self.target_groups:
            for v1 in self.target_groups:
                 if v1:
                    v1.validate()
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alignment_index is not None:
            result['AlignmentIndex'] = self.alignment_index

        if self.credential_config is not None:
            result['CredentialConfig'] = self.credential_config.to_map()

        if self.notification is not None:
            result['Notification'] = self.notification.to_map()

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        result['Sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['Sources'].append(k1.to_map() if k1 else None)

        if self.tags is not None:
            result['Tags'] = self.tags

        result['TargetGroups'] = []
        if self.target_groups is not None:
            for k1 in self.target_groups:
                result['TargetGroups'].append(k1.to_map() if k1 else None)

        result['Targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['Targets'].append(k1.to_map() if k1 else None)

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlignmentIndex') is not None:
            self.alignment_index = m.get('AlignmentIndex')

        if m.get('CredentialConfig') is not None:
            temp_model = main_models.CredentialConfig()
            self.credential_config = temp_model.from_map(m.get('CredentialConfig'))

        if m.get('Notification') is not None:
            temp_model = main_models.Notification()
            self.notification = temp_model.from_map(m.get('Notification'))

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        self.sources = []
        if m.get('Sources') is not None:
            for k1 in m.get('Sources'):
                temp_model = main_models.CreateMediaConvertTaskRequestSources()
                self.sources.append(temp_model.from_map(k1))

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        self.target_groups = []
        if m.get('TargetGroups') is not None:
            for k1 in m.get('TargetGroups'):
                temp_model = main_models.CreateMediaConvertTaskRequestTargetGroups()
                self.target_groups.append(temp_model.from_map(k1))

        self.targets = []
        if m.get('Targets') is not None:
            for k1 in m.get('Targets'):
                temp_model = main_models.CreateMediaConvertTaskRequestTargets()
                self.targets.append(temp_model.from_map(k1))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class CreateMediaConvertTaskRequestTargets(DaraModel):
    def __init__(
        self,
        attached_picture: main_models.CreateMediaConvertTaskRequestTargetsAttachedPicture = None,
        audio: main_models.TargetAudio = None,
        container: str = None,
        data: main_models.CreateMediaConvertTaskRequestTargetsData = None,
        image: main_models.TargetImage = None,
        segment: main_models.CreateMediaConvertTaskRequestTargetsSegment = None,
        speed: float = None,
        strip_metadata: bool = None,
        subtitle: main_models.TargetSubtitle = None,
        uri: str = None,
        video: main_models.TargetVideo = None,
    ):
        # The cover image retention configurations. By default, cover images are not retained.
        # >Notice: Cover images can be retained only when Container is set to mp4 or mkv.
        self.attached_picture = attached_picture
        # The audio processing parameter settings.
        # >Notice: If Audio is empty, the first audio stream (if any) is directly copied to the output file.
        # </notice>
        self.audio = audio
        # The media container type. Valid values:
        # - Audio and video containers: mp4, mkv, mov, asf, avi, mxf, ts, and flv.
        # - Audio containers: mp3, aac, flac, oga, ac3, and opus.
        # >Notice: The Container and URI parameters must be set at the same time. If you only extract subtitles, extract frames, generate sprite images, or convert media to animated images, you must set both Container and URI to null. In this case, parameters such as Segment, Video, Audio, and Speed are invalid.
        # </notice>
        self.container = container
        # The data stream retention configurations. By default, data streams are not retained.
        # >Notice: Data streams can be retained only when Container is set to mp4.
        self.data = data
        # The parameter settings for frame capture, sprite snapshot capture, and animated image generation.
        self.image = image
        # The media segmentation settings. By default, segmentation is not performed.
        self.segment = segment
        # The media playback speed setting. Valid values: [0.5, 1.0]. Default value: 1.0.
        # > The ratio of the default playback speed of the transcoded media file to that of the source media file. This is not speed-adjusted transcoding.
        self.speed = speed
        # Specifies whether to remove metadata such as `title` and `album` from the media file. Default value: false.
        self.strip_metadata = strip_metadata
        # The subtitle processing parameter settings.
        # >Notice: If Subtitle is empty, the first subtitle stream (if any) is directly copied to the output file.
        # </notice>
        self.subtitle = subtitle
        # The OSS URL of the media transcoding output file.
        # 
        # The OSS URL format is `oss://${Bucket}/${Object}`, where `${Bucket}` is the name of the OSS bucket in the same region as the current project, and `${Object}` is the full path of the file including the file extension.
        # - If **URI** has file name extension, the OSS URL of the transcoded media file is the same as **URI**. If multiple output files are generated, they may overwrite each other.
        # - If **URI** does not have file name extension, the OSS URL of the transcoded media file is determined by the **URI**, **Container**, and **Segment** parameters. For example, if **URI** is `oss://examplebucket/outputVideo`:
        #    - If **Container** is `mp4` and **Segment** is empty, the OSS URL of the generated media file is `oss://examplebucket/outputVideo.mp4`.
        #    - If **Container** is `ts` and **Format** in **Segment** is `hls`, an m3u8 file with the OSS URL `oss://examplebucket/outputVideo.m3u8` and multiple ts files with the `oss://examplebucket/outputVideo` prefix are generated.
        self.uri = uri
        # The video processing parameter settings.
        # >Notice: If Video is empty, the first video stream (if any) is directly copied to the output file.
        # </notice>
        self.video = video

    def validate(self):
        if self.attached_picture:
            self.attached_picture.validate()
        if self.audio:
            self.audio.validate()
        if self.data:
            self.data.validate()
        if self.image:
            self.image.validate()
        if self.segment:
            self.segment.validate()
        if self.subtitle:
            self.subtitle.validate()
        if self.video:
            self.video.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attached_picture is not None:
            result['AttachedPicture'] = self.attached_picture.to_map()

        if self.audio is not None:
            result['Audio'] = self.audio.to_map()

        if self.container is not None:
            result['Container'] = self.container

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.image is not None:
            result['Image'] = self.image.to_map()

        if self.segment is not None:
            result['Segment'] = self.segment.to_map()

        if self.speed is not None:
            result['Speed'] = self.speed

        if self.strip_metadata is not None:
            result['StripMetadata'] = self.strip_metadata

        if self.subtitle is not None:
            result['Subtitle'] = self.subtitle.to_map()

        if self.uri is not None:
            result['URI'] = self.uri

        if self.video is not None:
            result['Video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachedPicture') is not None:
            temp_model = main_models.CreateMediaConvertTaskRequestTargetsAttachedPicture()
            self.attached_picture = temp_model.from_map(m.get('AttachedPicture'))

        if m.get('Audio') is not None:
            temp_model = main_models.TargetAudio()
            self.audio = temp_model.from_map(m.get('Audio'))

        if m.get('Container') is not None:
            self.container = m.get('Container')

        if m.get('Data') is not None:
            temp_model = main_models.CreateMediaConvertTaskRequestTargetsData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Image') is not None:
            temp_model = main_models.TargetImage()
            self.image = temp_model.from_map(m.get('Image'))

        if m.get('Segment') is not None:
            temp_model = main_models.CreateMediaConvertTaskRequestTargetsSegment()
            self.segment = temp_model.from_map(m.get('Segment'))

        if m.get('Speed') is not None:
            self.speed = m.get('Speed')

        if m.get('StripMetadata') is not None:
            self.strip_metadata = m.get('StripMetadata')

        if m.get('Subtitle') is not None:
            temp_model = main_models.TargetSubtitle()
            self.subtitle = temp_model.from_map(m.get('Subtitle'))

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        if m.get('Video') is not None:
            temp_model = main_models.TargetVideo()
            self.video = temp_model.from_map(m.get('Video'))

        return self

class CreateMediaConvertTaskRequestTargetsSegment(DaraModel):
    def __init__(
        self,
        duration: float = None,
        format: str = None,
        start_number: int = None,
    ):
        # The segment length, in seconds.
        self.duration = duration
        # The media segmentation format. Valid values:
        # - hls
        # - dash
        self.format = format
        # The start number. This parameter is supported only for hls. Default value: 0.
        self.start_number = start_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        if self.format is not None:
            result['Format'] = self.format

        if self.start_number is not None:
            result['StartNumber'] = self.start_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('StartNumber') is not None:
            self.start_number = m.get('StartNumber')

        return self

class CreateMediaConvertTaskRequestTargetsData(DaraModel):
    def __init__(
        self,
        stream: List[int] = None,
    ):
        # The list of index numbers of the source file data streams to be processed. A null value (default) indicates that no data streams are retained. An index number of -1 indicates that all data streams are retained.
        # 
        # - Example: [0,1] processes the data streams with index numbers 0 and 1; [1] processes the data stream with index number 1; [-1] processes all data streams.
        # 
        # > Only data streams with existing index numbers are processed. If the data stream corresponding to an index number does not exist, the index number is ignored.
        self.stream = stream

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.stream is not None:
            result['Stream'] = self.stream

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Stream') is not None:
            self.stream = m.get('Stream')

        return self

class CreateMediaConvertTaskRequestTargetsAttachedPicture(DaraModel):
    def __init__(
        self,
        stream: List[int] = None,
    ):
        # The list of index numbers of the source file cover images to be processed. A null value (default) indicates that no cover images are retained. An index number of -1 indicates that all cover images are retained. 
        # 
        # - Example: [0,1] processes the cover images with index numbers 0 and 1; [1] processes the cover image with index number 1; [-1] processes all cover images.
        # 
        # > Only cover images with existing index numbers are processed. If the cover image corresponding to an index number does not exist, the index number is ignored.
        self.stream = stream

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.stream is not None:
            result['Stream'] = self.stream

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Stream') is not None:
            self.stream = m.get('Stream')

        return self

class CreateMediaConvertTaskRequestTargetGroups(DaraModel):
    def __init__(
        self,
        targets: List[main_models.CreateMediaConvertTaskRequestTargetGroupsTargets] = None,
        uri: str = None,
    ):
        # The list of media packaging subtasks. Each Target corresponds to a variant stream (#EXT-X-STREAM-INF) in the HLS Master Playlist and generates the corresponding HLS Media Playlist.
        self.targets = targets
        # The OSS address of the HLS Master Playlist file output by the packaging task.
        self.uri = uri

    def validate(self):
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['Targets'].append(k1.to_map() if k1 else None)

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.targets = []
        if m.get('Targets') is not None:
            for k1 in m.get('Targets'):
                temp_model = main_models.CreateMediaConvertTaskRequestTargetGroupsTargets()
                self.targets.append(temp_model.from_map(k1))

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

class CreateMediaConvertTaskRequestTargetGroupsTargets(DaraModel):
    def __init__(
        self,
        audio: main_models.TargetAudio = None,
        container: str = None,
        segment: main_models.CreateMediaConvertTaskRequestTargetGroupsTargetsSegment = None,
        speed: float = None,
        strip_metadata: bool = None,
        subtitle: main_models.TargetSubtitle = None,
        uri: str = None,
        video: main_models.TargetVideo = None,
    ):
        # The audio processing parameter settings.
        # >Notice: If Audio is empty, the first audio stream (if any) is directly copied to the output file.
        # </notice>
        self.audio = audio
        # The packaging container type. Only mp4 and ts are supported.
        self.container = container
        # The media packaging configurations.
        self.segment = segment
        # The media playback speed setting. Valid values: [0.5, 1.0]. Default value: 1.0.
        # > The ratio of the default playback speed of the transcoded media file to that of the source media file. This is not speed-adjusted transcoding.
        self.speed = speed
        # Specifies whether to remove metadata. Default value: false.
        self.strip_metadata = strip_metadata
        # The subtitle processing parameter settings. 
        # >Notice: You must use the Subtitle.ExtractSubtitle parameter to package subtitle streams. The Subtitle.ExtractSubtitle.URI must be in the same directory as TargetGroups.URI or in its subdirectory. Subtitle.ExtractSubtitle.Format must be set to vtt. You only need to configure this in one Target to package all subtitle streams.
        self.subtitle = subtitle
        # The OSS address of the HLS Media Playlist file output by the packaging subtask.
        # >Notice: This URI must be in the same directory as or a subdirectory of TargetGroups.URI.
        self.uri = uri
        # The video processing parameter settings.
        # >Notice: If Video is empty, the first video stream (if any) is directly copied to the output file.
        # </notice>
        self.video = video

    def validate(self):
        if self.audio:
            self.audio.validate()
        if self.segment:
            self.segment.validate()
        if self.subtitle:
            self.subtitle.validate()
        if self.video:
            self.video.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio is not None:
            result['Audio'] = self.audio.to_map()

        if self.container is not None:
            result['Container'] = self.container

        if self.segment is not None:
            result['Segment'] = self.segment.to_map()

        if self.speed is not None:
            result['Speed'] = self.speed

        if self.strip_metadata is not None:
            result['StripMetadata'] = self.strip_metadata

        if self.subtitle is not None:
            result['Subtitle'] = self.subtitle.to_map()

        if self.uri is not None:
            result['URI'] = self.uri

        if self.video is not None:
            result['Video'] = self.video.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audio') is not None:
            temp_model = main_models.TargetAudio()
            self.audio = temp_model.from_map(m.get('Audio'))

        if m.get('Container') is not None:
            self.container = m.get('Container')

        if m.get('Segment') is not None:
            temp_model = main_models.CreateMediaConvertTaskRequestTargetGroupsTargetsSegment()
            self.segment = temp_model.from_map(m.get('Segment'))

        if m.get('Speed') is not None:
            self.speed = m.get('Speed')

        if m.get('StripMetadata') is not None:
            self.strip_metadata = m.get('StripMetadata')

        if m.get('Subtitle') is not None:
            temp_model = main_models.TargetSubtitle()
            self.subtitle = temp_model.from_map(m.get('Subtitle'))

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        if m.get('Video') is not None:
            temp_model = main_models.TargetVideo()
            self.video = temp_model.from_map(m.get('Video'))

        return self

class CreateMediaConvertTaskRequestTargetGroupsTargetsSegment(DaraModel):
    def __init__(
        self,
        duration: float = None,
        format: str = None,
        start_number: int = None,
    ):
        # The segment duration, in seconds.
        self.duration = duration
        # The media packaging format. Only hls is supported.
        self.format = format
        # The start number of segments. Default value: 0.
        self.start_number = start_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        if self.format is not None:
            result['Format'] = self.format

        if self.start_number is not None:
            result['StartNumber'] = self.start_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('StartNumber') is not None:
            self.start_number = m.get('StartNumber')

        return self

class CreateMediaConvertTaskRequestSources(DaraModel):
    def __init__(
        self,
        align_mode: str = None,
        attached: bool = None,
        disable_audio: bool = None,
        disable_video: bool = None,
        duration: float = None,
        start_time: float = None,
        subtitles: List[main_models.CreateMediaConvertTaskRequestSourcesSubtitles] = None,
        uri: str = None,
    ):
        # The alignment policy for adding audio and video streams. Valid values:
        # - false (default): No alignment.
        # - loop: Loops audio and video content for alignment.
        # - pad: Aligns video by padding silent frames and black frames.
        # > - This parameter is valid only when the Attached parameter is set to true.
        self.align_mode = align_mode
        # Specifies whether to add the current source media file as a synchronously played audio or video stream to the output media file. Default value: false.
        # 
        # > - The Attached parameter of the source pointed to by the AlignmentIndex parameter cannot be set to true.
        self.attached = attached
        # Specifies whether to disable the audio in the source media file. Valid values:
        # 
        # - true: Disabled.
        # - false (default): Not disabled.
        self.disable_audio = disable_audio
        # Specifies whether to disable the video in the source media file. Valid values:
        # 
        # - true: Disabled.
        # - false (default): Not disabled.
        self.disable_video = disable_video
        # The duration of media transcoding, in seconds. Default value: 0, which indicates transcoding until the end of the video.
        self.duration = duration
        # The start time of media transcoding, in seconds. Valid values:
        # - 0 (default): Transcoding starts from the beginning of the media.
        # - n (greater than 0): Transcoding starts n seconds after the beginning of the media.
        self.start_time = start_time
        # The list of subtitles to add. Default value: empty.
        self.subtitles = subtitles
        # The OSS URL format is `oss://${Bucket}/${Object}`, where `${Bucket}` is the name of the OSS bucket in the same area as the current project, and `${Object}` is the full path of the file including the file name extension.
        self.uri = uri

    def validate(self):
        if self.subtitles:
            for v1 in self.subtitles:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.align_mode is not None:
            result['AlignMode'] = self.align_mode

        if self.attached is not None:
            result['Attached'] = self.attached

        if self.disable_audio is not None:
            result['DisableAudio'] = self.disable_audio

        if self.disable_video is not None:
            result['DisableVideo'] = self.disable_video

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        result['Subtitles'] = []
        if self.subtitles is not None:
            for k1 in self.subtitles:
                result['Subtitles'].append(k1.to_map() if k1 else None)

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlignMode') is not None:
            self.align_mode = m.get('AlignMode')

        if m.get('Attached') is not None:
            self.attached = m.get('Attached')

        if m.get('DisableAudio') is not None:
            self.disable_audio = m.get('DisableAudio')

        if m.get('DisableVideo') is not None:
            self.disable_video = m.get('DisableVideo')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        self.subtitles = []
        if m.get('Subtitles') is not None:
            for k1 in m.get('Subtitles'):
                temp_model = main_models.CreateMediaConvertTaskRequestSourcesSubtitles()
                self.subtitles.append(temp_model.from_map(k1))

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

class CreateMediaConvertTaskRequestSourcesSubtitles(DaraModel):
    def __init__(
        self,
        language: str = None,
        time_offset: float = None,
        uri: str = None,
    ):
        # The subtitle language. The reference standard is ISO 639-2. Default value: empty.
        self.language = language
        # The subtitle delay time, in seconds. Default value: 0.
        self.time_offset = time_offset
        # The OSS URL format is `oss://${Bucket}/${Object}`, where `${Bucket}` is the name of the OSS bucket in the same area as the current project, and `${Object}` is the full path of the file including the file name extension.
        # Supported subtitle formats: srt, vtt, mov_text, ass, dvd_sub, and pgs.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.language is not None:
            result['Language'] = self.language

        if self.time_offset is not None:
            result['TimeOffset'] = self.time_offset

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('TimeOffset') is not None:
            self.time_offset = m.get('TimeOffset')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

