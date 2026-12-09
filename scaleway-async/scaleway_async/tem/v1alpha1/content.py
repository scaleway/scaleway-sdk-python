# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from .types import (
    DomainStatus,
    EmailStatus,
    PoolStatus,
    WebhookEventStatus,
)

DOMAIN_TRANSIENT_STATUSES: list[DomainStatus] = [
    DomainStatus.PENDING,
    DomainStatus.AUTOCONFIGURING,
]
"""
Lists transient statutes of the enum :class:`DomainStatus <DomainStatus>`.
"""
EMAIL_TRANSIENT_STATUSES: list[EmailStatus] = [
    EmailStatus.NEW,
    EmailStatus.SENDING,
]
"""
Lists transient statutes of the enum :class:`EmailStatus <EmailStatus>`.
"""
POOL_TRANSIENT_STATUSES: list[PoolStatus] = [
    PoolStatus.CREATING,
]
"""
Lists transient statutes of the enum :class:`PoolStatus <PoolStatus>`.
"""
WEBHOOK_EVENT_TRANSIENT_STATUSES: list[WebhookEventStatus] = [
    WebhookEventStatus.SENDING,
]
"""
Lists transient statutes of the enum :class:`WebhookEventStatus <WebhookEventStatus>`.
"""
