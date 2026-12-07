//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qnetworkrequest.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qnetworkrequest.h>
#include <QtCore/qurl.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qvariant.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslconfiguration.h>
#if QT_CONFIG(http)
#include <QtNetwork/qhttp1configuration.h>
#endif
#if QT_CONFIG(http)
#include <QtNetwork/qhttp2configuration.h>
#endif
#include <QtCore/qlist.h>

//  QNetworkRequest::QNetworkRequest()
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN15QNetworkRequestC1Ev() {
  return new QNetworkRequest();
}

//  QNetworkRequest::QNetworkRequest(const QUrl &url)
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN15QNetworkRequestC1ERK4QUrl(const QUrl *url) {
  return new QNetworkRequest(*url);
}

//  QNetworkRequest::QNetworkRequest(const QNetworkRequest &other)
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN15QNetworkRequestC1ERKS_(
    const QNetworkRequest *other) {
  return new QNetworkRequest(*other);
}

//  QNetworkRequest::~QNetworkRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequestD1Ev(QNetworkRequest *self) {
  delete self;
}

//  QNetworkRequest &QNetworkRequest::operator=(QNetworkRequest &&other)
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN15QNetworkRequestaSEOS_(
    QNetworkRequest *self,
    QNetworkRequest *other) {
  return &(self->operator=(std::move(*other)));
}

//  QNetworkRequest &QNetworkRequest::operator=(const QNetworkRequest &other)
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_ZN15QNetworkRequestaSERKS_(
    QNetworkRequest *self,
    const QNetworkRequest *other) {
  return &(self->operator=(*other));
}

//  void QNetworkRequest::swap(QNetworkRequest &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest4swapERS_(
    QNetworkRequest *self,
    QNetworkRequest *other) {
  self->swap(*other);
}

//  bool QNetworkRequest::operator==(const QNetworkRequest &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QNetworkRequesteqERKS_(
    const QNetworkRequest *self,
    const QNetworkRequest *other) {
  return self->operator==(*other);
}

//  bool QNetworkRequest::operator!=(const QNetworkRequest &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QNetworkRequestneERKS_(
    const QNetworkRequest *self,
    const QNetworkRequest *other) {
  return self->operator!=(*other);
}

//  QUrl QNetworkRequest::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QNetworkRequest3urlEv(const QNetworkRequest *self) {
  return new QUrl(self->url());
}

//  void QNetworkRequest::setUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest6setUrlERK4QUrl(
    QNetworkRequest *self,
    const QUrl *url) {
  self->setUrl(*url);
}

//  QHttpHeaders QNetworkRequest::headers() const
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZNK15QNetworkRequest7headersEv(
    const QNetworkRequest *self) {
  return new QHttpHeaders(self->headers());
}

//  void QNetworkRequest::setHeaders(const QHttpHeaders &newHeaders)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest10setHeadersERK12QHttpHeaders(
    QNetworkRequest *self,
    const QHttpHeaders *newHeaders) {
  self->setHeaders(*newHeaders);
}

//  void QNetworkRequest::setHeaders(QHttpHeaders &&newHeaders)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest10setHeadersEO12QHttpHeaders(
    QNetworkRequest *self,
    QHttpHeaders *newHeaders) {
  self->setHeaders(std::move(*newHeaders));
}

//  QVariant QNetworkRequest::header(KnownHeaders header) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QNetworkRequest6headerENS_12KnownHeadersE(
    const QNetworkRequest *self,
    QNetworkRequest::KnownHeaders header) {
  return new QVariant(self->header(header));
}

//  void QNetworkRequest::setHeader(KnownHeaders header, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest9setHeaderENS_12KnownHeadersERK8QVariant(
    QNetworkRequest *self,
    QNetworkRequest::KnownHeaders header,
    const QVariant *value) {
  self->setHeader(header, *value);
}

//  bool QNetworkRequest::hasRawHeader(QAnyStringView headerName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QNetworkRequest12hasRawHeaderE14QAnyStringView(
    const QNetworkRequest *self,
    const QString *headerName) {
  return self->hasRawHeader(QAnyStringView(*headerName));
}

