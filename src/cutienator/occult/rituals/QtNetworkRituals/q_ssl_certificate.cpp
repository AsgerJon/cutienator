//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qsslcertificate.h, Qt 6.12.0. Changes made here are lost,
//  save ritual_cute_alternative_names_make, _put, _size, _key, _value,
//  _has, _get and _drop, written by hand on 2026-12-07 and kept by hand,
//  at the end of the file; see bin/dev_tooling/by_hand.txt.
#include <QtNetwork/qsslcertificate.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtNetwork/qsslkey.h>
#include <QtNetwork/qsslcertificateextension.h>
#include <QtNetwork/qsslerror.h>
#include <QtCore/qlist.h>
#include <QtCore/QMultiMap>
#include <QtNetwork/QSsl>
#include <QtCore/QString>

//  QSslCertificate::QSslCertificate(QIODevice *device, QSsl::EncodingFormat
//      format)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateC1EP9QIODeviceN4QSsl14EncodingFormatE(
    QIODevice *device,
    QSsl::EncodingFormat format) {
  return new QSslCertificate(device, format);
}

//  QSslCertificate::QSslCertificate(const QByteArray &data,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateC1ERK10QByteArrayN4QSsl14EncodingFormatE(
    const QByteArray *data,
    QSsl::EncodingFormat format) {
  return new QSslCertificate(*data, format);
}

//  QSslCertificate::QSslCertificate(const QSslCertificate &other)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateC1ERKS_(
    const QSslCertificate *other) {
  return new QSslCertificate(*other);
}

//  QSslCertificate::QSslCertificate(QSslCertificate &&other)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateC1EOS_(QSslCertificate *other) {
  return new QSslCertificate(std::move(*other));
}

//  QSslCertificate::~QSslCertificate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSslCertificateD1Ev(QSslCertificate *self) {
  delete self;
}

//  QSslCertificate &QSslCertificate::operator=(QSslCertificate &&other)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateaSEOS_(
    QSslCertificate *self,
    QSslCertificate *other) {
  return &(self->operator=(std::move(*other)));
}

//  QSslCertificate &QSslCertificate::operator=(const QSslCertificate &other)
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_ZN15QSslCertificateaSERKS_(
    QSslCertificate *self,
    const QSslCertificate *other) {
  return &(self->operator=(*other));
}

//  void QSslCertificate::swap(QSslCertificate &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSslCertificate4swapERS_(
    QSslCertificate *self,
    QSslCertificate *other) {
  self->swap(*other);
}

//  bool QSslCertificate::operator==(const QSslCertificate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSslCertificateeqERKS_(
    const QSslCertificate *self,
    const QSslCertificate *other) {
  return self->operator==(*other);
}

//  bool QSslCertificate::operator!=(const QSslCertificate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSslCertificateneERKS_(
    const QSslCertificate *self,
    const QSslCertificate *other) {
  return self->operator!=(*other);
}

//  bool QSslCertificate::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSslCertificate6isNullEv(const QSslCertificate *self) {
  return self->isNull();
}

//  bool QSslCertificate::isBlacklisted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSslCertificate13isBlacklistedEv(
    const QSslCertificate *self) {
  return self->isBlacklisted();
}

//  bool QSslCertificate::isSelfSigned() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSslCertificate12isSelfSignedEv(
    const QSslCertificate *self) {
  return self->isSelfSigned();
}

//  void QSslCertificate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSslCertificate5clearEv(QSslCertificate *self) {
  self->clear();
}

//  QByteArray QSslCertificate::version() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QSslCertificate7versionEv(
    const QSslCertificate *self) {
  return new QByteArray(self->version());
}

//  QByteArray QSslCertificate::serialNumber() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QSslCertificate12serialNumberEv(
    const QSslCertificate *self) {
  return new QByteArray(self->serialNumber());
}

//  QByteArray QSslCertificate::digest(QCryptographicHash::Algorithm
//      algorithm) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QSslCertificate6digestEN18QCryptographicHash9AlgorithmE(
    const QSslCertificate *self,
    QCryptographicHash::Algorithm algorithm) {
  return new QByteArray(self->digest(algorithm));
}

//  QStringList QSslCertificate::issuerInfo(SubjectInfo info) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QSslCertificate10issuerInfoENS_11SubjectInfoE(
    const QSslCertificate *self,
    QSslCertificate::SubjectInfo info) {
  return new QList<QString>(self->issuerInfo(info));
}

//  QStringList QSslCertificate::issuerInfo(const QByteArray &attribute)
//      const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QSslCertificate10issuerInfoERK10QByteArray(
    const QSslCertificate *self,
    const QByteArray *attribute) {
  return new QList<QString>(self->issuerInfo(*attribute));
}

//  QStringList QSslCertificate::subjectInfo(SubjectInfo info) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QSslCertificate11subjectInfoENS_11SubjectInfoE(
    const QSslCertificate *self,
    QSslCertificate::SubjectInfo info) {
  return new QList<QString>(self->subjectInfo(info));
}

