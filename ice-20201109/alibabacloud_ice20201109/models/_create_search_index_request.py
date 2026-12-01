# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSearchIndexRequest(DaraModel):
    def __init__(
        self,
        index_config: str = None,
        index_status: str = None,
        index_type: str = None,
        search_lib_name: str = None,
    ):
        # The index configuration.
        self.index_config = index_config
        # The index status. Default value: Active. Valid values:
        # - Active: activated.
        # - Deactive: deactivated.
        self.index_status = index_status
        # The index type. Valid values:
        # - mm: large model visual state. Describes complex visual features and actions in videos, which helps identify and search for specific actions, movements, and events in videos, such as a football player scoring a goal or a basketball player getting injured.
        # > 
        # > The shared edition supports 1,000 hours of video. After the quota is exceeded, the system no longer performs large model visual state analysis.
        # - face: automatic face recognition. Describes facial features in videos. By using face recognition technology, faces in videos can be automatically tagged and searched.
        # > 
        # > The shared edition supports 1 million face analyses. After the quota is exceeded, the system no longer performs face analysis.
        # - aiLabel: intelligent tag. Describes subtitles, speech, and other content in videos. By using text and speech recognition technologies, language information such as subtitles and dialogues in videos can be automatically extracted for tagging and searching. This helps users quickly search for and locate content involving specific topics or keywords in videos.
        # 
        # This parameter is required.
        self.index_type = index_type
        # The name of the search library.
        # 
        # - If you do not specify a search library name, the search index is created in the default search library of IMS by default. Default value: ims-default-search-lib.
        # - You can also call the [QuerySearchLib](https://help.aliyun.com/document_detail/2584455.html) operation to query existing search library information.
        self.search_lib_name = search_lib_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index_config is not None:
            result['IndexConfig'] = self.index_config

        if self.index_status is not None:
            result['IndexStatus'] = self.index_status

        if self.index_type is not None:
            result['IndexType'] = self.index_type

        if self.search_lib_name is not None:
            result['SearchLibName'] = self.search_lib_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IndexConfig') is not None:
            self.index_config = m.get('IndexConfig')

        if m.get('IndexStatus') is not None:
            self.index_status = m.get('IndexStatus')

        if m.get('IndexType') is not None:
            self.index_type = m.get('IndexType')

        if m.get('SearchLibName') is not None:
            self.search_lib_name = m.get('SearchLibName')

        return self

