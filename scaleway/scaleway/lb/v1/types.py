# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from scaleway_core.bridge import (
    Region as ScwRegion,
    Zone as ScwZone,
)
from scaleway_core.utils import (
    StrEnumMeta,
)


class AclActionRedirectRedirectType(str, Enum, metaclass=StrEnumMeta):
    LOCATION = "location"
    SCHEME = "scheme"

    def __str__(self) -> str:
        return str(self.value)


class AclActionType(str, Enum, metaclass=StrEnumMeta):
    ALLOW = "allow"
    DENY = "deny"
    REDIRECT = "redirect"

    def __str__(self) -> str:
        return str(self.value)


class AclHttpFilter(str, Enum, metaclass=StrEnumMeta):
    ACL_HTTP_FILTER_NONE = "acl_http_filter_none"
    PATH_BEGIN = "path_begin"
    PATH_END = "path_end"
    REGEX = "regex"
    HTTP_HEADER_MATCH = "http_header_match"

    def __str__(self) -> str:
        return str(self.value)


class BackendServerStatsHealthCheckStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN = "unknown"
    NEUTRAL = "neutral"
    FAILED = "failed"
    PASSED = "passed"
    CONDPASS = "condpass"

    def __str__(self) -> str:
        return str(self.value)


class BackendServerStatsServerState(str, Enum, metaclass=StrEnumMeta):
    STOPPED = "stopped"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"

    def __str__(self) -> str:
        return str(self.value)


class CertificateStatus(str, Enum, metaclass=StrEnumMeta):
    PENDING = "pending"
    READY = "ready"
    ERROR = "error"

    def __str__(self) -> str:
        return str(self.value)


class CertificateType(str, Enum, metaclass=StrEnumMeta):
    LETSENCRYT = "letsencryt"
    CUSTOM = "custom"
    LETSENCRYPT = "letsencrypt"

    def __str__(self) -> str:
        return str(self.value)


class ForwardPortAlgorithm(str, Enum, metaclass=StrEnumMeta):
    ROUNDROBIN = "roundrobin"
    LEASTCONN = "leastconn"
    FIRST = "first"

    def __str__(self) -> str:
        return str(self.value)


class InstanceStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN = "unknown"
    READY = "ready"
    PENDING = "pending"
    STOPPED = "stopped"
    ERROR = "error"
    LOCKED = "locked"
    MIGRATING = "migrating"

    def __str__(self) -> str:
        return str(self.value)


class LbStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN = "unknown"
    READY = "ready"
    PENDING = "pending"
    STOPPED = "stopped"
    ERROR = "error"
    LOCKED = "locked"
    MIGRATING = "migrating"
    TO_CREATE = "to_create"
    CREATING = "creating"
    TO_DELETE = "to_delete"
    DELETING = "deleting"

    def __str__(self) -> str:
        return str(self.value)