//  QStringList QSslCertificate::subjectInfo(const QByteArray &attribute)
//      const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QSslCertificate11subjectInfoERK10QByteArray(
    const QSslCertificate *self,
    const QByteArray *attribute) {
  return new QList<QString>(self->subjectInfo(*attribute));
}

//  QString QSslCertificate::issuerDisplayName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSslCertificate17issuerDisplayNameEv(
    const QSslCertificate *self) {
  return new QString(self->issuerDisplayName());
}

//  QString QSslCertificate::subjectDisplayName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSslCertificate18subjectDisplayNameEv(
    const QSslCertificate *self) {
  return new QString(self->subjectDisplayName());
}

//  QList<QByteArray> QSslCertificate::subjectInfoAttributes() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK15QSslCertificate21subjectInfoAttributesEv(
    const QSslCertificate *self) {
  return new QList<QByteArray>(self->subjectInfoAttributes());
}

//  QList<QByteArray> QSslCertificate::issuerInfoAttributes() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK15QSslCertificate20issuerInfoAttributesEv(
    const QSslCertificate *self) {
  return new QList<QByteArray>(self->issuerInfoAttributes());
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>
//      QSslCertificate::subjectAlternativeNames() const
extern "C" Q_DECL_EXPORT
QMultiMap<QSsl::AlternativeNameEntryType, QString> *ritual_ZNK15QSslCertificate23subjectAlternativeNamesEv(
    const QSslCertificate *self) {
  return new QMultiMap<QSsl::AlternativeNameEntryType, QString>(
      self->subjectAlternativeNames());
}

//  QDateTime QSslCertificate::effectiveDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK15QSslCertificate13effectiveDateEv(
    const QSslCertificate *self) {
  return new QDateTime(self->effectiveDate());
}

//  QDateTime QSslCertificate::expiryDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK15QSslCertificate10expiryDateEv(
    const QSslCertificate *self) {
  return new QDateTime(self->expiryDate());
}

#if !defined(QT_NO_SSL)
//  QSslKey QSslCertificate::publicKey() const
extern "C" Q_DECL_EXPORT
QSslKey *ritual_ZNK15QSslCertificate9publicKeyEv(
    const QSslCertificate *self) {
  return new QSslKey(self->publicKey());
}
#endif  // !defined(QT_NO_SSL)

//  QList<QSslCertificateExtension> QSslCertificate::extensions() const
extern "C" Q_DECL_EXPORT
QList<QSslCertificateExtension> *ritual_ZNK15QSslCertificate10extensionsEv(
    const QSslCertificate *self) {
  return new QList<QSslCertificateExtension>(self->extensions());
}

//  QByteArray QSslCertificate::toPem() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QSslCertificate5toPemEv(
    const QSslCertificate *self) {
  return new QByteArray(self->toPem());
}

//  QByteArray QSslCertificate::toDer() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QSslCertificate5toDerEv(
    const QSslCertificate *self) {
  return new QByteArray(self->toDer());
}

//  QString QSslCertificate::toText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSslCertificate6toTextEv(const QSslCertificate *self) {
  return new QString(self->toText());
}

//  QList<QSslCertificate> QSslCertificate::fromPath(const QString &path,
//      QSsl::EncodingFormat format, PatternSyntax syntax)
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZN15QSslCertificate8fromPathERK7QStringN4QSsl14EncodingFormatENS_13PatternSyntaxE(
    const QString *path,
    QSsl::EncodingFormat format,
    QSslCertificate::PatternSyntax syntax) {
  return new QList<QSslCertificate>(
      QSslCertificate::fromPath(
          *path,
          format,
          syntax));
}

//  QList<QSslCertificate> QSslCertificate::fromDevice(QIODevice *device,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZN15QSslCertificate10fromDeviceEP9QIODeviceN4QSsl14EncodingFormatE(
    QIODevice *device,
    QSsl::EncodingFormat format) {
  return new QList<QSslCertificate>(
      QSslCertificate::fromDevice(
          device,
          format));
}

//  QList<QSslCertificate> QSslCertificate::fromData(const QByteArray &data,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZN15QSslCertificate8fromDataERK10QByteArrayN4QSsl14EncodingFormatE(
    const QByteArray *data,
    QSsl::EncodingFormat format) {
  return new QList<QSslCertificate>(
      QSslCertificate::fromData(
          *data,
          format));
}

//  QList<QSslCertificate> QSslCertificate::fromFile(const QString &filePath,
//      QSsl::EncodingFormat format)
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZN15QSslCertificate8fromFileERK7QStringN4QSsl14EncodingFormatE(
    const QString *filePath,
    QSsl::EncodingFormat format) {
  return new QList<QSslCertificate>(
      QSslCertificate::fromFile(
          *filePath,
          format));
}

