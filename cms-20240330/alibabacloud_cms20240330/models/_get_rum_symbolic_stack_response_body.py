# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetRumSymbolicStackResponseBody(DaraModel):
    def __init__(
        self,
        column: int = None,
        line: int = None,
        lines: List[str] = None,
        name: str = None,
        request_id: str = None,
        source: str = None,
        thread_id: str = None,
        trace_info: List[str] = None,
        trace_mark_line: int = None,
    ):
        # The column number restored by the JavaScript SourceMap.
        self.column = column
        # The line number restored by the JavaScript SourceMap.
        self.line = line
        # The list of stack trace lines after symbolication.
        self.lines = lines
        # The symbol name restored by the JavaScript SourceMap.
        self.name = name
        # The ID of the request.
        self.request_id = request_id
        # The source file path restored by the JavaScript SourceMap.
        self.source = source
        # The ID of the exception thread.
        self.thread_id = thread_id
        # The list of source code context lines.
        self.trace_info = trace_info
        # The highlighted line number of the error line in traceInfo.
        self.trace_mark_line = trace_mark_line

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column is not None:
            result['column'] = self.column

        if self.line is not None:
            result['line'] = self.line

        if self.lines is not None:
            result['lines'] = self.lines

        if self.name is not None:
            result['name'] = self.name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.source is not None:
            result['source'] = self.source

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.trace_info is not None:
            result['traceInfo'] = self.trace_info

        if self.trace_mark_line is not None:
            result['traceMarkLine'] = self.trace_mark_line

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('column') is not None:
            self.column = m.get('column')

        if m.get('line') is not None:
            self.line = m.get('line')

        if m.get('lines') is not None:
            self.lines = m.get('lines')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('traceInfo') is not None:
            self.trace_info = m.get('traceInfo')

        if m.get('traceMarkLine') is not None:
            self.trace_mark_line = m.get('traceMarkLine')

        return self

