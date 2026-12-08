//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlNetwork/6.12.0/QtQmlNetwork/private/qqmlsslkey_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQmlNetwork/qtqmlnetworkexports.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(qml_ssl)
#include <QtCore/private/qglobal_p.h>
#include <QtQmlNetwork/QtQmlNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlNetwork/private/qqmlsslkey_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslkey.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QSslKey QQmlSslKey::getSslKey() const
extern "C" Q_DECL_EXPORT
QSslKey *ritual_ZNK10QQmlSslKey9getSslKeyEv(const QQmlSslKey *self) {
  return new QSslKey(self->getSslKey());
}

//  QString QQmlSslKey::keyFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QQmlSslKey7keyFileEv(const QQmlSslKey *self) {
  return new QString(self->keyFile());
}

//  QSsl::KeyAlgorithm QQmlSslKey::keyAlgorithm() const
extern "C" Q_DECL_EXPORT
QSsl::KeyAlgorithm ritual_ZNK10QQmlSslKey12keyAlgorithmEv(
    const QQmlSslKey *self) {
  return self->keyAlgorithm();
}

//  QSsl::EncodingFormat QQmlSslKey::keyFormat() const
extern "C" Q_DECL_EXPORT
QSsl::EncodingFormat ritual_ZNK10QQmlSslKey9keyFormatEv(
    const QQmlSslKey *self) {
  return self->keyFormat();
}

//  QByteArray QQmlSslKey::keyPassPhrase() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QQmlSslKey13keyPassPhraseEv(const QQmlSslKey *self) {
  return new QByteArray(self->keyPassPhrase());
}

//  QSsl::KeyType QQmlSslKey::keyType() const
extern "C" Q_DECL_EXPORT
QSsl::KeyType ritual_ZNK10QQmlSslKey7keyTypeEv(const QQmlSslKey *self) {
  return self->keyType();
}

//  void QQmlSslKey::setKeyFile(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKey10setKeyFileERK7QString(
    QQmlSslKey *self,
    const QString *key) {
  self->setKeyFile(*key);
}

//  void QQmlSslKey::setKeyAlgorithm(QSsl::KeyAlgorithm value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKey15setKeyAlgorithmEN4QSsl12KeyAlgorithmE(
    QQmlSslKey *self,
    QSsl::KeyAlgorithm value) {
  self->setKeyAlgorithm(value);
}

//  void QQmlSslKey::setKeyFormat(QSsl::EncodingFormat value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKey12setKeyFormatEN4QSsl14EncodingFormatE(
    QQmlSslKey *self,
    QSsl::EncodingFormat value) {
  self->setKeyFormat(value);
}

//  void QQmlSslKey::setKeyPassPhrase(const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKey16setKeyPassPhraseERK10QByteArray(
    QQmlSslKey *self,
    const QByteArray *value) {
  self->setKeyPassPhrase(*value);
}

//  void QQmlSslKey::setKeyType(QSsl::KeyType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKey10setKeyTypeEN4QSsl7KeyTypeE(
    QQmlSslKey *self,
    QSsl::KeyType type) {
  self->setKeyType(type);
}

//  bool operator==(const QQmlSslKey &lvalue, const QQmlSslKey &rvalue)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QQmlSslKeyS1_(
    const QQmlSslKey *lvalue,
    const QQmlSslKey *rvalue) {
  return operator==(*lvalue, *rvalue);
}

//  QQmlSslKey::~QQmlSslKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlSslKeyD1Ev(QQmlSslKey *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_ssl)

//  QQmlSslKey::QQmlSslKey()
extern "C" Q_DECL_EXPORT
QQmlSslKey *ritual_ZN10QQmlSslKeyC1Ev() {
  return new QQmlSslKey();
}

//  QQmlSslKey::QQmlSslKey(const QQmlSslKey &other)
extern "C" Q_DECL_EXPORT
QQmlSslKey *ritual_ZN10QQmlSslKeyC1ERKS_(const QQmlSslKey *other) {
  return new QQmlSslKey(*other);
}

//  reads the data member QString QQmlSslKey::m_keyFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QQmlSslKey9m_keyFile(QQmlSslKey *self) {
  return new QString(self->m_keyFile);
}

//  writes the data member QString QQmlSslKey::m_keyFile
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlSslKey9m_keyFile(
    QQmlSslKey *self,
    const QString *value) {
  self->m_keyFile = *value;
}

//  reads the data member QByteArray QQmlSslKey::m_keyPassPhrase
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10QQmlSslKey15m_keyPassPhrase(QQmlSslKey *self) {
  return &self->m_keyPassPhrase;
}

//  writes the data member QByteArray QQmlSslKey::m_keyPassPhrase
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlSslKey15m_keyPassPhrase(
    QQmlSslKey *self,
    const QByteArray *value) {
  self->m_keyPassPhrase = *value;
}

//  reads the data member QSsl::KeyAlgorithm QQmlSslKey::m_keyAlgorithm
extern "C" Q_DECL_EXPORT
QSsl::KeyAlgorithm ritual_get_10QQmlSslKey14m_keyAlgorithm(
    QQmlSslKey *self) {
  return self->m_keyAlgorithm;
}

//  writes the data member QSsl::KeyAlgorithm QQmlSslKey::m_keyAlgorithm
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlSslKey14m_keyAlgorithm(
    QQmlSslKey *self,
    QSsl::KeyAlgorithm value) {
  self->m_keyAlgorithm = value;
}

//  reads the data member QSsl::EncodingFormat QQmlSslKey::m_keyFormat
extern "C" Q_DECL_EXPORT
QSsl::EncodingFormat ritual_get_10QQmlSslKey11m_keyFormat(QQmlSslKey *self) {
  return self->m_keyFormat;
}

//  writes the data member QSsl::EncodingFormat QQmlSslKey::m_keyFormat
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlSslKey11m_keyFormat(
    QQmlSslKey *self,
    QSsl::EncodingFormat value) {
  self->m_keyFormat = value;
}

//  reads the data member QSsl::KeyType QQmlSslKey::m_keyType
extern "C" Q_DECL_EXPORT
QSsl::KeyType ritual_get_10QQmlSslKey9m_keyType(QQmlSslKey *self) {
  return self->m_keyType;
}

//  writes the data member QSsl::KeyType QQmlSslKey::m_keyType
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlSslKey9m_keyType(
    QQmlSslKey *self,
    QSsl::KeyType value) {
  self->m_keyType = value;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_ssl)

//  the QMetaType of QQmlSslKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSslKey() {
  return new QMetaType(QMetaType::fromType<QQmlSslKey>());
}

//  the meta-object moc wrote for QQmlSslKey, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSslKey() {
  return &QQmlSslKey::staticMetaObject;
}

#endif  // QT_CONFIG(qml_ssl)