//  QList<QByteArray> QNetworkRequest::rawHeaderList() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK15QNetworkRequest13rawHeaderListEv(
    const QNetworkRequest *self) {
  return new QList<QByteArray>(self->rawHeaderList());
}

//  QByteArray QNetworkRequest::rawHeader(QAnyStringView headerName) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QNetworkRequest9rawHeaderE14QAnyStringView(
    const QNetworkRequest *self,
    const QString *headerName) {
  return new QByteArray(self->rawHeader(QAnyStringView(*headerName)));
}

//  void QNetworkRequest::setRawHeader(const QByteArray &headerName, const
//      QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest12setRawHeaderERK10QByteArrayS2_(
    QNetworkRequest *self,
    const QByteArray *headerName,
    const QByteArray *value) {
  self->setRawHeader(*headerName, *value);
}

//  QVariant QNetworkRequest::attribute(Attribute code, const QVariant
//      &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QNetworkRequest9attributeENS_9AttributeERK8QVariant(
    const QNetworkRequest *self,
    QNetworkRequest::Attribute code,
    const QVariant *defaultValue) {
  return new QVariant(self->attribute(code, *defaultValue));
}

//  void QNetworkRequest::setAttribute(Attribute code, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest12setAttributeENS_9AttributeERK8QVariant(
    QNetworkRequest *self,
    QNetworkRequest::Attribute code,
    const QVariant *value) {
  self->setAttribute(code, *value);
}

#if !defined(QT_NO_SSL)
//  QSslConfiguration QNetworkRequest::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZNK15QNetworkRequest16sslConfigurationEv(
    const QNetworkRequest *self) {
  return new QSslConfiguration(self->sslConfiguration());
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QNetworkRequest::setSslConfiguration(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest19setSslConfigurationERK17QSslConfiguration(
    QNetworkRequest *self,
    const QSslConfiguration *configuration) {
  self->setSslConfiguration(*configuration);
}
#endif  // !defined(QT_NO_SSL)

//  void QNetworkRequest::setOriginatingObject(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest20setOriginatingObjectEP7QObject(
    QNetworkRequest *self,
    QObject *object) {
  self->setOriginatingObject(object);
}

//  QObject *QNetworkRequest::originatingObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK15QNetworkRequest17originatingObjectEv(
    const QNetworkRequest *self) {
  return self->originatingObject();
}

//  Priority QNetworkRequest::priority() const
extern "C" Q_DECL_EXPORT
QNetworkRequest::Priority ritual_ZNK15QNetworkRequest8priorityEv(
    const QNetworkRequest *self) {
  return self->priority();
}

//  void QNetworkRequest::setPriority(Priority priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest11setPriorityENS_8PriorityE(
    QNetworkRequest *self,
    QNetworkRequest::Priority priority) {
  self->setPriority(priority);
}

//  int QNetworkRequest::maximumRedirectsAllowed() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QNetworkRequest23maximumRedirectsAllowedEv(
    const QNetworkRequest *self) {
  return self->maximumRedirectsAllowed();
}

//  void QNetworkRequest::setMaximumRedirectsAllowed(int
//      maximumRedirectsAllowed)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest26setMaximumRedirectsAllowedEi(
    QNetworkRequest *self,
    int maximumRedirectsAllowed) {
  self->setMaximumRedirectsAllowed(maximumRedirectsAllowed);
}

//  QString QNetworkRequest::peerVerifyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QNetworkRequest14peerVerifyNameEv(
    const QNetworkRequest *self) {
  return new QString(self->peerVerifyName());
}

//  void QNetworkRequest::setPeerVerifyName(const QString &peerName)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest17setPeerVerifyNameERK7QString(
    QNetworkRequest *self,
    const QString *peerName) {
  self->setPeerVerifyName(*peerName);
}

