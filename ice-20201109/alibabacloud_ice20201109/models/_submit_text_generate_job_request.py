# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitTextGenerateJobRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        generate_config: str = None,
        title: str = None,
        type: str = None,
        user_data: str = None,
    ):
        # The description of the task. The description can be up to 1,024 bytes in length and must be encoded in UTF-8.
        self.description = description
        # The generation configuration. When Type is set to Title or MarketingCopy, you must specify the following fields:
        # - keywords: the keywords used to generate the title or marketing copy. Required.
        # - textLength: the word count of the generated copy. Valid values: 5 to 1000. The actual word count of the generated copy may be slightly less than or equal to this value, but will not exceed it. Required.
        # - targetCount: the number of copies to generate. Valid values: 1 to 1000. Required.
        # 
        # When Type is set to StoryboardScript, you must specify the following field:
        # - originText: the original copy used to generate the storyboard script. Required.
        self.generate_config = generate_config
        # The title of the task.
        # 
        # - The length cannot exceed 128 bytes.
        # 
        # - The title must be encoded in UTF-8.
        self.title = title
        # The type of the task. Valid values:
        # - MarketingCopy: marketing copy
        # - Title: short video title
        # - StoryboardScript: storyboard script generated from copy
        self.type = type
        # The custom settings in JSON format. The length cannot exceed 512 bytes. [Custom callback URL configuration](https://help.aliyun.com/document_detail/451631.html) is supported.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.generate_config is not None:
            result['GenerateConfig'] = self.generate_config

        if self.title is not None:
            result['Title'] = self.title

        if self.type is not None:
            result['Type'] = self.type

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GenerateConfig') is not None:
            self.generate_config = m.get('GenerateConfig')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

