# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitStoryboardScriptGenerateRequest(DaraModel):
    def __init__(
        self,
        avatar_portrait: str = None,
        duration_target_seconds: str = None,
        enable_avatar: str = None,
        overwrite_shots: bool = None,
        script_params: str = None,
        script_type: str = None,
        storyboard_id: str = None,
        text_content: str = None,
        text_type: str = None,
        user_materials: str = None,
    ):
        # The virtual avatar.
        self.avatar_portrait = avatar_portrait
        # The duration.
        self.duration_target_seconds = duration_target_seconds
        # Specifies whether to enable the avatar.
        self.enable_avatar = enable_avatar
        # Specifies whether to completely replace the existing shots. This is a Boolean value. Default value: false. If this parameter is set to false and the existing shots are not empty, the request is rejected. If this parameter is set to true, the generated script completely replaces the shots[] array.
        self.overwrite_shots = overwrite_shots
        # The script generation parameters in JSON string format. Fields for the default policy include theme, sellingPoints (an array of selling points), shotCount (the expected number of shots), and styleOverride. If not specified, the system uses the storyboard metadata by default. Fields for the broadcast policy include TextType (the system rejects a value of 1. Version 1 only supports the voiceover script semantics, which is 2), TextContent (voiceover script text or an HTTP/HTTPS URL, up to 10,000 characters), SubjectAnchor, VisualComposition, and ShotlistSpec (whitelist: financial and creator-talk).
        self.script_params = script_params
        # The routing key for the script generation policy. If not specified, the default policy is used. Valid values: briefing-voiceover (news voiceover) and creator-talk (creator talk). Invalid values are rejected.
        self.script_type = script_type
        # The storyboard ID returned by CreateStoryboard.
        # 
        # This parameter is required.
        self.storyboard_id = storyboard_id
        # The text content entered by the user.
        self.text_content = text_content
        # The text type.
        self.text_type = text_type
        # The user materials.
        self.user_materials = user_materials

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_portrait is not None:
            result['AvatarPortrait'] = self.avatar_portrait

        if self.duration_target_seconds is not None:
            result['DurationTargetSeconds'] = self.duration_target_seconds

        if self.enable_avatar is not None:
            result['EnableAvatar'] = self.enable_avatar

        if self.overwrite_shots is not None:
            result['OverwriteShots'] = self.overwrite_shots

        if self.script_params is not None:
            result['ScriptParams'] = self.script_params

        if self.script_type is not None:
            result['ScriptType'] = self.script_type

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        if self.text_content is not None:
            result['TextContent'] = self.text_content

        if self.text_type is not None:
            result['TextType'] = self.text_type

        if self.user_materials is not None:
            result['UserMaterials'] = self.user_materials

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvatarPortrait') is not None:
            self.avatar_portrait = m.get('AvatarPortrait')

        if m.get('DurationTargetSeconds') is not None:
            self.duration_target_seconds = m.get('DurationTargetSeconds')

        if m.get('EnableAvatar') is not None:
            self.enable_avatar = m.get('EnableAvatar')

        if m.get('OverwriteShots') is not None:
            self.overwrite_shots = m.get('OverwriteShots')

        if m.get('ScriptParams') is not None:
            self.script_params = m.get('ScriptParams')

        if m.get('ScriptType') is not None:
            self.script_type = m.get('ScriptType')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        if m.get('TextContent') is not None:
            self.text_content = m.get('TextContent')

        if m.get('TextType') is not None:
            self.text_type = m.get('TextType')

        if m.get('UserMaterials') is not None:
            self.user_materials = m.get('UserMaterials')

        return self

