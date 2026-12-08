//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlNetwork/6.12.0/QtQmlNetwork/private/qqmlsslconfiguration_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQmlNetwork/qtqmlnetworkexports.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(qml_ssl)
#include <QtCore/private/qglobal_p.h>
#include <QtQmlNetwork/QtQmlNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlNetwork/private/qqmlsslconfiguration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(qml_ssl)
#include <QtQmlNetwork/QtQmlNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlNetwork/private/qqmlsslkey_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtNetwork/QSsl>

//  void QQmlSslConfiguration::setCertificateFiles(const QStringList
//      &certificateFiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration19setCertificateFilesERK5QListI7QStringE(
    QQmlSslConfiguration *self,
    const QList<QString> *certificateFiles) {
  self->setCertificateFiles(*certificateFiles);
}

//  void QQmlSslConfiguration::setPrivateKey(const QQmlSslKey &privateKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration13setPrivateKeyERK10QQmlSslKey(
    QQmlSslConfiguration *self,
    const QQmlSslKey *privateKey) {
  self->setPrivateKey(*privateKey);
}

//  QString QQmlSslConfiguration::ciphers() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQmlSslConfiguration7ciphersEv(
    const QQmlSslConfiguration *self) {
  return new QString(self->ciphers());
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
//  QList<QSsl::SslOption> QQmlSslConfiguration::sslOptions() const
extern "C" Q_DECL_EXPORT
QList<QSsl::SslOption> *ritual_ZNK20QQmlSslConfiguration10sslOptionsEv(
    const QQmlSslConfiguration *self) {
  return new QList<QSsl::SslOption>(self->sslOptions());
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  QSsl::SslProtocol QQmlSslConfiguration::protocol() const
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_ZNK20QQmlSslConfiguration8protocolEv(
    const QQmlSslConfiguration *self) {
  return self->protocol();
}

//  QSslSocket::PeerVerifyMode QQmlSslConfiguration::peerVerifyMode() const
extern "C" Q_DECL_EXPORT
QSslSocket::PeerVerifyMode ritual_ZNK20QQmlSslConfiguration14peerVerifyModeEv(
    const QQmlSslConfiguration *self) {
  return self->peerVerifyMode();
}

//  int QQmlSslConfiguration::peerVerifyDepth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQmlSslConfiguration15peerVerifyDepthEv(
    const QQmlSslConfiguration *self) {
  return self->peerVerifyDepth();
}

//  QByteArray QQmlSslConfiguration::sessionTicket() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK20QQmlSslConfiguration13sessionTicketEv(
    const QQmlSslConfiguration *self) {
  return new QByteArray(self->sessionTicket());
}

//  QSsl::SslOptions QQmlSslConfiguration::sslOptionFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQmlSslConfiguration14sslOptionFlagsEv(
    const QQmlSslConfiguration *self) {
  return static_cast<int>(self->sslOptionFlags().toInt());
}

//  const QSslConfiguration QQmlSslConfiguration::configuration()
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZN20QQmlSslConfiguration13configurationEv(
    QQmlSslConfiguration *self) {
  return new QSslConfiguration(self->configuration());
}

//  void QQmlSslConfiguration::setProtocol(QSsl::SslProtocol protocol)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration11setProtocolEN4QSsl11SslProtocolE(
    QQmlSslConfiguration *self,
    QSsl::SslProtocol protocol) {
  self->setProtocol(protocol);
}

//  void QQmlSslConfiguration::setPeerVerifyMode(QSslSocket::PeerVerifyMode
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration17setPeerVerifyModeEN10QSslSocket14PeerVerifyModeE(
    QQmlSslConfiguration *self,
    QSslSocket::PeerVerifyMode mode) {
  self->setPeerVerifyMode(mode);
}

//  void QQmlSslConfiguration::setPeerVerifyDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration18setPeerVerifyDepthEi(
    QQmlSslConfiguration *self,
    int depth) {
  self->setPeerVerifyDepth(depth);
}

//  void QQmlSslConfiguration::setCiphers(const QString &ciphers)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration10setCiphersERK7QString(
    QQmlSslConfiguration *self,
    const QString *ciphers) {
  self->setCiphers(*ciphers);
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
//  void QQmlSslConfiguration::setSslOptions(const QList<QSsl::SslOption>
//      &options)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration13setSslOptionsERK5QListIN4QSsl9SslOptionEE(
    QQmlSslConfiguration *self,
    const QList<QSsl::SslOption> *options) {
  self->setSslOptions(*options);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  void QQmlSslConfiguration::setSessionTicket(const QByteArray
//      &sessionTicket)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration16setSessionTicketERK10QByteArray(
    QQmlSslConfiguration *self,
    const QByteArray *sessionTicket) {
  self->setSessionTicket(*sessionTicket);
}

//  void QQmlSslConfiguration::setSslOptionFlags(QSsl::SslOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration17setSslOptionFlagsE6QFlagsIN4QSsl9SslOptionEE(
    QQmlSslConfiguration *self,
    int options) {
  self->setSslOptionFlags(QFlags<QSsl::SslOption>::fromInt(options));
}

