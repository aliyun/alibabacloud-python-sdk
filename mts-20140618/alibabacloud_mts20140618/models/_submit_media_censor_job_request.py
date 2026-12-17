# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitMediaCensorJobRequest(DaraModel):
    def __init__(
        self,
        barrages: str = None,
        cover_images: str = None,
        description: str = None,
        external_url: str = None,
        input: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        title: str = None,
        user_data: str = None,
        video_censor_config: str = None,
    ):
        # The string.
        self.barrages = barrages
        # The OSS files of cover images. You can obtain the files from **ApsaraVideo Media Processing console** > **Media Management** > **Media Library**. A maximum of five cover images are supported. This is a JSON array.
        # 
        # - Bucket: The name of the OSS bucket for the input file.
        # - Location: The OSS region, which must be the same as the region of the ApsaraVideo Media Processing service.
        # - Object: The OSS object to be moderated.
        # 
        #     > The Object value cannot start with a forward slash (/). Otherwise, the API call fails.
        self.cover_images = cover_images
        # The video description. The maximum length is 128 bytes.
        self.description = description
        # The URL of the video.
        self.external_url = external_url
        # The OSS address of the media file to be moderated. Video files and audio files are supported. You can obtain the address from **ApsaraVideo Media Processing console** > **Media Management** > **Media Library**. To moderate image files, use the `CoverImage` parameter. This is a JSON object. For more information, see [Input](https://help.aliyun.com/document_detail/29253.html).
        # 
        # - Bucket: The name of the OSS bucket for the input file.
        # - Location: The OSS region, which must be the same as the region of the ApsaraVideo Media Processing service.
        # - Object: The OSS object to be moderated.
        # 
        #     > The Object value cannot start with a forward slash (/). Otherwise, the API call fails.
        self.input = input
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The MPS queue ID, which is used to bindmessage notifications. You can obtain the ID from **ApsaraVideo Media Processing console** > **Global Settings** > **MPS Queue**. If you leave this parameter empty, the default MPS queue is used to run the task. The default MPS queue supports a concurrency of 10. To increase the concurrency, <props="china">[submit a ticket](https://selfservice.console.aliyun.com/ticket/category/mts/recommend/1186)<props="intl">[submit a ticket](https://workorder-intl.console.aliyun.com/?spm=5176.12246746.top-nav.ditem-sub.35da7bbcitpQnr#/ticket/createIndex).
        # > MPS queues can be created only in the backend. For related query and update operations, see [UpdatePipeline](https://help.aliyun.com/document_detail/188374.html).
        self.pipeline_id = pipeline_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The video title. The maximum length is 64 bytes.
        self.title = title
        # The custom user data. The maximum length is 128 bytes.
        self.user_data = user_data
        # The video moderation configuration and the OSS address for output snapshots. You can obtain the address from **ApsaraVideo Media Processing console** > **Media Management** > **Media Library**.
        # 
        # JSON object.
        # 
        # - OutputFile:
        #     - Bucket: The name of the OSS bucket for the output file.
        #     - Location: The OSS region, which must be the same as the region of the ApsaraVideo Media Processing service.
        #     - Object: The OSS object to be moderated. {Count} is the placeholder for the sequence number of captured frames.
        # 
        #    The detailed moderation results are saved in the same folder as OutputFile, named {jobId}.output. For the specific field format of the output file, see [Content moderation result file fields](https://help.aliyun.com/document_detail/609186.html).
        # - StoreVideoTimeline: Specifies whether to output a `{jobId}.video_timeline` file and store it in OSS. Set the value to true to output the file or false to skip the output. If you leave this parameter empty, the file is not output by default. For the file format, see [QueryMediaCensorJobDetail (videoTimeline example)](https://help.aliyun.com/document_detail/91779.html).
        # - SaveType: The output mode. Set the value to abnormal to output only problematic frames, or all to output all frames.
        # - Biztype: The moderation template. The default template is common. If you leave this parameter empty, common is used by default. To customize a moderation template, submit a ticket and then enter the user UID in this field.
        # - Scene: The detection scenario. You can select detection scenarios. If you leave this parameter empty, terrorism and pornography detection are used by default. Available scenarios:
        # 
        #     - porn: Pornography detection
        #     - terrorism: Terrorism detection
        #     - ad: Image and text violation detection
        #     - live: Undesirable scene detection
        #     - logo: Logo detection
        # 
        #     - audio: Audio anti-spam detection
        # 
        #  > For input files with audio tracks, the audio scenario performs audio moderation. Do not specify audio for input files without audio tracks.
        # 
        # This parameter is required.
        self.video_censor_config = video_censor_config

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.barrages is not None:
            result['Barrages'] = self.barrages

        if self.cover_images is not None:
            result['CoverImages'] = self.cover_images

        if self.description is not None:
            result['Description'] = self.description

        if self.external_url is not None:
            result['ExternalUrl'] = self.external_url

        if self.input is not None:
            result['Input'] = self.input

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

        if self.title is not None:
            result['Title'] = self.title

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.video_censor_config is not None:
            result['VideoCensorConfig'] = self.video_censor_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Barrages') is not None:
            self.barrages = m.get('Barrages')

        if m.get('CoverImages') is not None:
            self.cover_images = m.get('CoverImages')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExternalUrl') is not None:
            self.external_url = m.get('ExternalUrl')

        if m.get('Input') is not None:
            self.input = m.get('Input')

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

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VideoCensorConfig') is not None:
            self.video_censor_config = m.get('VideoCensorConfig')

        return self

