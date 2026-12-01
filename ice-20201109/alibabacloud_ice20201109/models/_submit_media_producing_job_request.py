# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitMediaProducingJobRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        clips_param: str = None,
        editing_produce_config: str = None,
        media_metadata: str = None,
        output_media_config: str = None,
        output_media_target: str = None,
        project_id: str = None,
        project_metadata: str = None,
        source: str = None,
        template_id: str = None,
        timeline: str = None,
        user_data: str = None,
    ):
        # Ensures the idempotence of the request. You can generate a parameter value from your client to ensure that the parameter value is unique across different requests. ClientToken only supports ASCII characters and cannot exceed 64 characters.
        self.client_token = client_token
        # The material parameters corresponding to the template, in JSON format. When TemplateId is not empty, ClipsParam cannot be empty. For the specific format, see [Create and use common templates](https://help.aliyun.com/document_detail/445399.html) and [Create and use advanced templates](https://help.aliyun.com/document_detail/445389.html).
        self.clips_param = clips_param
        # The editing and producing parameters. For configuration details, see [EditingProduceConfig parameter details](~~357745#section-8a4-pb2-hkv~~).
        # > 
        # >If no cover image is configured in EditingProduceConfig, the first frame of the video is used as the cover by default.
        # 
        # - AutoRegisterInputVodMedia: specifies whether to automatically register the VOD media assets in your timeline to IMS. Default value: true.
        # 
        # - OutputWebmTransparentChannel: specifies whether to output the video with a transparent channel. Default value: false.
        # 
        # - CoverConfig: the custom cover image parameters.
        # - ...
        self.editing_produce_config = editing_produce_config
        # The metadata of the produced video, in JSON format. For the specific structure definition, see [MediaMetadata](~~357745#97ff26d0e3c28~~).
        self.media_metadata = media_metadata
        # The target configuration of the output product, in JSON format. You can set the URL of the output product in OSS or the storage location in the VOD bucket.
        # 
        # - When the output is to OSS, the MediaURL parameter of the output target is required.
        # - When the output is to VOD, the StorageLocation and FileName parameters are required.
        # 
        # [OutputMediaConfig parameter examples](~~357745#title-4j6-ve7-g31~~).
        # 
        # This parameter is required.
        self.output_media_config = output_media_config
        # The target type of the output product. Valid values:
        # 
        # - oss-object: an OSS object in an Alibaba Cloud OSS bucket.
        # 
        # - vod-media: a media asset in Alibaba Cloud VOD.
        # 
        # - S3: output based on the S3 protocol.
        self.output_media_target = output_media_target
        # The ID of the editing project. You can call the [CreateEditingProject](https://help.aliyun.com/document_detail/441137.html) operation to create an editing project and obtain the ProjectId parameter to submit an editing task.
        # >Notice: You must specify one of the ProjectId, Timeline, and TemplateId parameters, and leave the other two parameters empty.</notice>
        self.project_id = project_id
        # The metadata information of the editing project, in JSON format. For the specific structure definition, see [ProjectMetadata](~~357745#title-yvp-81k-wff~~).
        self.project_metadata = project_metadata
        # The source of the editing and producing request. Valid values:
        # 
        # - OpenAPI: direct API requests.
        # 
        # - AliyunConsole: requests from the Alibaba Cloud Management Console.
        # 
        # - WebSDK: requests from frontend pages integrated with WebSDK.
        self.source = source
        # The ID of the template. This parameter is used to quickly build a timeline with a low threshold. Video editing based on common templates and advanced templates is supported.
        # 
        # - When you use a template ID to submit a media editing and producing job, you must provide the ClipsParam parameter to flexibly adjust or replace materials in the template.
        # 
        # - You can invoke the [GetTemplate](https://help.aliyun.com/document_detail/441164.html) operation to obtain template information.
        # 
        # >Notice: You must specify one of the ProjectId, Timeline, and TemplateId parameters, and leave the other two parameters empty.
        self.template_id = template_id
        # The timeline of the cloud editing task. When you need to arrange materials and design special effects based on video ideas, you can manually construct the Timeline parameter.
        # 
        # - A timeline mainly includes three types of objects: tracks, materials, and effects. For more information, see [Timeline configurations](https://help.aliyun.com/document_detail/198823.html).
        # - For more timeline configuration examples, see [Best practices](https://help.aliyun.com/document_detail/2766669.html).
        # 
        # >Notice: You must specify one of the ProjectId, Timeline, and TemplateId parameters, and leave the other two parameters empty.</notice>
        self.timeline = timeline
        # The custom settings, in JSON format. The maximum length is 512 bytes. [Task completion callback configurations](https://help.aliyun.com/document_detail/451631.html) are supported. Parameters:
        # - NotifyAddress: the callback URL for task completion.
        # - RegisterMediaNotifyAddress: the callback URL for the completion of produced media asset analysis.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.clips_param is not None:
            result['ClipsParam'] = self.clips_param

        if self.editing_produce_config is not None:
            result['EditingProduceConfig'] = self.editing_produce_config

        if self.media_metadata is not None:
            result['MediaMetadata'] = self.media_metadata

        if self.output_media_config is not None:
            result['OutputMediaConfig'] = self.output_media_config

        if self.output_media_target is not None:
            result['OutputMediaTarget'] = self.output_media_target

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_metadata is not None:
            result['ProjectMetadata'] = self.project_metadata

        if self.source is not None:
            result['Source'] = self.source

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.timeline is not None:
            result['Timeline'] = self.timeline

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ClipsParam') is not None:
            self.clips_param = m.get('ClipsParam')

        if m.get('EditingProduceConfig') is not None:
            self.editing_produce_config = m.get('EditingProduceConfig')

        if m.get('MediaMetadata') is not None:
            self.media_metadata = m.get('MediaMetadata')

        if m.get('OutputMediaConfig') is not None:
            self.output_media_config = m.get('OutputMediaConfig')

        if m.get('OutputMediaTarget') is not None:
            self.output_media_target = m.get('OutputMediaTarget')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectMetadata') is not None:
            self.project_metadata = m.get('ProjectMetadata')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('Timeline') is not None:
            self.timeline = m.get('Timeline')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