//  bool operator==(const QQmlSslConfiguration &lval, const
//      QQmlSslConfiguration &rval)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK20QQmlSslConfigurationS1_(
    const QQmlSslConfiguration *lval,
    const QQmlSslConfiguration *rval) {
  return operator==(*lval, *rval);
}

//  bool operator!=(const QQmlSslConfiguration &lval, const
//      QQmlSslConfiguration &rval)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK20QQmlSslConfigurationS1_(
    const QQmlSslConfiguration *lval,
    const QQmlSslConfiguration *rval) {
  return operator!=(*lval, *rval);
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
//  void QQmlSslConfiguration::setSslOptionsList(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration17setSslOptionsListERK17QSslConfiguration(
    QQmlSslConfiguration *self,
    const QSslConfiguration *configuration) {
  self->setSslOptionsList(*configuration);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  void QQmlSslConfiguration::setCiphersList(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfiguration14setCiphersListERK17QSslConfiguration(
    QQmlSslConfiguration *self,
    const QSslConfiguration *configuration) {
  self->setCiphersList(*configuration);
}

//  QQmlSslConfiguration::~QQmlSslConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlSslConfigurationD1Ev(QQmlSslConfiguration *self) {
  delete self;
}

//  a QList<QSsl::SslOption> a ritual of QQmlSslConfiguration gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSslConfiguration__QList_QSsl_SslOption(
    QList<QSsl::SslOption> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_ssl)

//  QQmlSslConfiguration::QQmlSslConfiguration()
extern "C" Q_DECL_EXPORT
QQmlSslConfiguration *ritual_ZN20QQmlSslConfigurationC1Ev() {
  return new QQmlSslConfiguration();
}

//  QQmlSslConfiguration::QQmlSslConfiguration(const QQmlSslConfiguration
//      &other)
extern "C" Q_DECL_EXPORT
QQmlSslConfiguration *ritual_ZN20QQmlSslConfigurationC1ERKS_(
    const QQmlSslConfiguration *other) {
  return new QQmlSslConfiguration(*other);
}

//  reads the data member QStringList
//      QQmlSslConfiguration::m_certificateFiles
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QQmlSslConfiguration18m_certificateFiles(
    QQmlSslConfiguration *self) {
  return &self->m_certificateFiles;
}

//  writes the data member QStringList
//      QQmlSslConfiguration::m_certificateFiles
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlSslConfiguration18m_certificateFiles(
    QQmlSslConfiguration *self,
    const QList<QString> *value) {
  self->m_certificateFiles = *value;
}

//  reads the data member QString QQmlSslConfiguration::m_ciphers
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlSslConfiguration9m_ciphers(
    QQmlSslConfiguration *self) {
  return new QString(self->m_ciphers);
}

//  writes the data member QString QQmlSslConfiguration::m_ciphers
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlSslConfiguration9m_ciphers(
    QQmlSslConfiguration *self,
    const QString *value) {
  self->m_ciphers = *value;
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
//  reads the data member QList<QSsl::SslOption>
//      QQmlSslConfiguration::m_sslOptions
extern "C" Q_DECL_EXPORT
QList<QSsl::SslOption> *ritual_get_20QQmlSslConfiguration12m_sslOptions(
    QQmlSslConfiguration *self) {
  return &self->m_sslOptions;
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
//  writes the data member QList<QSsl::SslOption>
//      QQmlSslConfiguration::m_sslOptions
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlSslConfiguration12m_sslOptions(
    QQmlSslConfiguration *self,
    const QList<QSsl::SslOption> *value) {
  self->m_sslOptions = *value;
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  reads the data member QSslConfiguration
//      QQmlSslConfiguration::m_configuration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_20QQmlSslConfiguration15m_configuration(
    QQmlSslConfiguration *self) {
  return &self->m_configuration;
}

//  writes the data member QSslConfiguration
//      QQmlSslConfiguration::m_configuration
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlSslConfiguration15m_configuration(
    QQmlSslConfiguration *self,
    const QSslConfiguration *value) {
  self->m_configuration = *value;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_ssl)

//  the QMetaType of QQmlSslConfiguration, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSslConfiguration() {
  return new QMetaType(QMetaType::fromType<QQmlSslConfiguration>());
}

//  the meta-object moc wrote for QQmlSslConfiguration, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSslConfiguration() {
  return &QQmlSslConfiguration::staticMetaObject;
}

#endif  // QT_CONFIG(qml_ssl)