#if !defined(QT_NO_SSL)
//  QList<QSslError> QSslCertificate::verify(const QList<QSslCertificate>
//      &certificateChain, const QString &hostName)
extern "C" Q_DECL_EXPORT
QList<QSslError> *ritual_ZN15QSslCertificate6verifyERK5QListIS_ERK7QString(
    const QList<QSslCertificate> *certificateChain,
    const QString *hostName) {
  return new QList<QSslError>(
      QSslCertificate::verify(
          *certificateChain,
          *hostName));
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  bool QSslCertificate::importPkcs12(QIODevice *device, QSslKey *key,
//      QSslCertificate *cert, QList<QSslCertificate> *caCertificates, const
//      QByteArray &passPhrase)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QSslCertificate12importPkcs12EP9QIODeviceP7QSslKeyPS_P5QListIS_ERK10QByteArray(
    QIODevice *device,
    QSslKey *key,
    QSslCertificate *cert,
    QList<QSslCertificate> *caCertificates,
    const QByteArray *passPhrase) {
  return QSslCertificate::importPkcs12(
      device,
      key,
      cert,
      caCertificates,
      *passPhrase);
}
#endif  // !defined(QT_NO_SSL)

//  Qt::HANDLE QSslCertificate::handle() const
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_ZNK15QSslCertificate6handleEv(
    const QSslCertificate *self) {
  return self->handle();
}

//  QList<QSslCertificate>::QList()
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_list_make_QSslCertificate() {
  return new QList<QSslCertificate>();
}

//  void QList<QSslCertificate>::append(const QSslCertificate &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSslCertificate(
    QList<QSslCertificate> *self,
    const QSslCertificate *element) {
  self->append(*element);
}

//  qsizetype QList<QSslCertificate>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSslCertificate(
    const QList<QSslCertificate> *self) {
  return self->size();
}

//  const QSslCertificate &QList<QSslCertificate>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSslCertificate *ritual_list_at_QSslCertificate(
    const QList<QSslCertificate> *self,
    long long index) {
  return new QSslCertificate(self->at(index));
}

//  QList<QSslCertificate>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSslCertificate(QList<QSslCertificate> *self) {
  delete self;
}

//  a QMultiMap<QSsl::AlternativeNameEntryType, QString> a ritual of
//      QSslCertificate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSslCertificate__QMultiMap_QSsl_AlternativeNameEntryType_QString(
    QMultiMap<QSsl::AlternativeNameEntryType, QString> *self) {
  delete self;
}

//  Written by hand on 2026-12-07, for QSslCertificate.
//  subjectAlternativeNames: the rituals of Qt's
//  'QMultiMap<QSsl::AlternativeNameEntryType, QString>', the map from an
//  enum Qt declares in its namespace 'QSsl' and no class, so that no
//  class's ritual file has them: MapExpert writes the rituals of a map
//  into the ritual file of the class declaring its values, or for text its
//  keys. These are its rituals in that shape, here beside the function of
//  QtNetwork giving such a map (QSslCertificate's own ritual above gives
//  it). A key crosses as its number, an 'int', which C++ keeps a
//  QSsl::AlternativeNameEntryType in; a value as text.

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: QMultiMap()
extern "C" Q_DECL_EXPORT
QMultiMap<QSsl::AlternativeNameEntryType, QString> *
ritual_cute_alternative_names_make() {
  return new QMultiMap<QSsl::AlternativeNameEntryType, QString>();
}

//  the QMetaType of QMultiMap<QSsl::AlternativeNameEntryType, QString>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_alternative_names_meta_type() {
  return new QMetaType(QMetaType::fromType<
      QMultiMap<QSsl::AlternativeNameEntryType, QString>>());
}

//  the QMetaAssociation of QMultiMap<QSsl::AlternativeNameEntryType,
//      QString>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_cute_alternative_names_meta_association() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<
      QMultiMap<QSsl::AlternativeNameEntryType, QString>>());
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_alternative_names_put(
    QMultiMap<QSsl::AlternativeNameEntryType, QString> *self,
    int key,
    const QString *value) {
  self->insert(static_cast<QSsl::AlternativeNameEntryType>(key), *value);
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_alternative_names_size(
    const QMultiMap<QSsl::AlternativeNameEntryType, QString> *self) {
  return self->size();
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_cute_alternative_names_key(
    const QMultiMap<QSsl::AlternativeNameEntryType, QString> *self,
    long long index) {
  return static_cast<int>(*std::next(self->keyBegin(), index));
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QString *ritual_cute_alternative_names_value(
    const QMultiMap<QSsl::AlternativeNameEntryType, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_alternative_names_has(
    const QMultiMap<QSsl::AlternativeNameEntryType, QString> *self,
    int key) {
  return self->contains(static_cast<QSsl::AlternativeNameEntryType>(key));
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_alternative_names_get(
    const QMultiMap<QSsl::AlternativeNameEntryType, QString> *self,
    int key) {
  return new QString(
      self->value(static_cast<QSsl::AlternativeNameEntryType>(key)));
}

//  QMultiMap<QSsl::AlternativeNameEntryType, QString>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_cute_alternative_names_drop(
    QMultiMap<QSsl::AlternativeNameEntryType, QString> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSslCertificate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslCertificate() {
  return new QMetaType(QMetaType::fromType<QSslCertificate>());
}

//  the QMetaType of QList<QSslCertificate>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSslCertificate() {
  return new QMetaType(QMetaType::fromType<QList<QSslCertificate>>());
}

//  the QMetaSequence of QList<QSslCertificate>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSslCertificate() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSslCertificate>>());
}