class LbTypeStock(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN = "unknown"
    LOW_STOCK = "low_stock"
    OUT_OF_STOCK = "out_of_stock"
    AVAILABLE = "available"

    def __str__(self) -> str:
        return str(self.value)


class ListAclRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListBackendsRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListCertificatesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListFailoverGroupsRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListFrontendsRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListIpsRequestIpType(str, Enum, metaclass=StrEnumMeta):
    ALL = "all"
    IPV4 = "ipv4"
    IPV6 = "ipv6"

    def __str__(self) -> str:
        return str(self.value)


class ListLbsRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListPrivateNetworksRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListRoutesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListSubscriberRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class OnMarkedDownAction(str, Enum, metaclass=StrEnumMeta):
    ON_MARKED_DOWN_ACTION_NONE = "on_marked_down_action_none"
    SHUTDOWN_SESSIONS = "shutdown_sessions"

    def __str__(self) -> str:
        return str(self.value)


class PrivateNetworkStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN = "unknown"
    READY = "ready"
    PENDING = "pending"
    ERROR = "error"

    def __str__(self) -> str:
        return str(self.value)


class Protocol(str, Enum, metaclass=StrEnumMeta):
    TCP = "tcp"
    HTTP = "http"

    def __str__(self) -> str:
        return str(self.value)


class ProxyProtocol(str, Enum, metaclass=StrEnumMeta):
    PROXY_PROTOCOL_UNKNOWN = "proxy_protocol_unknown"
    PROXY_PROTOCOL_NONE = "proxy_protocol_none"
    PROXY_PROTOCOL_V1 = "proxy_protocol_v1"
    PROXY_PROTOCOL_V2 = "proxy_protocol_v2"
    PROXY_PROTOCOL_V2_SSL = "proxy_protocol_v2_ssl"
    PROXY_PROTOCOL_V2_SSL_CN = "proxy_protocol_v2_ssl_cn"

    def __str__(self) -> str:
        return str(self.value)


class SSLCompatibilityLevel(str, Enum, metaclass=StrEnumMeta):
    SSL_COMPATIBILITY_LEVEL_UNKNOWN = "ssl_compatibility_level_unknown"
    SSL_COMPATIBILITY_LEVEL_INTERMEDIATE = "ssl_compatibility_level_intermediate"
    SSL_COMPATIBILITY_LEVEL_MODERN = "ssl_compatibility_level_modern"
    SSL_COMPATIBILITY_LEVEL_OLD = "ssl_compatibility_level_old"

    def __str__(self) -> str:
        return str(self.value)


class StickySessionsType(str, Enum, metaclass=StrEnumMeta):
    NONE = "none"
    COOKIE = "cookie"
    TABLE = "table"

    def __str__(self) -> str:
        return str(self.value)


@dataclass
class SubscriberEmailConfig:
    email: str
    """
    Email address to send alerts to.
    """


@dataclass
class SubscriberWebhookConfig:
    """
    Webhook alert of subscriber.
    """

    uri: str
    """
    URI to receive POST requests.
    """


@dataclass
class HealthCheckHttpConfig:
    uri: str
    """
    The HTTP path to use when performing a health check on backend servers.
    """

    method: str
    """
    The HTTP method used when performing a health check on backend servers.
    """

    host_header: str
    """
    The HTTP host header used when performing a health check on backend servers.
    """

    code: Optional[int] = 0
    """
    The HTTP response code that should be returned for a health check to be considered successful.
    """


@dataclass
class HealthCheckHttpsConfig:
    uri: str
    """
    The HTTP path to use when performing a health check on backend servers.
    """

    method: str
    """
    The HTTP method used when performing a health check on backend servers.
    """

    host_header: str
    """
    The HTTP host header used when performing a health check on backend servers.
    """

    sni: str
    """
    The SNI value used when performing a health check on backend servers over SSL.
    """

    code: Optional[int] = 0
    """
    The HTTP response code that should be returned for a health check to be considered successful.
    """


@dataclass
class HealthCheckLdapConfig:
    pass


@dataclass
class HealthCheckMysqlConfig:
    user: str
    """
    MySQL user to use for the health check.
    """


@dataclass
class HealthCheckPgsqlConfig:
    user: str
    """
    PostgreSQL user to use for the health check.
    """


@dataclass
class HealthCheckRedisConfig:
    pass


@dataclass
class HealthCheckTcpConfig:
    pass


@dataclass
class Instance:
    id: str
    """
    Underlying Instance ID.
    """

    status: InstanceStatus
    """
    Instance status.
    """

    ip_address: str
    """
    Instance IP address.
    """

    zone: ScwZone
    """
    The zone the Instance is in.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the Instance was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the Instance was last updated.
    """

    region: Optional[ScwRegion] = None
    """
    The region the Instance is in.
    """


@dataclass
class Ip:
    id: str
    """
    IP address ID.
    """

    ip_address: str
    """
    IP address.
    """

    organization_id: str
    """
    Organization ID of the Scaleway Organization the IP address is in.
    """

    project_id: str
    """
    Project ID of the Scaleway Project the IP address is in.
    """

    reverse: str
    """
    Reverse DNS (domain name) of the IP address.
    """

    tags: list[str]
    """
    IP tags.
    """

    zone: ScwZone
    """
    The zone the IP address is in.
    """

    srn: str
    """
    The SRN of the IP address.
    """

    lb_id: Optional[str] = None
    """
    Load Balancer ID.
    """

    ipam_ip_id: Optional[str] = None
    """
    ID of the IPAM IP address associated with the flexible IP.
    """

    ipam_ip_srn: Optional[str] = None
    """
    The SRN of the IPAM IP address associated with the flexible IP.
    """

    region: Optional[ScwRegion] = None
    """
    The region the IP address is in.
    """


@dataclass
class IpamIP:
    id: str
    """
    IPAM IP ID.
    """

    ip_address: str
    """
    Actual IP address.
    """

    ip_srn: str
    """
    The SRN of the IPAM IP.
    """


@dataclass
class Subscriber:
    """
    Subscriber.
    """

    id: str
    """
    Subscriber ID.
    """

    name: str
    """
    Subscriber name.
    """

    zone: ScwZone
    """
    The zone the subscriber is in.
    """

    srn: str
    """
    The SRN of the subscriber.
    """

    email_config: Optional[SubscriberEmailConfig] = None

    webhook_config: Optional[SubscriberWebhookConfig] = None


@dataclass
class HealthCheck:
    port: int
    """
    Port to use for the backend server health check.
    """

    check_max_retries: int
    """
    Number of consecutive unsuccessful health checks after which the server will be considered dead.
    """

    check_send_proxy: bool
    """
    Defines whether proxy protocol should be activated for the health check.
    """

    check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks.
    """

    check_timeout: Optional[str] = None
    """
    Maximum time a backend server has to reply to the health check.
    """

    transient_check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks when a backend server is in a transient state (going UP or DOWN).
    """

    tcp_config: Optional[HealthCheckTcpConfig] = None

    mysql_config: Optional[HealthCheckMysqlConfig] = None

    pgsql_config: Optional[HealthCheckPgsqlConfig] = None

    ldap_config: Optional[HealthCheckLdapConfig] = None

    redis_config: Optional[HealthCheckRedisConfig] = None

    http_config: Optional[HealthCheckHttpConfig] = None

    https_config: Optional[HealthCheckHttpsConfig] = None


@dataclass
class Lb:
    id: str
    """
    Underlying Instance ID.
    """

    name: str
    """
    Load Balancer name.
    """

    description: str
    """
    Load Balancer description.
    """

    status: LbStatus
    """
    Load Balancer status.
    """

    instances: list[Instance]
    """
    List of underlying Instances.
    """

    organization_id: str
    """
    Scaleway Organization ID.
    """

    project_id: str
    """
    Scaleway Project ID.
    """

    ip: list[Ip]
    """
    List of IP addresses attached to the Load Balancer.
    """

    ipam_ips: list[IpamIP]
    """
    List of public IPAM IP addresses attached to the Load Balancer.
    """

    tags: list[str]
    """
    Load Balancer tags.
    """

    frontend_count: int
    """
    Number of frontends the Load Balancer has.
    """

    backend_count: int
    """
    Number of backends the Load Balancer has.
    """

    type_: str
    """
    Load Balancer offer type.
    """

    ssl_compatibility_level: SSLCompatibilityLevel
    """
    Determines the minimal SSL version which needs to be supported on client side.
    """

    private_network_count: int
    """
    Number of Private Networks attached to the Load Balancer.
    """

    route_count: int
    """
    Number of routes configured on the Load Balancer.
    """

    zone: ScwZone
    """
    The zone the Load Balancer is in.
    """

    srn: str
    """
    The SRN of the Load Balancer.
    """

    subscriber: Optional[Subscriber] = None
    """
    Subscriber information.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the Load Balancer was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the Load Balancer was last updated.
    """

    region: Optional[ScwRegion] = None
    """
    The region the Load Balancer is in.
    """


@dataclass
class AclActionRedirect:
    type_: AclActionRedirectRedirectType
    """
    Redirect type.
    """

    target: str
    """
    Redirect target. For a location redirect, you can use a URL e.g. `https://scaleway.com`. Using a scheme name (e.g. `https`, `http`, `ftp`, `git`) will replace the request's original scheme. This can be useful to implement HTTP to HTTPS redirects. Valid placeholders that can be used in a `location` redirect to preserve parts of the original request in the redirection URL are \{\{host\}\}, \{\{query\}\}, \{\{path\}\} and \{\{scheme\}\}.
    """

    code: Optional[int] = 0
    """
    HTTP redirect code to use. Valid values are 301, 302, 303, 307 and 308. Default value is 302.
    """


@dataclass
class Backend:
    id: str
    """
    Backend ID.
    """

    name: str
    """
    Name of the backend.
    """

    forward_protocol: Protocol
    """
    Protocol used by the backend when forwarding traffic to backend servers.
    """

    forward_port: int
    """
    Port used by the backend when forwarding traffic to backend servers.
    """

    forward_port_algorithm: ForwardPortAlgorithm
    """
    Load balancing algorithm to use when determining which backend server to forward new traffic to.
    """

    sticky_sessions: StickySessionsType
    """
    Defines whether sticky sessions (binding a particular session to a particular backend server) are activated and the method to use if so. None disables sticky sessions. Cookie-based uses an HTTP cookie to stick a session to a backend server. Table-based uses the source (client) IP address to stick a session to a backend server.
    """

    sticky_sessions_cookie_name: str
    """
    Cookie name for cookie-based sticky sessions.
    """

    pool: list[str]
    """
    List of IP addresses of backend servers attached to this backend.
    """

    on_marked_down_action: OnMarkedDownAction
    """
    Action to take when a backend server is marked as down.
    """

    proxy_protocol: ProxyProtocol
    """
    Protocol to use between the Load Balancer and backend servers. Allows the backend servers to be informed of the client's real IP address. The PROXY protocol must be supported by the backend servers' software.
    """

    zone: ScwZone
    """
    The zone the backend is in.
    """

    srn: str
    """
    The SRN of the backend.
    """

    health_check: Optional[HealthCheck] = None
    """
    Object defining the health check to be carried out by the backend when checking the status and health of backend servers.
    """

    lb: Optional[Lb] = None
    """
    Load Balancer the backend is attached to.
    """

    send_proxy_v2: Optional[bool] = None
    """
    Deprecated in favor of proxy_protocol field.
    """

    timeout_server: Optional[str] = None
    """
    Maximum allowed time for a backend server to process a request.
    """

    timeout_connect: Optional[str] = None
    """
    Maximum allowed time for establishing a connection to a backend server.
    """

    timeout_tunnel: Optional[str] = None
    """
    Maximum allowed tunnel inactivity time after Websocket is established (takes precedence over client and server timeout).
    """

    created_at: Optional[datetime] = None
    """
    Date at which the backend was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date at which the backend was updated.
    """

    failover_host: Optional[str] = None
    """
    Scaleway Object Storage bucket website to be served as failover if all backend servers are down, e.g. failover-website.s3-website.fr-par.scw.cloud.
    """

    ssl_bridging: Optional[bool] = False
    """
    Defines whether to enable SSL bridging between the Load Balancer and backend servers.
    """

    ignore_ssl_server_verify: Optional[bool] = False
    """
    Defines whether the server certificate verification should be ignored.
    """

    redispatch_attempt_count: Optional[int] = 0
    """
    Whether to use another backend server on each attempt.
    """

    max_retries: Optional[int] = 0
    """
    Number of retries when a backend server connection failed.
    """

    max_connections: Optional[int] = 0
    """
    Maximum number of connections allowed per backend server.
    """

    timeout_queue: Optional[str] = None
    """
    Maximum time for a request to be left pending in queue when `max_connections` is reached.
    """

    host: Optional[str] = None
    """
    When connecting to backend servers, use this value as the HTTP Host header or TLS SNI. This allows routing to specific services on the backend server that are configured to respond to particular hostnames.
    """


@dataclass
class Certificate:
    type_: CertificateType
    """
    Certificate type (Let's Encrypt or custom).
    """

    id: str
    """
    Certificate ID.
    """

    common_name: str
    """
    Main domain name of certificate.
    """

    subject_alternative_name: list[str]
    """
    Alternative domain names.
    """

    fingerprint: str
    """
    Identifier (SHA-1) of the certificate.
    """

    status: CertificateStatus
    """
    Certificate status.
    """

    name: str
    """
    Certificate name.
    """

    zone: ScwZone
    """
    The zone the certificate is in.
    """

    srn: str
    """
    The SRN of the certificate.
    """

    not_valid_before: Optional[datetime] = None
    """
    Lower validity bound.
    """

    not_valid_after: Optional[datetime] = None
    """
    Upper validity bound.
    """

    lb: Optional[Lb] = None
    """
    Load Balancer object the certificate is attached to.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the certificate was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the certificate was last updated.
    """

    status_details: Optional[str] = None
    """
    Additional information about the certificate status (useful in case of certificate generation failure, for example).
    """


@dataclass
class AclAction:
    type_: AclActionType
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    redirect: Optional[AclActionRedirect] = None
    """
    Redirection parameters when using an ACL with a `redirect` action.
    """


@dataclass
class AclMatch:
    ip_subnet: list[str]
    """
    List of IPs or CIDR v4/v6 addresses to filter for from the client side.
    """

    ips_edge_services: bool
    """
    Defines whether Edge Services IPs should be matched. If set to `true`, restricts all connections except for Edge Services.
    """

    http_filter: AclHttpFilter
    """
    Type of HTTP filter to match. Extracts the request's URL path, which starts at the first slash and ends before the question mark (without the host part). Defines where to filter for the http_filter_value. Only supported for HTTP backends.
    """

    http_filter_value: list[str]
    """
    List of values to filter for.
    """

    invert: bool
    """
    Defines whether to invert the match condition. If set to `true`, the ACL carries out its action when the condition DOES NOT match.
    """

    http_filter_option: Optional[str] = None
    """
    Name of the HTTP header to filter on if `http_header_match` was selected in `http_filter`.
    """


@dataclass
class Frontend:
    id: str
    """
    Frontend ID.
    """

    name: str
    """
    Name of the frontend.
    """

    inbound_port: int
    """
    Port the frontend listens on.
    """

    certificate_ids: list[str]
    """
    List of SSL/TLS certificate IDs to bind to the frontend.
    """

    enable_http3: bool
    """
    Defines whether to enable HTTP/3 protocol on the frontend.
    """

    enable_access_logs: bool
    """
    Defines whether to enable access logs on the frontend.
    """

    zone: ScwZone
    """
    The zone the frontend is in.
    """

    srn: str
    """
    The SRN of the frontend.
    """

    backend: Optional[Backend] = None
    """
    Backend object the frontend is attached to.
    """

    lb: Optional[Lb] = None
    """
    Load Balancer object the frontend is attached to.
    """

    timeout_client: Optional[str] = None
    """
    Maximum allowed inactivity time on the client side.
    """

    certificate: Optional[Certificate] = None
    """
    Certificate, deprecated in favor of certificate_ids array.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the frontend was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the frontend was last updated.
    """

    connection_rate_limit: Optional[int] = 0
    """
    Rate limit for new connections established on this frontend. Use 0 value to disable, else value is connections per second.
    """


@dataclass
class LbPeer:
    lb_id: str
    """
    ID of the Load Balancer.
    """

    lb_zone: str
    """
    Availability Zone of the Load Balancer.
    """

    active: bool
    """
    Specifies if the Load Balancer is currently bearing the ip of the group.
    """


@dataclass
class PrivateNetworkDHCPConfig:
    ip_id: Optional[str] = None


@dataclass
class PrivateNetworkIpamConfig:
    pass


@dataclass
class PrivateNetworkStaticConfig:
    ip_address: Optional[list[str]] = field(default_factory=list)
    """
    Array of a local IP address for the Load Balancer on this Private Network.
    """


@dataclass
class RouteMatch:
    match_subdomains: bool
    """
    If true, all subdomains will match.
    """

    sni: Optional[str] = None

    host_header: Optional[str] = None

    path_begin: Optional[str] = None


@dataclass
class CreateCertificateRequestCustomCertificate:
    certificate_chain: str
    """
    Full PEM-formatted certificate, consisting of the entire certificate chain including public key, private key, and (optionally) Certificate Authorities.
    """


@dataclass
class CreateCertificateRequestLetsencryptConfig:
    common_name: str
    """
    Main domain name of certificate (this domain must exist and resolve to your Load Balancer IP address).
    """

    subject_alternative_name: list[str]
    """
    Alternative domain names (all domain names must exist and resolve to your Load Balancer IP address).
    """


@dataclass
class BackendServerStats:
    instance_id: str
    """
    ID of your Load Balancer's underlying Instance.
    """

    backend_id: str
    """
    Backend ID.
    """

    ip: str
    """
    IPv4 or IPv6 address of the backend server.
    """

    server_state: BackendServerStatsServerState
    """
    Server operational state (stopped/starting/running/stopping).
    """

    last_health_check_status: BackendServerStatsHealthCheckStatus
    """
    Last health check status (unknown/neutral/failed/passed/condpass).
    """

    server_state_changed_at: Optional[datetime] = None
    """
    Time since last operational change.
    """


@dataclass
class Acl:
    id: str
    """
    ACL ID.
    """

    name: str
    """
    ACL name.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    description: str
    """
    ACL description.
    """

    zone: ScwZone
    """
    The zone the ACL is in.
    """

    srn: str
    """
    The SRN of the ACL.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` & `http_filter_value` are required.
    """

    action: Optional[AclAction] = None
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    frontend: Optional[Frontend] = None
    """
    ACL is attached to this frontend object.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the ACL was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the ACL was last updated.
    """


@dataclass
class FailoverGroup:
    ipam_id: str
    """
    ID of the ipam which can be moved between the load balancers for failover.
    """

    lbs: list[LbPeer]
    """
    List of Load Balancers that are part of the group in which the ipam can move.
    """


@dataclass
class PrivateNetwork:
    ipam_ids: list[str]
    """
    IPAM IDs of the booked IP addresses.
    """

    private_network_id: str
    """
    Private Network ID.
    """

    private_network_srn: str
    """
    The SRN of the Private Network.
    """

    status: PrivateNetworkStatus
    """
    Status of Private Network connection.
    """

    lb: Optional[Lb] = None
    """
    Load Balancer object which is attached to the Private Network.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the Private Network was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the PN was last updated.
    """

    static_config: Optional[PrivateNetworkStaticConfig] = None

    dhcp_config: Optional[PrivateNetworkDHCPConfig] = None

    ipam_config: Optional[PrivateNetworkIpamConfig] = None


@dataclass
class LbType:
    name: str
    """
    Load Balancer commercial offer type name.
    """

    stock_status: LbTypeStock
    """
    Current stock status for a given Load Balancer type.
    """

    bandwidth: int
    """
    Maximum bandwidth for a given Load Balancer type.
    """

    multicloud: bool
    """
    Ability to handle backend servers outside Scaleway for a given Load Balancer type.
    """

    description: str
    """
    Load Balancer commercial offer type description.
    """

    zone: ScwZone
    """
    The zone the Load Balancer stock is in.
    """

    srn: str
    """
    The SRN of the Load Balancer offer type.
    """

    region: Optional[ScwRegion] = None
    """
    The region the Load Balancer stock is in.
    """


@dataclass
class Route:
    id: str
    """
    Route ID.
    """

    frontend_id: str
    """
    ID of the source frontend.
    """

    backend_id: str
    """
    ID of the target backend.
    """

    zone: ScwZone
    """
    The zone the route is in.
    """

    srn: str
    """
    The SRN of the route.
    """

    match: Optional[RouteMatch] = None
    """
    Object defining the match condition for a route to be applied. If an incoming client session matches the specified condition (i.e. it has a matching SNI value or HTTP Host header value), it will be passed to the target backend.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the route was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the route was last updated.
    """


@dataclass
class AclSpec:
    name: str
    """
    ACL name.
    """

    action: AclAction
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    description: str
    """
    ACL description.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` and `http_filter_value` are required.
    """


@dataclass
class AddBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses to add to backend servers.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class AttachPrivateNetworkRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    private_network_id: str
    """
    Private Network ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    ipam_ids: Optional[list[str]] = field(default_factory=list)
    """
    IPAM ID of a pre-reserved IP address to assign to the Load Balancer on this Private Network. In the future, it will be possible to specify multiple IPs in this field (IPv4 and IPv6), for now only one ID of an IPv4 address is expected. When null, a new private IP address is created for the Load Balancer on this Private Network.
    """

    static_config: Optional[PrivateNetworkStaticConfig] = None

    dhcp_config: Optional[PrivateNetworkDHCPConfig] = None

    ipam_config: Optional[PrivateNetworkIpamConfig] = None


@dataclass
class CreateAclRequest:
    """
    Add an ACL to a Load Balancer frontend.
    """

    frontend_id: str
    """
    Frontend ID to attach the ACL to.
    """

    action: AclAction
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    description: str
    """
    ACL description.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    ACL name.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` & `http_filter_value` are required.
    """


@dataclass
class CreateBackendRequest:
    forward_protocol: Protocol
    """
    Protocol to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port: int
    """
    Port to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port_algorithm: ForwardPortAlgorithm
    """
    Load balancing algorithm to be used when determining which backend server to forward new traffic to.
    """

    sticky_sessions: StickySessionsType
    """
    Defines whether to activate sticky sessions (binding a particular session to a particular backend server) and the method to use if so. None disables sticky sessions. Cookie-based uses an HTTP cookie TO stick a session to a backend server. Table-based uses the source (client) IP address to stick a session to a backend server.
    """

    sticky_sessions_cookie_name: str
    """
    Cookie name for cookie-based sticky sessions.
    """

    lb_id: str
    """
    Load Balancer ID.
    """

    health_check: HealthCheck
    """
    Object defining the health check to be carried out by the backend when checking the status and health of backend servers.
    """

    server_ip: list[str]
    """
    List of backend server IP addresses (IPv4 or IPv6) the backend should forward traffic to.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name for the backend.
    """

    send_proxy_v2: Optional[bool] = None
    """
    Deprecated in favor of proxy_protocol field.
    """

    timeout_server: Optional[str] = None
    """
    Maximum allowed time for a backend server to process a request.
    """

    timeout_connect: Optional[str] = None
    """
    Maximum allowed time for establishing a connection to a backend server.
    """

    timeout_tunnel: Optional[str] = None
    """
    Maximum allowed tunnel inactivity time after Websocket is established (takes precedence over client and server timeout).
    """

    on_marked_down_action: Optional[OnMarkedDownAction] = (
        OnMarkedDownAction.ON_MARKED_DOWN_ACTION_NONE
    )
    """
    Action to take when a backend server is marked as down.
    """

    proxy_protocol: Optional[ProxyProtocol] = ProxyProtocol.PROXY_PROTOCOL_UNKNOWN
    """
    Protocol to use between the Load Balancer and backend servers. Allows the backend servers to be informed of the client's real IP address. The PROXY protocol must be supported by the backend servers' software.
    """

    failover_host: Optional[str] = None
    """
    Scaleway Object Storage bucket website to be served as failover if all backend servers are down, e.g. failover-website.s3-website.fr-par.scw.cloud.
    """

    ssl_bridging: Optional[bool] = False
    """
    Defines whether to enable SSL bridging between the Load Balancer and backend servers.
    """

    ignore_ssl_server_verify: Optional[bool] = False
    """
    Defines whether the server certificate verification should be ignored.
    """

    redispatch_attempt_count: Optional[int] = 0
    """
    Whether to use another backend server on each attempt.
    """

    max_retries: Optional[int] = 0
    """
    Number of retries when a backend server connection failed.
    """

    max_connections: Optional[int] = 0
    """
    Maximum number of connections allowed per backend server.
    """

    timeout_queue: Optional[str] = None
    """
    Maximum time for a request to be left pending in queue when `max_connections` is reached.
    """

    host: Optional[str] = None
    """
    When connecting to backend servers, use this value as the HTTP Host header or TLS SNI. This allows routing to specific services on the backend server that are configured to respond to particular hostnames.
    """


@dataclass
class CreateCertificateRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name for the certificate.
    """

    letsencrypt: Optional[CreateCertificateRequestLetsencryptConfig] = None

    custom_certificate: Optional[CreateCertificateRequestCustomCertificate] = None


@dataclass
class CreateFrontendRequest:
    inbound_port: int
    """
    Port the frontend should listen on.
    """

    lb_id: str
    """
    Load Balancer ID (ID of the Load Balancer to attach the frontend to).
    """

    backend_id: str
    """
    Backend ID (ID of the backend the frontend should pass traffic to).
    """

    enable_http3: bool
    """
    Defines whether to enable HTTP/3 protocol on the frontend.
    """

    enable_access_logs: bool
    """
    Defines whether to enable access logs on the frontend.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name for the frontend.
    """

    timeout_client: Optional[str] = None
    """
    Maximum allowed inactivity time on the client side.
    """

    certificate_id: Optional[str] = None
    """
    Certificate ID, deprecated in favor of certificate_ids array.
    """

    certificate_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of SSL/TLS certificate IDs to bind to the frontend.
    """

    connection_rate_limit: Optional[int] = 0
    """
    Rate limit for new connections established on this frontend. Use 0 value to disable, else value is connections per second.
    """


@dataclass
class CreateIpRequest:
    is_ipv6: bool
    """
    If true, creates a Flexible IP with an ipv6 address.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    reverse: Optional[str] = None
    """
    Reverse DNS (domain name) for the IP address.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the IP.
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None


@dataclass
class CreateLbRequest:
    description: str
    """
    Description for the Load Balancer.
    """

    type_: str
    """
    Load Balancer commercial offer type. Use the Load Balancer types endpoint to retrieve a list of available offer types.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name for the Load Balancer.
    """

    ip_id: Optional[str] = None
    """
    ID of an existing flexible IP address to attach to the Load Balancer.
    """

    assign_flexible_ip: Optional[bool] = False
    """
    Defines whether to automatically assign a flexible public IP to the Load Balancer. Default value is `true` (assign).
    """

    assign_flexible_ipv6: Optional[bool] = False
    """
    Defines whether to automatically assign a flexible public IPv6 to the Load Balancer. Default value is `false` (do not assign).
    """

    ip_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of IP IDs to attach to the Load Balancer.
    """

    ipam_ip_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of IPAM IP IDs to attach to the Load Balancer.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the Load Balancer.
    """

    ssl_compatibility_level: Optional[SSLCompatibilityLevel] = (
        SSLCompatibilityLevel.SSL_COMPATIBILITY_LEVEL_UNKNOWN
    )
    """
    Determines the minimal SSL version which needs to be supported on the client side, in an SSL/TLS offloading context. Intermediate is suitable for general-purpose servers with a variety of clients, recommended for almost all systems (>= TLS1.2). Modern is suitable for services with clients that support TLS 1.3 and do not need backward compatibility (= TLS1.3). Old is compatible with a small number of very old clients and should be used only as a last resort (>= TLS1.0).
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None


@dataclass
class CreateRouteRequest:
    frontend_id: str
    """
    ID of the source frontend to create the route on.
    """

    backend_id: str
    """
    ID of the target backend for the route.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    match: Optional[RouteMatch] = None
    """
    Object defining the match condition for a route to be applied. If an incoming client session matches the specified condition (i.e. it has a matching SNI value or HTTP Host header value), it will be passed to the target backend.
    """


@dataclass
class CreateSubscriberRequest:
    """
    Create a new alert subscriber (webhook or email).
    """

    name: str
    """
    Subscriber name.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None

    email_config: Optional[SubscriberEmailConfig] = None

    webhook_config: Optional[SubscriberWebhookConfig] = None


@dataclass
class DeleteAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteBackendRequest:
    backend_id: str
    """
    ID of the backend to delete.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteFrontendRequest:
    frontend_id: str
    """
    ID of the frontend to delete.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteLbRequest:
    lb_id: str
    """
    ID of the Load Balancer to delete.
    """

    release_ip: bool
    """
    Defines whether the Load Balancer's flexible IP should be deleted. Set to true to release the flexible IP, or false to keep it available in your account for future Load Balancers. This flag only works for Flexible IPs; IPAM IPs are only detached regardless.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    migrate_flexip_to_ipam: Optional[bool] = False
    """
    If true and one or several ips of the LB are legacy flexible IP, they will be migrated to IPAM, free to use in other Scaleway products.
    """


@dataclass
class DeleteRouteRequest:
    route_id: str
    """
    Route ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DetachPrivateNetworkRequest:
    lb_id: str
    """
    Load balancer ID.
    """

    private_network_id: str
    """
    Set your instance private network id.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetBackendRequest:
    backend_id: str
    """
    Backend ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetFrontendRequest:
    frontend_id: str
    """
    Frontend ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetLbStatsRequest:
    """
    Get Load Balancer stats.
    """

    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    backend_id: Optional[str] = None
    """
    ID of the backend.
    """


@dataclass
class GetRouteRequest:
    route_id: str
    """
    Route ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class LbStats:
    backend_servers_stats: list[BackendServerStats]
    """
    List of objects containing Load Balancer statistics.
    """


@dataclass
class ListAclResponse:
    acls: list[Acl]
    """
    List of ACL objects.
    """

    total_count: int
    """
    The total number of objects.
    """


@dataclass
class ListAclsRequest:
    frontend_id: str
    """
    Frontend ID (ACLs attached to this frontend will be returned in the response).
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    order_by: Optional[ListAclRequestOrderBy] = ListAclRequestOrderBy.CREATED_AT_ASC
    """
    Sort order of ACLs in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of ACLs to return.
    """

    name: Optional[str] = None
    """
    ACL name to filter for.
    """


@dataclass
class ListBackendStatsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of items to return.
    """

    backend_id: Optional[str] = None
    """
    ID of the backend.
    """


@dataclass
class ListBackendStatsResponse:
    backend_servers_stats: list[BackendServerStats]
    """
    List of objects containing backend server statistics.
    """

    total_count: int
    """
    The total number of objects.
    """


@dataclass
class ListBackendsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name of the backend to filter for.
    """

    order_by: Optional[ListBackendsRequestOrderBy] = (
        ListBackendsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of backends in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of backends to return.
    """


@dataclass
class ListBackendsResponse:
    backends: list[Backend]
    """
    List of backend objects of a given Load Balancer.
    """

    total_count: int
    """
    Total count of backend objects, without pagination.
    """


@dataclass
class ListCertificatesRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    order_by: Optional[ListCertificatesRequestOrderBy] = (
        ListCertificatesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of certificates in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of certificates to return.
    """

    name: Optional[str] = None
    """
    Certificate name to filter for, only certificates of this name will be returned.
    """


@dataclass
class ListCertificatesResponse:
    certificates: list[Certificate]
    """
    List of certificate objects.
    """

    total_count: int
    """
    The total number of objects.
    """


@dataclass
class ListFailoverGroupsResponse:
    failover_groups: list[FailoverGroup]
    total_count: int


@dataclass
class ListFrontendsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Name of the frontend to filter for.
    """

    order_by: Optional[ListFrontendsRequestOrderBy] = (
        ListFrontendsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of frontends in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of frontends to return.
    """


@dataclass
class ListFrontendsResponse:
    frontends: list[Frontend]
    """
    List of frontend objects of a given Load Balancer.
    """

    total_count: int
    """
    Total count of frontend objects, without pagination.
    """


@dataclass
class ListIPsRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of IP addresses to return.
    """

    ip_address: Optional[str] = None
    """
    IP address to filter for.
    """

    organization_id: Optional[str] = None
    """
    Organization ID to filter for, only Load Balancer IP addresses from this Organization will be returned.
    """

    project_id: Optional[str] = None
    """
    Project ID to filter for, only Load Balancer IP addresses from this Project will be returned.
    """

    ip_type: Optional[ListIpsRequestIpType] = ListIpsRequestIpType.ALL
    """
    IP type to filter for.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    Tag to filter for, only IPs with one or more matching tags will be returned.
    """

    attached: Optional[bool] = False
    """
    Defines whether to filter only for Flexible IPs which are attached to a Load Balancer.
    """


@dataclass
class ListIpsResponse:
    ips: list[Ip]
    """
    List of IP address objects.
    """

    total_count: int
    """
    Total count of IP address objects, without pagination.
    """


@dataclass
class ListLbPrivateNetworksRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    order_by: Optional[ListPrivateNetworksRequestOrderBy] = (
        ListPrivateNetworksRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of Private Network objects in the response.
    """

    page_size: Optional[int] = 0
    """
    Number of objects to return.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """


@dataclass
class ListLbPrivateNetworksResponse:
    private_network: list[PrivateNetwork]
    """
    List of Private Network objects attached to the Load Balancer.
    """

    total_count: int
    """
    Total number of objects in the response.
    """


@dataclass
class ListLbTypesRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of items to return.
    """


@dataclass
class ListLbTypesResponse:
    lb_types: list[LbType]
    """
    List of Load Balancer commercial offer type objects.
    """

    total_count: int
    """
    Total number of Load Balancer offer type objects.
    """


@dataclass
class ListLbsRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    name: Optional[str] = None
    """
    Load Balancer name to filter for.
    """

    order_by: Optional[ListLbsRequestOrderBy] = ListLbsRequestOrderBy.CREATED_AT_ASC
    """
    Sort order of Load Balancers in the response.
    """

    page_size: Optional[int] = 0
    """
    Number of Load Balancers to return.
    """

    page: Optional[int] = 0
    """
    Page number to return, from the paginated results.
    """

    organization_id: Optional[str] = None
    """
    Organization ID to filter for, only Load Balancers from this Organization will be returned.
    """

    project_id: Optional[str] = None
    """
    Project ID to filter for, only Load Balancers from this Project will be returned.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    Filter by tag, only Load Balancers with one or more matching tags will be returned.
    """

    lb_ids: Optional[list[str]] = field(default_factory=list)
    """
    Filter by lb_ids, only Load Balancers with these IDs will be returned.
    """


@dataclass
class ListLbsResponse:
    lbs: list[Lb]
    """
    List of Load Balancer objects.
    """

    total_count: int
    """
    The total number of Load Balancer objects.
    """


@dataclass
class ListRoutesRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    order_by: Optional[ListRoutesRequestOrderBy] = (
        ListRoutesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of routes in the response.
    """

    page_size: Optional[int] = 0
    """
    The number of route objects to return.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    frontend_id: Optional[str] = None
    """
    Frontend ID to filter for, only Routes from this Frontend will be returned.
    """


@dataclass
class ListRoutesResponse:
    routes: list[Route]
    """
    List of route objects.
    """

    total_count: int
    """
    The total number of route objects.
    """


@dataclass
class ListSubscriberRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    order_by: Optional[ListSubscriberRequestOrderBy] = (
        ListSubscriberRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of subscribers in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of items to return.
    """

    name: Optional[str] = None
    """
    Subscriber name to search for.
    """

    organization_id: Optional[str] = None
    """
    Filter subscribers by Organization ID.
    """

    project_id: Optional[str] = None
    """
    Filter subscribers by Project ID.
    """


@dataclass
class ListSubscriberResponse:
    subscribers: list[Subscriber]
    """
    List of subscriber objects.
    """

    total_count: int
    """
    The total number of objects.
    """


@dataclass
class MigrateLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    type_: str
    """
    Load Balancer type to migrate to (use the List all Load Balancer offer types endpoint to get a list of available offer types).
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class ReleaseIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class RemoveBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses to remove from backend servers.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class SetAclsResponse:
    acls: list[Acl]
    """
    List of ACL objects.
    """

    total_count: int
    """
    The total number of ACL objects.
    """


@dataclass
class SetBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses for backend servers. Any other existing backend servers will be removed.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class SubscribeToLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    subscriber_id: str
    """
    Subscriber ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class UnsubscribeFromLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class UpdateAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    name: str
    """
    ACL name.
    """

    action: AclAction
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` & `http_filter_value` are required.
    """

    description: Optional[str] = None
    """
    ACL description.
    """


@dataclass
class UpdateBackendRequest:
    backend_id: str
    """
    Backend ID.
    """

    name: str
    """
    Backend name.
    """

    forward_protocol: Protocol
    """
    Protocol to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port: int
    """
    Port to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port_algorithm: ForwardPortAlgorithm
    """
    Load balancing algorithm to be used when determining which backend server to forward new traffic to.
    """

    sticky_sessions: StickySessionsType
    """
    Defines whether to activate sticky sessions (binding a particular session to a particular backend server) and the method to use if so. None disables sticky sessions. Cookie-based uses an HTTP cookie to stick a session to a backend server. Table-based uses the source (client) IP address to stick a session to a backend server.
    """

    sticky_sessions_cookie_name: str
    """
    Cookie name for cookie-based sticky sessions.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    send_proxy_v2: Optional[bool] = None
    """
    Deprecated in favor of proxy_protocol field.
    """

    timeout_server: Optional[str] = None
    """
    Maximum allowed time for a backend server to process a request.
    """

    timeout_connect: Optional[str] = None
    """
    Maximum allowed time for establishing a connection to a backend server.
    """

    timeout_tunnel: Optional[str] = None
    """
    Maximum allowed tunnel inactivity time after Websocket is established (takes precedence over client and server timeout).
    """

    on_marked_down_action: Optional[OnMarkedDownAction] = (
        OnMarkedDownAction.ON_MARKED_DOWN_ACTION_NONE
    )
    """
    Action to take when a backend server is marked as down.
    """

    proxy_protocol: Optional[ProxyProtocol] = ProxyProtocol.PROXY_PROTOCOL_UNKNOWN
    """
    Protocol to use between the Load Balancer and backend servers. Allows the backend servers to be informed of the client's real IP address. The PROXY protocol must be supported by the backend servers' software.
    """

    failover_host: Optional[str] = None
    """
    Scaleway Object Storage bucket website to be served as failover if all backend servers are down, e.g. failover-website.s3-website.fr-par.scw.cloud.
    """

    ssl_bridging: Optional[bool] = False
    """
    Defines whether to enable SSL bridging between the Load Balancer and backend servers.
    """

    ignore_ssl_server_verify: Optional[bool] = False
    """
    Defines whether the server certificate verification should be ignored.
    """

    redispatch_attempt_count: Optional[int] = 0
    """
    Whether to use another backend server on each attempt.
    """

    max_retries: Optional[int] = 0
    """
    Number of retries when a backend server connection failed.
    """

    max_connections: Optional[int] = 0
    """
    Maximum number of connections allowed per backend server.
    """

    timeout_queue: Optional[str] = None
    """
    Maximum time for a request to be left pending in queue when `max_connections` is reached.
    """

    host: Optional[str] = None
    """
    When connecting to backend servers, use this value as the HTTP Host header or TLS SNI. This allows routing to specific services on the backend server that are configured to respond to particular hostnames.
    """


@dataclass
class UpdateCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    name: str
    """
    Certificate name.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class UpdateFrontendRequest:
    frontend_id: str
    """
    Frontend ID.
    """

    name: str
    """
    Frontend name.
    """

    inbound_port: int
    """
    Port the frontend should listen on.
    """

    backend_id: str
    """
    Backend ID (ID of the backend the frontend should pass traffic to).
    """

    enable_http3: bool
    """
    Defines whether to enable HTTP/3 protocol on the frontend.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    timeout_client: Optional[str] = None
    """
    Maximum allowed inactivity time on the client side.
    """

    certificate_id: Optional[str] = None
    """
    Certificate ID, deprecated in favor of certificate_ids array.
    """

    certificate_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of SSL/TLS certificate IDs to bind to the frontend.
    """

    connection_rate_limit: Optional[int] = 0
    """
    Rate limit for new connections established on this frontend. Use 0 value to disable, else value is connections per second.
    """

    enable_access_logs: Optional[bool] = False
    """
    Defines whether to enable access logs on the frontend.
    """


@dataclass
class UpdateHealthCheckRequest:
    port: int
    """
    Port to use for the backend server health check.
    """

    check_max_retries: int
    """
    Number of consecutive unsuccessful health checks after which the server will be considered dead.
    """

    backend_id: str
    """
    Backend ID.
    """

    check_send_proxy: bool
    """
    Defines whether proxy protocol should be activated for the health check.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks.
    """

    check_timeout: Optional[str] = None
    """
    Maximum time a backend server has to reply to the health check.
    """

    transient_check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks when a backend server is in a transient state (going UP or DOWN).
    """

    tcp_config: Optional[HealthCheckTcpConfig] = None

    mysql_config: Optional[HealthCheckMysqlConfig] = None

    pgsql_config: Optional[HealthCheckPgsqlConfig] = None

    ldap_config: Optional[HealthCheckLdapConfig] = None

    redis_config: Optional[HealthCheckRedisConfig] = None

    http_config: Optional[HealthCheckHttpConfig] = None

    https_config: Optional[HealthCheckHttpsConfig] = None


@dataclass
class UpdateIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    reverse: Optional[str] = None
    """
    Reverse DNS (domain name) for the IP address.
    """

    lb_id: Optional[str] = None
    """
    ID of the server on which to attach the flexible IP.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the IP.
    """


@dataclass
class UpdateLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    name: str
    """
    Load Balancer name.
    """

    description: str
    """
    Load Balancer description.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the Load Balancer.
    """

    ssl_compatibility_level: Optional[SSLCompatibilityLevel] = (
        SSLCompatibilityLevel.SSL_COMPATIBILITY_LEVEL_UNKNOWN
    )
    """
    Determines the minimal SSL version which needs to be supported on the client side, in an SSL/TLS offloading context. Intermediate is suitable for general-purpose servers with a variety of clients, recommended for almost all systems (>= TLS1.2). Modern is suitable for services with clients that support TLS 1.3 and do not need backward compatibility (= TLS1.3). Old is compatible with a small number of very old clients and should be used only as a last resort (>= TLS1.0).
    """


@dataclass
class UpdateRouteRequest:
    route_id: str
    """
    Route ID.
    """

    backend_id: str
    """
    ID of the target backend for the route.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    match: Optional[RouteMatch] = None
    """
    Object defining the match condition for a route to be applied. If an incoming client session matches the specified condition (i.e. it has a matching SNI value or HTTP Host header value), it will be passed to the target backend.
    """


@dataclass
class UpdateSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    name: str
    """
    Subscriber name.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    email_config: Optional[SubscriberEmailConfig] = None

    webhook_config: Optional[SubscriberWebhookConfig] = None


@dataclass
class ZonedApiAddBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses to add to backend servers.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiAttachIpamIPRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    ipam_ip_ids: list[str]
    """
    ID of an IPAM IP address to attach to the Load Balancer.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiAttachPrivateNetworkRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    private_network_id: str
    """
    Private Network ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    ipam_ids: Optional[list[str]] = field(default_factory=list)
    """
    IPAM ID of a pre-reserved IP address to assign to the Load Balancer on this Private Network. In the future, it will be possible to specify multiple IPs in this field (IPv4 and IPv6), for now only one ID of an IPv4 address is expected. When null, a new private IP address is created for the Load Balancer on this Private Network.
    """

    static_config: Optional[PrivateNetworkStaticConfig] = None

    dhcp_config: Optional[PrivateNetworkDHCPConfig] = None

    ipam_config: Optional[PrivateNetworkIpamConfig] = None


@dataclass
class ZonedApiCreateAclRequest:
    """
    Add an ACL to a Load Balancer frontend.
    """

    frontend_id: str
    """
    Frontend ID to attach the ACL to.
    """

    action: AclAction
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    description: str
    """
    ACL description.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    ACL name.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` & `http_filter_value` are required.
    """


@dataclass
class ZonedApiCreateBackendRequest:
    forward_protocol: Protocol
    """
    Protocol to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port: int
    """
    Port to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port_algorithm: ForwardPortAlgorithm
    """
    Load balancing algorithm to be used when determining which backend server to forward new traffic to.
    """

    sticky_sessions: StickySessionsType
    """
    Defines whether to activate sticky sessions (binding a particular session to a particular backend server) and the method to use if so. None disables sticky sessions. Cookie-based uses an HTTP cookie TO stick a session to a backend server. Table-based uses the source (client) IP address to stick a session to a backend server.
    """

    sticky_sessions_cookie_name: str
    """
    Cookie name for cookie-based sticky sessions.
    """

    lb_id: str
    """
    Load Balancer ID.
    """

    health_check: HealthCheck
    """
    Object defining the health check to be carried out by the backend when checking the status and health of backend servers.
    """

    server_ip: list[str]
    """
    List of backend server IP addresses (IPv4 or IPv6) the backend should forward traffic to.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name for the backend.
    """

    send_proxy_v2: Optional[bool] = None
    """
    Deprecated in favor of proxy_protocol field.
    """

    timeout_server: Optional[str] = None
    """
    Maximum allowed time for a backend server to process a request.
    """

    timeout_connect: Optional[str] = None
    """
    Maximum allowed time for establishing a connection to a backend server.
    """

    timeout_tunnel: Optional[str] = None
    """
    Maximum allowed tunnel inactivity time after Websocket is established (takes precedence over client and server timeout).
    """

    on_marked_down_action: Optional[OnMarkedDownAction] = (
        OnMarkedDownAction.ON_MARKED_DOWN_ACTION_NONE
    )
    """
    Action to take when a backend server is marked as down.
    """

    proxy_protocol: Optional[ProxyProtocol] = ProxyProtocol.PROXY_PROTOCOL_UNKNOWN
    """
    Protocol to use between the Load Balancer and backend servers. Allows the backend servers to be informed of the client's real IP address. The PROXY protocol must be supported by the backend servers' software.
    """

    failover_host: Optional[str] = None
    """
    Scaleway Object Storage bucket website to be served as failover if all backend servers are down, e.g. failover-website.s3-website.fr-par.scw.cloud.
    """

    ssl_bridging: Optional[bool] = False
    """
    Defines whether to enable SSL bridging between the Load Balancer and backend servers.
    """

    ignore_ssl_server_verify: Optional[bool] = False
    """
    Defines whether the server certificate verification should be ignored.
    """

    redispatch_attempt_count: Optional[int] = 0
    """
    Whether to use another backend server on each attempt.
    """

    max_retries: Optional[int] = 0
    """
    Number of retries when a backend server connection failed.
    """

    max_connections: Optional[int] = 0
    """
    Maximum number of connections allowed per backend server.
    """

    timeout_queue: Optional[str] = None
    """
    Maximum time for a request to be left pending in queue when `max_connections` is reached.
    """

    host: Optional[str] = None
    """
    When connecting to backend servers, use this value as the HTTP Host header or TLS SNI. This allows routing to specific services on the backend server that are configured to respond to particular hostnames.
    """


@dataclass
class ZonedApiCreateCertificateRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name for the certificate.
    """

    letsencrypt: Optional[CreateCertificateRequestLetsencryptConfig] = None

    custom_certificate: Optional[CreateCertificateRequestCustomCertificate] = None


@dataclass
class ZonedApiCreateFrontendRequest:
    inbound_port: int
    """
    Port the frontend should listen on.
    """

    lb_id: str
    """
    Load Balancer ID (ID of the Load Balancer to attach the frontend to).
    """

    backend_id: str
    """
    Backend ID (ID of the backend the frontend should pass traffic to).
    """

    enable_http3: bool
    """
    Defines whether to enable HTTP/3 protocol on the frontend.
    """

    enable_access_logs: bool
    """
    Defines whether to enable access logs on the frontend.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name for the frontend.
    """

    timeout_client: Optional[str] = None
    """
    Maximum allowed inactivity time on the client side.
    """

    certificate_id: Optional[str] = None
    """
    Certificate ID, deprecated in favor of certificate_ids array.
    """

    certificate_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of SSL/TLS certificate IDs to bind to the frontend.
    """

    connection_rate_limit: Optional[int] = 0
    """
    Rate limit for new connections established on this frontend. Use 0 value to disable, else value is connections per second.
    """


@dataclass
class ZonedApiCreateIpRequest:
    is_ipv6: bool
    """
    If true, creates a Flexible IP with an ipv6 address.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    reverse: Optional[str] = None
    """
    Reverse DNS (domain name) for the IP address.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the IP.
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None


@dataclass
class ZonedApiCreateLbRequest:
    description: str
    """
    Description for the Load Balancer.
    """

    type_: str
    """
    Load Balancer commercial offer type. Use the Load Balancer types endpoint to retrieve a list of available offer types.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name for the Load Balancer.
    """

    ip_id: Optional[str] = None
    """
    ID of an existing flexible IP address to attach to the Load Balancer.
    """

    assign_flexible_ip: Optional[bool] = False
    """
    Defines whether to automatically assign a flexible public IP to the Load Balancer. Default value is `true` (assign).
    """

    assign_flexible_ipv6: Optional[bool] = False
    """
    Defines whether to automatically assign a flexible public IPv6 to the Load Balancer. Default value is `false` (do not assign).
    """

    ip_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of IP IDs to attach to the Load Balancer.
    """

    ipam_ip_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of IPAM IP IDs to attach to the Load Balancer.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the Load Balancer.
    """

    ssl_compatibility_level: Optional[SSLCompatibilityLevel] = (
        SSLCompatibilityLevel.SSL_COMPATIBILITY_LEVEL_UNKNOWN
    )
    """
    Determines the minimal SSL version which needs to be supported on the client side, in an SSL/TLS offloading context. Intermediate is suitable for general-purpose servers with a variety of clients, recommended for almost all systems (>= TLS1.2). Modern is suitable for services with clients that support TLS 1.3 and do not need backward compatibility (= TLS1.3). Old is compatible with a small number of very old clients and should be used only as a last resort (>= TLS1.0).
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None


@dataclass
class ZonedApiCreateRouteRequest:
    frontend_id: str
    """
    ID of the source frontend to create the route on.
    """

    backend_id: str
    """
    ID of the target backend for the route.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    match: Optional[RouteMatch] = None
    """
    Object defining the match condition for a route to be applied. If an incoming client session matches the specified condition (i.e. it has a matching SNI value or HTTP Host header value), it will be passed to the target backend.
    """


@dataclass
class ZonedApiCreateSubscriberRequest:
    """
    Create a new alert subscriber (webhook or email).
    """

    name: str
    """
    Subscriber name.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None

    email_config: Optional[SubscriberEmailConfig] = None

    webhook_config: Optional[SubscriberWebhookConfig] = None


@dataclass
class ZonedApiDeleteAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDeleteBackendRequest:
    backend_id: str
    """
    ID of the backend to delete.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDeleteCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDeleteFrontendRequest:
    frontend_id: str
    """
    ID of the frontend to delete.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDeleteLbRequest:
    lb_id: str
    """
    ID of the Load Balancer to delete.
    """

    release_ip: bool
    """
    Defines whether the Load Balancer's flexible IP should be deleted. Set to true to release the flexible IP, or false to keep it available in your account for future Load Balancers. This flag only works for Flexible IPs; IPAM IPs are only detached regardless.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    migrate_flexip_to_ipam: Optional[bool] = False
    """
    If true and one or several ips of the LB are legacy flexible IP, they will be migrated to IPAM, free to use in other Scaleway products.
    """


@dataclass
class ZonedApiDeleteRouteRequest:
    route_id: str
    """
    Route ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDeleteSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiDetachPrivateNetworkRequest:
    lb_id: str
    """
    Load balancer ID.
    """

    private_network_id: str
    """
    Set your instance private network id.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetBackendRequest:
    backend_id: str
    """
    Backend ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetFrontendRequest:
    frontend_id: str
    """
    Frontend ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetLbStatsRequest:
    """
    Get Load Balancer stats.
    """

    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    backend_id: Optional[str] = None
    """
    ID of the backend.
    """


@dataclass
class ZonedApiGetRouteRequest:
    route_id: str
    """
    Route ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiGetSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiListAclsRequest:
    frontend_id: str
    """
    Frontend ID (ACLs attached to this frontend will be returned in the response).
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListAclRequestOrderBy] = ListAclRequestOrderBy.CREATED_AT_ASC
    """
    Sort order of ACLs in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of ACLs to return.
    """

    name: Optional[str] = None
    """
    ACL name to filter for.
    """


@dataclass
class ZonedApiListBackendStatsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of items to return.
    """

    backend_id: Optional[str] = None
    """
    ID of the backend.
    """


@dataclass
class ZonedApiListBackendsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name of the backend to filter for.
    """

    order_by: Optional[ListBackendsRequestOrderBy] = (
        ListBackendsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of backends in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of backends to return.
    """


@dataclass
class ZonedApiListCertificatesRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListCertificatesRequestOrderBy] = (
        ListCertificatesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of certificates in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of certificates to return.
    """

    name: Optional[str] = None
    """
    Certificate name to filter for, only certificates of this name will be returned.
    """


@dataclass
class ZonedApiListFailoverGroupsRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListFailoverGroupsRequestOrderBy] = (
        ListFailoverGroupsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of failover groups in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of groups to return.
    """

    project_id: Optional[str] = None
    """
    Scaleway Project ID to filter for.
    """

    lb_id: Optional[str] = None
    """
    Load Balancer ID to filter for.
    """

    ipam_id: Optional[str] = None
    """
    Ipam ID to filter for.
    """


@dataclass
class ZonedApiListFrontendsRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Name of the frontend to filter for.
    """

    order_by: Optional[ListFrontendsRequestOrderBy] = (
        ListFrontendsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of frontends in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of frontends to return.
    """


@dataclass
class ZonedApiListIPsRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Number of IP addresses to return.
    """

    ip_address: Optional[str] = None
    """
    IP address to filter for.
    """

    organization_id: Optional[str] = None
    """
    Organization ID to filter for, only Load Balancer IP addresses from this Organization will be returned.
    """

    project_id: Optional[str] = None
    """
    Project ID to filter for, only Load Balancer IP addresses from this Project will be returned.
    """

    ip_type: Optional[ListIpsRequestIpType] = ListIpsRequestIpType.ALL
    """
    IP type to filter for.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    Tag to filter for, only IPs with one or more matching tags will be returned.
    """

    attached: Optional[bool] = False
    """
    Defines whether to filter only for Flexible IPs which are attached to a Load Balancer.
    """


@dataclass
class ZonedApiListLbPrivateNetworksRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListPrivateNetworksRequestOrderBy] = (
        ListPrivateNetworksRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of Private Network objects in the response.
    """

    page_size: Optional[int] = 0
    """
    Number of objects to return.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """


@dataclass
class ZonedApiListLbTypesRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of items to return.
    """


@dataclass
class ZonedApiListLbsRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    name: Optional[str] = None
    """
    Load Balancer name to filter for.
    """

    order_by: Optional[ListLbsRequestOrderBy] = ListLbsRequestOrderBy.CREATED_AT_ASC
    """
    Sort order of Load Balancers in the response.
    """

    page_size: Optional[int] = 0
    """
    Number of Load Balancers to return.
    """

    page: Optional[int] = 0
    """
    Page number to return, from the paginated results.
    """

    organization_id: Optional[str] = None
    """
    Organization ID to filter for, only Load Balancers from this Organization will be returned.
    """

    project_id: Optional[str] = None
    """
    Project ID to filter for, only Load Balancers from this Project will be returned.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    Filter by tag, only Load Balancers with one or more matching tags will be returned.
    """

    lb_ids: Optional[list[str]] = field(default_factory=list)
    """
    Filter by lb_ids, only Load Balancers with these IDs will be returned.
    """


@dataclass
class ZonedApiListRoutesRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListRoutesRequestOrderBy] = (
        ListRoutesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of routes in the response.
    """

    page_size: Optional[int] = 0
    """
    The number of route objects to return.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    frontend_id: Optional[str] = None
    """
    Frontend ID to filter for, only Routes from this Frontend will be returned.
    """


@dataclass
class ZonedApiListSubscriberRequest:
    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    order_by: Optional[ListSubscriberRequestOrderBy] = (
        ListSubscriberRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of subscribers in the response.
    """

    page: Optional[int] = 0
    """
    The page number to return, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    The number of items to return.
    """

    name: Optional[str] = None
    """
    Subscriber name to search for.
    """

    organization_id: Optional[str] = None
    """
    Filter subscribers by Organization ID.
    """

    project_id: Optional[str] = None
    """
    Filter subscribers by Project ID.
    """


@dataclass
class ZonedApiMigrateLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    type_: str
    """
    Load Balancer type to migrate to (use the List all Load Balancer offer types endpoint to get a list of available offer types).
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiMoveRegionalIpamIPRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    ipam_id: str
    """
    Ipam ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiReleaseIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiRemoveBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses to remove from backend servers.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiSetAclsRequest:
    acls: list[AclSpec]
    """
    List of ACLs for this frontend. Any other existing ACLs on this frontend will be removed.
    """

    frontend_id: str
    """
    Frontend ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiSetBackendServersRequest:
    backend_id: str
    """
    Backend ID.
    """

    server_ip: list[str]
    """
    List of IP addresses for backend servers. Any other existing backend servers will be removed.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiSubscribeToLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    subscriber_id: str
    """
    Subscriber ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiTransferToIpamRequest:
    ip_id: str
    """
    ID of the LB Flexible IP to transfer to IPAM.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiUnsubscribeFromLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiUpdateAclRequest:
    acl_id: str
    """
    ACL ID.
    """

    name: str
    """
    ACL name.
    """

    action: AclAction
    """
    Action to take when incoming traffic matches an ACL filter.
    """

    index: int
    """
    Priority of this ACL (ACLs are applied in ascending order, 0 is the first ACL executed).
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    match: Optional[AclMatch] = None
    """
    ACL match filter object. One of `ip_subnet`, `ips_edge_services` or `http_filter` & `http_filter_value` are required.
    """

    description: Optional[str] = None
    """
    ACL description.
    """


@dataclass
class ZonedApiUpdateBackendRequest:
    backend_id: str
    """
    Backend ID.
    """

    name: str
    """
    Backend name.
    """

    forward_protocol: Protocol
    """
    Protocol to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port: int
    """
    Port to be used by the backend when forwarding traffic to backend servers.
    """

    forward_port_algorithm: ForwardPortAlgorithm
    """
    Load balancing algorithm to be used when determining which backend server to forward new traffic to.
    """

    sticky_sessions: StickySessionsType
    """
    Defines whether to activate sticky sessions (binding a particular session to a particular backend server) and the method to use if so. None disables sticky sessions. Cookie-based uses an HTTP cookie to stick a session to a backend server. Table-based uses the source (client) IP address to stick a session to a backend server.
    """

    sticky_sessions_cookie_name: str
    """
    Cookie name for cookie-based sticky sessions.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    send_proxy_v2: Optional[bool] = None
    """
    Deprecated in favor of proxy_protocol field.
    """

    timeout_server: Optional[str] = None
    """
    Maximum allowed time for a backend server to process a request.
    """

    timeout_connect: Optional[str] = None
    """
    Maximum allowed time for establishing a connection to a backend server.
    """

    timeout_tunnel: Optional[str] = None
    """
    Maximum allowed tunnel inactivity time after Websocket is established (takes precedence over client and server timeout).
    """

    on_marked_down_action: Optional[OnMarkedDownAction] = (
        OnMarkedDownAction.ON_MARKED_DOWN_ACTION_NONE
    )
    """
    Action to take when a backend server is marked as down.
    """

    proxy_protocol: Optional[ProxyProtocol] = ProxyProtocol.PROXY_PROTOCOL_UNKNOWN
    """
    Protocol to use between the Load Balancer and backend servers. Allows the backend servers to be informed of the client's real IP address. The PROXY protocol must be supported by the backend servers' software.
    """

    failover_host: Optional[str] = None
    """
    Scaleway Object Storage bucket website to be served as failover if all backend servers are down, e.g. failover-website.s3-website.fr-par.scw.cloud.
    """

    ssl_bridging: Optional[bool] = False
    """
    Defines whether to enable SSL bridging between the Load Balancer and backend servers.
    """

    ignore_ssl_server_verify: Optional[bool] = False
    """
    Defines whether the server certificate verification should be ignored.
    """

    redispatch_attempt_count: Optional[int] = 0
    """
    Whether to use another backend server on each attempt.
    """

    max_retries: Optional[int] = 0
    """
    Number of retries when a backend server connection failed.
    """

    max_connections: Optional[int] = 0
    """
    Maximum number of connections allowed per backend server.
    """

    timeout_queue: Optional[str] = None
    """
    Maximum time for a request to be left pending in queue when `max_connections` is reached.
    """

    host: Optional[str] = None
    """
    When connecting to backend servers, use this value as the HTTP Host header or TLS SNI. This allows routing to specific services on the backend server that are configured to respond to particular hostnames.
    """


@dataclass
class ZonedApiUpdateCertificateRequest:
    certificate_id: str
    """
    Certificate ID.
    """

    name: str
    """
    Certificate name.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """


@dataclass
class ZonedApiUpdateFrontendRequest:
    frontend_id: str
    """
    Frontend ID.
    """

    name: str
    """
    Frontend name.
    """

    inbound_port: int
    """
    Port the frontend should listen on.
    """

    backend_id: str
    """
    Backend ID (ID of the backend the frontend should pass traffic to).
    """

    enable_http3: bool
    """
    Defines whether to enable HTTP/3 protocol on the frontend.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    timeout_client: Optional[str] = None
    """
    Maximum allowed inactivity time on the client side.
    """

    certificate_id: Optional[str] = None
    """
    Certificate ID, deprecated in favor of certificate_ids array.
    """

    certificate_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of SSL/TLS certificate IDs to bind to the frontend.
    """

    connection_rate_limit: Optional[int] = 0
    """
    Rate limit for new connections established on this frontend. Use 0 value to disable, else value is connections per second.
    """

    enable_access_logs: Optional[bool] = False
    """
    Defines whether to enable access logs on the frontend.
    """


@dataclass
class ZonedApiUpdateHealthCheckRequest:
    port: int
    """
    Port to use for the backend server health check.
    """

    check_max_retries: int
    """
    Number of consecutive unsuccessful health checks after which the server will be considered dead.
    """

    backend_id: str
    """
    Backend ID.
    """

    check_send_proxy: bool
    """
    Defines whether proxy protocol should be activated for the health check.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks.
    """

    check_timeout: Optional[str] = None
    """
    Maximum time a backend server has to reply to the health check.
    """

    transient_check_delay: Optional[str] = None
    """
    Time to wait between two consecutive health checks when a backend server is in a transient state (going UP or DOWN).
    """

    tcp_config: Optional[HealthCheckTcpConfig] = None

    mysql_config: Optional[HealthCheckMysqlConfig] = None

    pgsql_config: Optional[HealthCheckPgsqlConfig] = None

    ldap_config: Optional[HealthCheckLdapConfig] = None

    redis_config: Optional[HealthCheckRedisConfig] = None

    http_config: Optional[HealthCheckHttpConfig] = None

    https_config: Optional[HealthCheckHttpsConfig] = None


@dataclass
class ZonedApiUpdateIpRequest:
    ip_id: str
    """
    IP address ID.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    reverse: Optional[str] = None
    """
    Reverse DNS (domain name) for the IP address.
    """

    lb_id: Optional[str] = None
    """
    ID of the server on which to attach the flexible IP.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the IP.
    """


@dataclass
class ZonedApiUpdateLbRequest:
    lb_id: str
    """
    Load Balancer ID.
    """

    name: str
    """
    Load Balancer name.
    """

    description: str
    """
    Load Balancer description.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    tags: Optional[list[str]] = field(default_factory=list)
    """
    List of tags for the Load Balancer.
    """

    ssl_compatibility_level: Optional[SSLCompatibilityLevel] = (
        SSLCompatibilityLevel.SSL_COMPATIBILITY_LEVEL_UNKNOWN
    )
    """
    Determines the minimal SSL version which needs to be supported on the client side, in an SSL/TLS offloading context. Intermediate is suitable for general-purpose servers with a variety of clients, recommended for almost all systems (>= TLS1.2). Modern is suitable for services with clients that support TLS 1.3 and do not need backward compatibility (= TLS1.3). Old is compatible with a small number of very old clients and should be used only as a last resort (>= TLS1.0).
    """


@dataclass
class ZonedApiUpdateRouteRequest:
    route_id: str
    """
    Route ID.
    """

    backend_id: str
    """
    ID of the target backend for the route.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    match: Optional[RouteMatch] = None
    """
    Object defining the match condition for a route to be applied. If an incoming client session matches the specified condition (i.e. it has a matching SNI value or HTTP Host header value), it will be passed to the target backend.
    """


@dataclass
class ZonedApiUpdateSubscriberRequest:
    subscriber_id: str
    """
    Subscriber ID.
    """

    name: str
    """
    Subscriber name.
    """

    zone: Optional[ScwZone] = None
    """
    Zone to target. If none is passed will use default zone from the config.
    """

    email_config: Optional[SubscriberEmailConfig] = None

    webhook_config: Optional[SubscriberWebhookConfig] = None
