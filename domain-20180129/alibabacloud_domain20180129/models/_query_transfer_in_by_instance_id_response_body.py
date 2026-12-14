# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryTransferInByInstanceIdResponseBody(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        email: str = None,
        expiration_date: str = None,
        expiration_date_long: int = None,
        instance_id: str = None,
        modification_date: str = None,
        modification_date_long: int = None,
        need_mail_check: bool = None,
        progress_bar_type: int = None,
        request_id: str = None,
        result_code: str = None,
        result_date: str = None,
        result_date_long: int = None,
        result_msg: str = None,
        simple_transfer_in_status: str = None,
        status: int = None,
        submission_date: str = None,
        submission_date_long: int = None,
        transfer_authorization_code_submission_date: str = None,
        transfer_authorization_code_submission_date_long: int = None,
        user_id: str = None,
        whois_mail_status: bool = None,
    ):
        # The domain name.
        self.domain_name = domain_name
        # The email address to which the domain name transfer-in confirmation email is sent.
        self.email = email
        # The time when the domain name transfer-in expires. The time format varies based on the site and the Lang parameter. For the Chinese site, the format is yyyy-MM-dd HH:mm:ss, and the default time zone of the service runtime is used. For the international site, if Lang is set to zh, the format is yyyy-MM-dd HH:mm:ss (UTC). If Lang is set to en or other values, the format is MMM dd,yyyy HH:mm:ss (UTC).
        self.expiration_date = expiration_date
        # The timestamp when the transfer-in expires.
        self.expiration_date_long = expiration_date_long
        # The instance ID.
        self.instance_id = instance_id
        # The time when the transfer-in information was updated. The time format varies based on the site and the Lang parameter. For the Chinese site, the format is yyyy-MM-dd HH:mm:ss, and the default time zone of the service runtime is used. For the international site, if Lang is set to zh, the format is yyyy-MM-dd HH:mm:ss (UTC). If Lang is set to en or other values, the format is MMM dd,yyyy HH:mm:ss (UTC).
        self.modification_date = modification_date
        # The timestamp when the transfer-in information was updated.
        self.modification_date_long = modification_date_long
        # Specifies whether email verification is required.
        self.need_mail_check = need_mail_check
        # The type of the progress bar for the transfer process. Valid values:
        # - **0**: Both email verification and naming review are required.
        # - **1**: Email verification is required, but naming review is not required.
        # - **2**: Naming review is required, but email verification is not required.
        # - **3**: Neither email verification nor naming review is required.
        self.progress_bar_type = progress_bar_type
        # The ID of the request.
        self.request_id = request_id
        # The error code for the failure cause when the transfer fails. Valid values:
        # - **clientCancelled**: You canceled the domain name transfer-in.
        # - **clientRejected**: The original domain name registrar rejected the domain name transfer-in, or you rejected the transfer-in through the original registrar.
        # - **serverCancelled**: The registry canceled the transfer-in.
        # - **transferProhibited**: The domain name is in the transfer-prohibited status.
        # - **transferExpired**: You did not complete the transfer-in confirmation within the validity period.
        # - **nameVerificationFailed**: The domain name failed the naming review.
        # - **transferSubmitted**: Another user has already submitted a transfer-in request for the domain name.
        self.result_code = result_code
        # The time when the transfer succeeded or failed. The time format varies based on the site and the Lang parameter. For the Chinese site, the format is yyyy-MM-dd HH:mm:ss, and the default time zone of the service runtime is used. For the international site, if Lang is set to zh, the format is yyyy-MM-dd HH:mm:ss (UTC). If Lang is set to en or other values, the format is MMM dd,yyyy HH:mm:ss (UTC).
        self.result_date = result_date
        # The timestamp when the transfer succeeded or failed.
        self.result_date_long = result_date_long
        # The description of the failure cause when the transfer fails.
        self.result_msg = result_msg
        # The transfer status. Valid values:
        # - **INIT**: The transfer-in is submitted.
        # - **AUTHORIZATION**: The transfer-in is authorized (email verification).
        # - **NAME_VERIFICATION**: The naming review is in progress.
        # - **PASSWORD_VERIFICATION**: The transfer authorization code is being verified.
        # - **PENDING**: The transfer-in is being processed.
        # - **SUCCESS**: The transfer-in succeeds.
        # - **FAIL**: The transfer-in fails.
        self.simple_transfer_in_status = simple_transfer_in_status
        # The detailed status of the domain name transfer-in. Valid values:
        # - **10**: Initial status.
        # - **11**: The email verification token link is sent.
        # - **19**: The token link is verified.
        # - **20**: The naming review is submitted.
        # - **21**: The naming review fails.
        # - **29**: The naming review succeeds.
        # - **31**: The transfer authorization code is incorrect.
        # - **39**: The transfer-in is successfully submitted.
        # - **50**: The customer cancels the transfer-in.
        # - **51**: The transfer-in fails.
        # - **52**: The transfer-in expires.
        # - **59**: The transfer-in succeeds.
        self.status = status
        # The time when the transfer request was submitted. The time format varies based on the site and the Lang parameter. For the Chinese site, the format is yyyy-MM-dd HH:mm:ss, and the default time zone of the service runtime is used. For the international site, if Lang is set to zh, the format is yyyy-MM-dd HH:mm:ss (UTC). If Lang is set to en or other values, the format is MMM dd,yyyy HH:mm:ss (UTC).
        self.submission_date = submission_date
        # The timestamp when the transfer request was submitted.
        self.submission_date_long = submission_date_long
        # The time when the transfer authorization code was successfully submitted. The time format varies based on the site and the Lang parameter. For the Chinese site, the format is yyyy-MM-dd HH:mm:ss, and the default time zone of the service runtime is used. For the international site, if Lang is set to zh, the format is yyyy-MM-dd HH:mm:ss (UTC). If Lang is set to en or other values, the format is MMM dd,yyyy HH:mm:ss (UTC).
        self.transfer_authorization_code_submission_date = transfer_authorization_code_submission_date
        # The timestamp when the transfer authorization code was successfully submitted.
        self.transfer_authorization_code_submission_date_long = transfer_authorization_code_submission_date_long
        # The user ID.
        self.user_id = user_id
        # Specifies whether the email address of the domain name registrant is obtained through WHOIS lookup. If the domain name transfer-in is in the authorization (email verification) stage and this field is set to **false**, the email address of the domain name registrant is not obtained through WHOIS lookup, and manual processing is required.
        self.whois_mail_status = whois_mail_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.email is not None:
            result['Email'] = self.email

        if self.expiration_date is not None:
            result['ExpirationDate'] = self.expiration_date

        if self.expiration_date_long is not None:
            result['ExpirationDateLong'] = self.expiration_date_long

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.modification_date is not None:
            result['ModificationDate'] = self.modification_date

        if self.modification_date_long is not None:
            result['ModificationDateLong'] = self.modification_date_long

        if self.need_mail_check is not None:
            result['NeedMailCheck'] = self.need_mail_check

        if self.progress_bar_type is not None:
            result['ProgressBarType'] = self.progress_bar_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result_code is not None:
            result['ResultCode'] = self.result_code

        if self.result_date is not None:
            result['ResultDate'] = self.result_date

        if self.result_date_long is not None:
            result['ResultDateLong'] = self.result_date_long

        if self.result_msg is not None:
            result['ResultMsg'] = self.result_msg

        if self.simple_transfer_in_status is not None:
            result['SimpleTransferInStatus'] = self.simple_transfer_in_status

        if self.status is not None:
            result['Status'] = self.status

        if self.submission_date is not None:
            result['SubmissionDate'] = self.submission_date

        if self.submission_date_long is not None:
            result['SubmissionDateLong'] = self.submission_date_long

        if self.transfer_authorization_code_submission_date is not None:
            result['TransferAuthorizationCodeSubmissionDate'] = self.transfer_authorization_code_submission_date

        if self.transfer_authorization_code_submission_date_long is not None:
            result['TransferAuthorizationCodeSubmissionDateLong'] = self.transfer_authorization_code_submission_date_long

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.whois_mail_status is not None:
            result['WhoisMailStatus'] = self.whois_mail_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('ExpirationDate') is not None:
            self.expiration_date = m.get('ExpirationDate')

        if m.get('ExpirationDateLong') is not None:
            self.expiration_date_long = m.get('ExpirationDateLong')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('ModificationDate') is not None:
            self.modification_date = m.get('ModificationDate')

        if m.get('ModificationDateLong') is not None:
            self.modification_date_long = m.get('ModificationDateLong')

        if m.get('NeedMailCheck') is not None:
            self.need_mail_check = m.get('NeedMailCheck')

        if m.get('ProgressBarType') is not None:
            self.progress_bar_type = m.get('ProgressBarType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResultCode') is not None:
            self.result_code = m.get('ResultCode')

        if m.get('ResultDate') is not None:
            self.result_date = m.get('ResultDate')

        if m.get('ResultDateLong') is not None:
            self.result_date_long = m.get('ResultDateLong')

        if m.get('ResultMsg') is not None:
            self.result_msg = m.get('ResultMsg')

        if m.get('SimpleTransferInStatus') is not None:
            self.simple_transfer_in_status = m.get('SimpleTransferInStatus')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubmissionDate') is not None:
            self.submission_date = m.get('SubmissionDate')

        if m.get('SubmissionDateLong') is not None:
            self.submission_date_long = m.get('SubmissionDateLong')

        if m.get('TransferAuthorizationCodeSubmissionDate') is not None:
            self.transfer_authorization_code_submission_date = m.get('TransferAuthorizationCodeSubmissionDate')

        if m.get('TransferAuthorizationCodeSubmissionDateLong') is not None:
            self.transfer_authorization_code_submission_date_long = m.get('TransferAuthorizationCodeSubmissionDateLong')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('WhoisMailStatus') is not None:
            self.whois_mail_status = m.get('WhoisMailStatus')

        return self

