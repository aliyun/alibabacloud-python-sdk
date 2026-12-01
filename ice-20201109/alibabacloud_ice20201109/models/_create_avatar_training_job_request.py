# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAvatarTrainingJobRequest(DaraModel):
    def __init__(
        self,
        avatar_description: str = None,
        avatar_name: str = None,
        avatar_type: str = None,
        portrait: str = None,
        thumbnail: str = None,
        transparent: bool = None,
        video: str = None,
    ):
        # The description of the digital human. The description can be up to 1000 characters in length.
        self.avatar_description = avatar_description
        # The name of the digital human. The name can be up to 7 characters in length.
        # 
        # This parameter is required.
        self.avatar_name = avatar_name
        # The type of the digital human.
        self.avatar_type = avatar_type
        # - The media asset ID of the avatar image. The ID is 32 characters in length.
        # - If you subsequently call SubmitAvatarTrainingJob to submit the training, this field is required.
        # - The image must have equal width and height.
        self.portrait = portrait
        # The thumbnail URL.
        # - After training succeeds, the thumbnail is uploaded to this address.
        # - The URL must be a valid public OSS URL under the current user.
        # - The URL can be up to 512 characters in length.
        self.thumbnail = thumbnail
        # Specifies whether the training video supports a transparent channel.
        # >Notice: Make sure that this setting is consistent with the submitted training video. Otherwise, the synthesized digital human may be abnormal.</notice>
        self.transparent = transparent
        # The media asset ID of the training video.
        # - The ID is 32 characters in length.
        # - Supported formats: mp4, mov, and webm.
        # - The duration of the material must be between 5 minutes and 15 minutes.
        # - The resolution of the material must be 1920 × 1080 or 1080 × 1920.
        # - If you subsequently call SubmitAvatarTrainingJob to submit the training, this field is required.
        self.video = video

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_description is not None:
            result['AvatarDescription'] = self.avatar_description

        if self.avatar_name is not None:
            result['AvatarName'] = self.avatar_name

        if self.avatar_type is not None:
            result['AvatarType'] = self.avatar_type

        if self.portrait is not None:
            result['Portrait'] = self.portrait

        if self.thumbnail is not None:
            result['Thumbnail'] = self.thumbnail

        if self.transparent is not None:
            result['Transparent'] = self.transparent

        if self.video is not None:
            result['Video'] = self.video

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvatarDescription') is not None:
            self.avatar_description = m.get('AvatarDescription')

        if m.get('AvatarName') is not None:
            self.avatar_name = m.get('AvatarName')

        if m.get('AvatarType') is not None:
            self.avatar_type = m.get('AvatarType')

        if m.get('Portrait') is not None:
            self.portrait = m.get('Portrait')

        if m.get('Thumbnail') is not None:
            self.thumbnail = m.get('Thumbnail')

        if m.get('Transparent') is not None:
            self.transparent = m.get('Transparent')

        if m.get('Video') is not None:
            self.video = m.get('Video')

        return self

