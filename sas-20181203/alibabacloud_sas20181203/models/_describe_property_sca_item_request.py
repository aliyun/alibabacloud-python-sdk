# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePropertyScaItemRequest(DaraModel):
    def __init__(
        self,
        biz: str = None,
        current_page: int = None,
        force_flush: bool = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        search_info: str = None,
        search_item: str = None,
    ):
        # The type of Asset Fingerprints to query. Default value: **sca**. Valid values:
        # 
        # - **sca**: middleware
        # - **sca_database**: database
        # - **sca_web**: web service
        # 
        # > If you do not specify the Settings for this parameter, the default value **sca** is used, which indicates that middleware Asset Fingerprints information is queried.
        self.biz = biz
        # The number of the page to return. Default value: **1**.
        self.current_page = current_page
        # Specifies whether to forcibly refresh the data to be queried. Valid values:
        # - **true**: Forcibly refreshes the data.
        # - **false**: Does not forcibly refresh the data.
        self.force_flush = force_flush
        # Specifies the language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The maximum number of entries to return on each page during paging in a paged query.
        # > Do not leave PageSize empty.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id
        # The content to query. The content you need to enter varies based on the value of **SearchItem**:
        # - If **SearchItem** is set to **name**, enter the name of the asset fingerprint.
        # - If **SearchItem** is set to **type**, select the type of the asset fingerprint to query. Valid values:   
        #     - **system_service**: system service
        #     - **software_library**: software library
        #     - **docker_component**: container component
        #     - **database**: database
        #     - **web_container**: web container
        #     - **jar**: JAR package
        #     - **web_framework**: web framework  
        # 
        # > The **SearchItem** and **SearchInfo** parameters must be used together. By specifying both parameters (specifying only one is invalid), you can view all data of asset fingerprints with a specified name or type.
        self.search_info = search_info
        # The type of the search condition. Valid values:
        # - **name**: the name of the middleware, database, or web service.
        # - **type**: the type of the middleware, database, or web service.
        # 
        # > The **SearchItem** and **SearchInfo** parameters must be used together. By specifying both parameters (specifying only one is invalid), you can view all data of asset fingerprints with a specified name or type.
        self.search_item = search_item

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz is not None:
            result['Biz'] = self.biz

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.force_flush is not None:
            result['ForceFlush'] = self.force_flush

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.search_info is not None:
            result['SearchInfo'] = self.search_info

        if self.search_item is not None:
            result['SearchItem'] = self.search_item

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Biz') is not None:
            self.biz = m.get('Biz')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('ForceFlush') is not None:
            self.force_flush = m.get('ForceFlush')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SearchInfo') is not None:
            self.search_info = m.get('SearchInfo')

        if m.get('SearchItem') is not None:
            self.search_item = m.get('SearchItem')

        return self

