# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dtsai20260401 import models as main_models
from darabonba.model import DaraModel

class WebSearchResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        http_status_code: int = None,
        query: str = None,
        request_id: str = None,
        search_page_screenshots: List[main_models.WebSearchResponseBodySearchPageScreenshots] = None,
        search_result: List[main_models.WebSearchResponseBodySearchResult] = None,
        success: bool = None,
        total_results: int = None,
    ):
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The search query statement returned when the synchronous search is successful.
        self.query = query
        # The request ID.
        self.request_id = request_id
        # The list of screenshots of the search engine result pages returned when the synchronous search is successful and IncludeScreenshot is set to true. An empty array is returned if no screenshots are available.
        self.search_page_screenshots = search_page_screenshots
        # The list of results returned when the synchronous search is successful.
        self.search_result = search_result
        # Indicates whether the request is successful.
        self.success = success
        # The total number of actual results returned when the synchronous search is successful.
        self.total_results = total_results

    def validate(self):
        if self.search_page_screenshots:
            for v1 in self.search_page_screenshots:
                 if v1:
                    v1.validate()
        if self.search_result:
            for v1 in self.search_result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.query is not None:
            result['Query'] = self.query

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['SearchPageScreenshots'] = []
        if self.search_page_screenshots is not None:
            for k1 in self.search_page_screenshots:
                result['SearchPageScreenshots'].append(k1.to_map() if k1 else None)

        result['SearchResult'] = []
        if self.search_result is not None:
            for k1 in self.search_result:
                result['SearchResult'].append(k1.to_map() if k1 else None)

        if self.success is not None:
            result['Success'] = self.success

        if self.total_results is not None:
            result['TotalResults'] = self.total_results

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.search_page_screenshots = []
        if m.get('SearchPageScreenshots') is not None:
            for k1 in m.get('SearchPageScreenshots'):
                temp_model = main_models.WebSearchResponseBodySearchPageScreenshots()
                self.search_page_screenshots.append(temp_model.from_map(k1))

        self.search_result = []
        if m.get('SearchResult') is not None:
            for k1 in m.get('SearchResult'):
                temp_model = main_models.WebSearchResponseBodySearchResult()
                self.search_result.append(temp_model.from_map(k1))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalResults') is not None:
            self.total_results = m.get('TotalResults')

        return self

class WebSearchResponseBodySearchResult(DaraModel):
    def __init__(
        self,
        original_url: str = None,
        search_engine: str = None,
        search_engine_url: str = None,
        snippet: str = None,
        title: str = None,
        url: str = None,
    ):
        # The original URL of the result on the search engine result page, which retains the address before redirection. This parameter is returned when IncludeOriginalUrl is set to true and the search engine provides the URL.
        self.original_url = original_url
        # The search engine from which the result is retrieved.
        self.search_engine = search_engine
        # The URL of the search engine result page that contains the result.
        self.search_engine_url = search_engine_url
        # The summary of the web page content.
        self.snippet = snippet
        # The title of the web page.
        self.title = title
        # The URL of the web page.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.original_url is not None:
            result['OriginalUrl'] = self.original_url

        if self.search_engine is not None:
            result['SearchEngine'] = self.search_engine

        if self.search_engine_url is not None:
            result['SearchEngineUrl'] = self.search_engine_url

        if self.snippet is not None:
            result['Snippet'] = self.snippet

        if self.title is not None:
            result['Title'] = self.title

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OriginalUrl') is not None:
            self.original_url = m.get('OriginalUrl')

        if m.get('SearchEngine') is not None:
            self.search_engine = m.get('SearchEngine')

        if m.get('SearchEngineUrl') is not None:
            self.search_engine_url = m.get('SearchEngineUrl')

        if m.get('Snippet') is not None:
            self.snippet = m.get('Snippet')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

class WebSearchResponseBodySearchPageScreenshots(DaraModel):
    def __init__(
        self,
        data_base_64: str = None,
        error: str = None,
        mime_type: str = None,
        page_offset: int = None,
        page_url: str = None,
        result_urls: List[str] = None,
        search_engine: str = None,
    ):
        # The Base64 encoding of the original screenshot bytes.
        self.data_base_64 = data_base_64
        # The error message returned when the screenshot generation for the page fails.
        self.error = error
        # The media type of the screenshot data, such as image/jpeg.
        self.mime_type = mime_type
        # The starting offset of the search engine result page, starting from 0.
        self.page_offset = page_offset
        # The URL of the search engine result page for which the screenshot is generated.
        self.page_url = page_url
        # The list of result URLs on the search result page.
        self.result_urls = result_urls
        # The search engine that generated the result page screenshot.
        self.search_engine = search_engine

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_base_64 is not None:
            result['DataBase64'] = self.data_base_64

        if self.error is not None:
            result['Error'] = self.error

        if self.mime_type is not None:
            result['MimeType'] = self.mime_type

        if self.page_offset is not None:
            result['PageOffset'] = self.page_offset

        if self.page_url is not None:
            result['PageUrl'] = self.page_url

        if self.result_urls is not None:
            result['ResultUrls'] = self.result_urls

        if self.search_engine is not None:
            result['SearchEngine'] = self.search_engine

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataBase64') is not None:
            self.data_base_64 = m.get('DataBase64')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('MimeType') is not None:
            self.mime_type = m.get('MimeType')

        if m.get('PageOffset') is not None:
            self.page_offset = m.get('PageOffset')

        if m.get('PageUrl') is not None:
            self.page_url = m.get('PageUrl')

        if m.get('ResultUrls') is not None:
            self.result_urls = m.get('ResultUrls')

        if m.get('SearchEngine') is not None:
            self.search_engine = m.get('SearchEngine')

        return self