#if QT_CONFIG(http)
//  QHttp1Configuration QNetworkRequest::http1Configuration() const
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZNK15QNetworkRequest18http1ConfigurationEv(
    const QNetworkRequest *self) {
  return new QHttp1Configuration(self->http1Configuration());
}
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
//  void QNetworkRequest::setHttp1Configuration(const QHttp1Configuration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest21setHttp1ConfigurationERK19QHttp1Configuration(
    QNetworkRequest *self,
    const QHttp1Configuration *configuration) {
  self->setHttp1Configuration(*configuration);
}
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
//  QHttp2Configuration QNetworkRequest::http2Configuration() const
extern "C" Q_DECL_EXPORT
QHttp2Configuration *ritual_ZNK15QNetworkRequest18http2ConfigurationEv(
    const QNetworkRequest *self) {
  return new QHttp2Configuration(self->http2Configuration());
}
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
//  void QNetworkRequest::setHttp2Configuration(const QHttp2Configuration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest21setHttp2ConfigurationERK19QHttp2Configuration(
    QNetworkRequest *self,
    const QHttp2Configuration *configuration) {
  self->setHttp2Configuration(*configuration);
}
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
//  qint64 QNetworkRequest::decompressedSafetyCheckThreshold() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QNetworkRequest32decompressedSafetyCheckThresholdEv(
    const QNetworkRequest *self) {
  return self->decompressedSafetyCheckThreshold();
}
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
//  void QNetworkRequest::setDecompressedSafetyCheckThreshold(qint64
//      threshold)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest35setDecompressedSafetyCheckThresholdEx(
    QNetworkRequest *self,
    qint64 threshold) {
  self->setDecompressedSafetyCheckThreshold(threshold);
}
#endif  // QT_CONFIG(http)

//  std::chrono::seconds QNetworkRequest::tcpKeepAliveIdleTimeBeforeProbes()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK15QNetworkRequest32tcpKeepAliveIdleTimeBeforeProbesEv(
    const QNetworkRequest *self) {
  return static_cast<long long>(
      self->tcpKeepAliveIdleTimeBeforeProbes().count());
}

//  void
//      QNetworkRequest::setTcpKeepAliveIdleTimeBeforeProbes(std::chrono::sec
//      onds idle)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest35setTcpKeepAliveIdleTimeBeforeProbesENSt6chrono8durationIlSt5ratioILl1ELl1EEEE(
    QNetworkRequest *self,
    long long idle) {
  self->setTcpKeepAliveIdleTimeBeforeProbes(std::chrono::seconds(idle));
}

//  std::chrono::seconds QNetworkRequest::tcpKeepAliveIntervalBetweenProbes()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK15QNetworkRequest33tcpKeepAliveIntervalBetweenProbesEv(
    const QNetworkRequest *self) {
  return static_cast<long long>(
      self->tcpKeepAliveIntervalBetweenProbes().count());
}

//  void QNetworkRequest::setTcpKeepAliveIntervalBetweenProbes(std::chrono::s
//      econds interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest36setTcpKeepAliveIntervalBetweenProbesENSt6chrono8durationIlSt5ratioILl1ELl1EEEE(
    QNetworkRequest *self,
    long long interval) {
  self->setTcpKeepAliveIntervalBetweenProbes(std::chrono::seconds(interval));
}

//  int QNetworkRequest::tcpKeepAliveProbeCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QNetworkRequest22tcpKeepAliveProbeCountEv(
    const QNetworkRequest *self) {
  return self->tcpKeepAliveProbeCount();
}

//  void QNetworkRequest::setTcpKeepAliveProbeCount(int probes)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest25setTcpKeepAliveProbeCountEi(
    QNetworkRequest *self,
    int probes) {
  self->setTcpKeepAliveProbeCount(probes);
}

#if QT_CONFIG(http) || defined (Q_OS_WASM)
//  int QNetworkRequest::transferTimeout() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QNetworkRequest15transferTimeoutEv(
    const QNetworkRequest *self) {
  return self->transferTimeout();
}
#endif  // QT_CONFIG(http) || defined (Q_OS_WASM)

#if QT_CONFIG(http) || defined (Q_OS_WASM)
//  void QNetworkRequest::setTransferTimeout(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest18setTransferTimeoutEi(
    QNetworkRequest *self,
    int timeout) {
  self->setTransferTimeout(timeout);
}
#endif  // QT_CONFIG(http) || defined (Q_OS_WASM)

