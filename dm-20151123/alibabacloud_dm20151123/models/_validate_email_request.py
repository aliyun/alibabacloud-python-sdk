# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ValidateEmailRequest(DaraModel):
    def __init__(
        self,
        async_on_rate_limit: bool = None,
        check_graylist: bool = None,
        email: str = None,
        probe_type: str = None,
        timeout: int = None,
    ):
        # Specifies whether to allow requests to be transferred to an asynchronous queue for delayed processing when the IP pool rate limit is reached.
        self.async_on_rate_limit = async_on_rate_limit
        # Specifies whether to check the graylist. Default value: false. The result is asynchronously notified through EventBridge.
        self.check_graylist = check_graylist
        # The email address to be validated.
        # 
        # This parameter is required.
        self.email = email
        # The check type. Valid values:
        # 
        # - FULL: enables all check capabilities, including SMTP probing. Because SMTP probing involves remote connections, the overall latency is high. This value is suitable for scenarios that are not sensitive to response time. A single check consumes one address validation quota. In this mode, the UNKNOWN status is not metered.
        # - BASIC_ONLY: enables all check capabilities except SMTP probing, with low latency. This value is suitable for scenarios that are sensitive to response time, such as real-time validation of email addresses during registration to check whether the address is a disposable email or an abnormal address such as an MX forwarding address, to defend against batch registration by the cyber underground economy chain. A single check consumes one-third of an address validation quota. In this mode, the UNKNOWN status is metered.
        self.probe_type = probe_type
        # The timeout period for the check, in seconds. If this parameter is not specified or is set to 0, the default value is 20 seconds in FULL mode and 3 seconds in BASIC_ONLY mode. If a value from 1 to 20 is specified, the specified value is used. If a value greater than 20 is specified, 20 seconds is used. This value specifies the maximum wait time for the check. The check returns immediately if it completes early. Overhead such as quota checks is not included in the timeout period.
        self.timeout = timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_on_rate_limit is not None:
            result['AsyncOnRateLimit'] = self.async_on_rate_limit

        if self.check_graylist is not None:
            result['CheckGraylist'] = self.check_graylist

        if self.email is not None:
            result['Email'] = self.email

        if self.probe_type is not None:
            result['ProbeType'] = self.probe_type

        if self.timeout is not None:
            result['Timeout'] = self.timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsyncOnRateLimit') is not None:
            self.async_on_rate_limit = m.get('AsyncOnRateLimit')

        if m.get('CheckGraylist') is not None:
            self.check_graylist = m.get('CheckGraylist')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('ProbeType') is not None:
            self.probe_type = m.get('ProbeType')

        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')

        return self

