# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeIntakePreview(DaraModel):
    def __init__(
        self,
        content: str = None,
        description: str = None,
        pages: List[main_models.BrandKnowledgePageLink] = None,
        source_url: str = None,
        title: str = None,
    ):
        # The extracted or parsed body text.
        self.content = content
        # The brand or collection target profile.
        self.description = description
        # The list of web pages discovered or processed.
        self.pages = pages
        # The source web address of the data.
        self.source_url = source_url
        # The web page or content title.
        self.title = title

    def validate(self):
        if self.pages:
            for v1 in self.pages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.description is not None:
            result['Description'] = self.description

        result['Pages'] = []
        if self.pages is not None:
            for k1 in self.pages:
                result['Pages'].append(k1.to_map() if k1 else None)

        if self.source_url is not None:
            result['SourceUrl'] = self.source_url

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        self.pages = []
        if m.get('Pages') is not None:
            for k1 in m.get('Pages'):
                temp_model = main_models.BrandKnowledgePageLink()
                self.pages.append(temp_model.from_map(k1))

        if m.get('SourceUrl') is not None:
            self.source_url = m.get('SourceUrl')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