#if QT_CONFIG(http) || defined (Q_OS_WASM)
//  std::chrono::milliseconds QNetworkRequest::transferTimeoutAsDuration()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK15QNetworkRequest25transferTimeoutAsDurationEv(
    const QNetworkRequest *self) {
  return static_cast<long long>(self->transferTimeoutAsDuration().count());
}
#endif  // QT_CONFIG(http) || defined (Q_OS_WASM)

#if QT_CONFIG(http) || defined (Q_OS_WASM)
//  void QNetworkRequest::setTransferTimeout(std::chrono::milliseconds
//      duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest18setTransferTimeoutENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QNetworkRequest *self,
    long long duration) {
  self->setTransferTimeout(std::chrono::milliseconds(duration));
}
#endif  // QT_CONFIG(http) || defined (Q_OS_WASM)

//  void
//      QNetworkRequest::doSetIdleTimeBeforeProbes(std::chrono::duration<int>
//      idle)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest25doSetIdleTimeBeforeProbesENSt6chrono8durationIiSt5ratioILl1ELl1EEEE(
    QNetworkRequest *self,
    long long idle) {
  self->doSetIdleTimeBeforeProbes(std::chrono::duration<int>(idle));
}

//  void
//      QNetworkRequest::doSetIntervalBetweenProbes(std::chrono::duration<int
//      > interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QNetworkRequest26doSetIntervalBetweenProbesENSt6chrono8durationIiSt5ratioILl1ELl1EEEE(
    QNetworkRequest *self,
    long long interval) {
  self->doSetIntervalBetweenProbes(std::chrono::duration<int>(interval));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QNetworkRequest::Attribute, QVariant>:
//      QHash<QNetworkRequest::Attribute, QVariant>()
extern "C" Q_DECL_EXPORT
QHash<QNetworkRequest::Attribute, QVariant> *ritual_map_make_QHash_QNetworkRequest__Attribute_QVariant() {
  return new QHash<QNetworkRequest::Attribute, QVariant>();
}

//  QHash<QNetworkRequest::Attribute, QVariant>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QNetworkRequest__Attribute_QVariant(
    QHash<QNetworkRequest::Attribute, QVariant> *self,
    QNetworkRequest::Attribute key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QHash<QNetworkRequest::Attribute, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QNetworkRequest__Attribute_QVariant(
    const QHash<QNetworkRequest::Attribute, QVariant> *self) {
  return self->size();
}

//  QHash<QNetworkRequest::Attribute, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QNetworkRequest::Attribute ritual_map_key_QHash_QNetworkRequest__Attribute_QVariant(
    const QHash<QNetworkRequest::Attribute, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QNetworkRequest::Attribute, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_QNetworkRequest__Attribute_QVariant(
    const QHash<QNetworkRequest::Attribute, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<QNetworkRequest::Attribute, QVariant>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QNetworkRequest__Attribute_QVariant(
    const QHash<QNetworkRequest::Attribute, QVariant> *self,
    QNetworkRequest::Attribute key) {
  return self->contains(key);
}

//  QHash<QNetworkRequest::Attribute, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_QNetworkRequest__Attribute_QVariant(
    const QHash<QNetworkRequest::Attribute, QVariant> *self,
    QNetworkRequest::Attribute key) {
  return new QVariant(self->value(key));
}

//  QHash<QNetworkRequest::Attribute, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QNetworkRequest__Attribute_QVariant(
    QHash<QNetworkRequest::Attribute, QVariant> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNetworkRequest, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkRequest() {
  return new QMetaType(QMetaType::fromType<QNetworkRequest>());
}

//  the meta-object moc wrote for QNetworkRequest, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkRequest() {
  return &QNetworkRequest::staticMetaObject;
}

//  the QMetaType of QHash<QNetworkRequest::Attribute, QVariant>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QNetworkRequest__Attribute_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<QNetworkRequest::Attribute, QVariant>>());
}

//  the QMetaAssociation of QHash<QNetworkRequest::Attribute, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QNetworkRequest__Attribute_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QNetworkRequest::Attribute, QVariant>>());
}
