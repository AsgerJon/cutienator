//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpheaderparser_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpheaderparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QHttpHeaderParser::QHttpHeaderParser()
extern "C" Q_DECL_EXPORT
QHttpHeaderParser *ritual_ZN17QHttpHeaderParserC1Ev() {
  return new QHttpHeaderParser();
}

//  void QHttpHeaderParser::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser5clearEv(QHttpHeaderParser *self) {
  self->clear();
}

//  bool QHttpHeaderParser::parseHeaders(QByteArrayView headers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpHeaderParser12parseHeadersE14QByteArrayView(
    QHttpHeaderParser *self,
    const QByteArrayView *headers) {
  return self->parseHeaders(*headers);
}

//  bool QHttpHeaderParser::parseStatus(QByteArrayView status)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QHttpHeaderParser11parseStatusE14QByteArrayView(
    QHttpHeaderParser *self,
    const QByteArrayView *status) {
  return self->parseStatus(*status);
}

//  const QHttpHeaders &QHttpHeaderParser::headers() const
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZNKR17QHttpHeaderParser7headersEv(
    const QHttpHeaderParser *self) {
  return new QHttpHeaders(self->headers());
}

//  void QHttpHeaderParser::setStatusCode(int code)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser13setStatusCodeEi(
    QHttpHeaderParser *self,
    int code) {
  self->setStatusCode(code);
}

//  int QHttpHeaderParser::getStatusCode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QHttpHeaderParser13getStatusCodeEv(
    const QHttpHeaderParser *self) {
  return self->getStatusCode();
}

//  int QHttpHeaderParser::getMajorVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QHttpHeaderParser15getMajorVersionEv(
    const QHttpHeaderParser *self) {
  return self->getMajorVersion();
}

//  void QHttpHeaderParser::setMajorVersion(int version)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser15setMajorVersionEi(
    QHttpHeaderParser *self,
    int version) {
  self->setMajorVersion(version);
}

//  int QHttpHeaderParser::getMinorVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QHttpHeaderParser15getMinorVersionEv(
    const QHttpHeaderParser *self) {
  return self->getMinorVersion();
}

//  void QHttpHeaderParser::setMinorVersion(int version)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser15setMinorVersionEi(
    QHttpHeaderParser *self,
    int version) {
  self->setMinorVersion(version);
}

//  QString QHttpHeaderParser::getReasonPhrase() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QHttpHeaderParser15getReasonPhraseEv(
    const QHttpHeaderParser *self) {
  return new QString(self->getReasonPhrase());
}

//  void QHttpHeaderParser::setReasonPhrase(const QString &reason)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser15setReasonPhraseERK7QString(
    QHttpHeaderParser *self,
    const QString *reason) {
  self->setReasonPhrase(*reason);
}

//  QByteArray QHttpHeaderParser::firstHeaderField(QByteArrayView name, const
//      QByteArray &defaultValue) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QHttpHeaderParser16firstHeaderFieldE14QByteArrayViewRK10QByteArray(
    const QHttpHeaderParser *self,
    const QByteArrayView *name,
    const QByteArray *defaultValue) {
  return new QByteArray(self->firstHeaderField(*name, *defaultValue));
}

//  QByteArray QHttpHeaderParser::combinedHeaderValue(QByteArrayView name,
//      const QByteArray &defaultValue) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QHttpHeaderParser19combinedHeaderValueE14QByteArrayViewRK10QByteArray(
    const QHttpHeaderParser *self,
    const QByteArrayView *name,
    const QByteArray *defaultValue) {
  return new QByteArray(self->combinedHeaderValue(*name, *defaultValue));
}

//  QList<QByteArray> QHttpHeaderParser::headerFieldValues(QByteArrayView
//      name) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK17QHttpHeaderParser17headerFieldValuesE14QByteArrayView(
    const QHttpHeaderParser *self,
    const QByteArrayView *name) {
  return new QList<QByteArray>(self->headerFieldValues(*name));
}

//  void QHttpHeaderParser::setHeaderField(const QByteArray &name, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser14setHeaderFieldERK10QByteArrayS2_(
    QHttpHeaderParser *self,
    const QByteArray *name,
    const QByteArray *data) {
  self->setHeaderField(*name, *data);
}

//  void QHttpHeaderParser::prependHeaderField(const QByteArray &name, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser18prependHeaderFieldERK10QByteArrayS2_(
    QHttpHeaderParser *self,
    const QByteArray *name,
    const QByteArray *data) {
  self->prependHeaderField(*name, *data);
}

//  void QHttpHeaderParser::appendHeaderField(const QByteArray &name, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser17appendHeaderFieldERK10QByteArrayS2_(
    QHttpHeaderParser *self,
    const QByteArray *name,
    const QByteArray *data) {
  self->appendHeaderField(*name, *data);
}

//  void QHttpHeaderParser::removeHeaderField(QByteArrayView name)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser17removeHeaderFieldE14QByteArrayView(
    QHttpHeaderParser *self,
    const QByteArrayView *name) {
  self->removeHeaderField(*name);
}

//  void QHttpHeaderParser::clearHeaders()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser12clearHeadersEv(QHttpHeaderParser *self) {
  self->clearHeaders();
}

//  void QHttpHeaderParser::setMaxHeaderFieldSize(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser21setMaxHeaderFieldSizeEx(
    QHttpHeaderParser *self,
    qsizetype size) {
  self->setMaxHeaderFieldSize(size);
}

//  qsizetype QHttpHeaderParser::maxHeaderFieldSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QHttpHeaderParser18maxHeaderFieldSizeEv(
    const QHttpHeaderParser *self) {
  return self->maxHeaderFieldSize();
}

//  void QHttpHeaderParser::setMaxTotalHeaderSize(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser21setMaxTotalHeaderSizeEx(
    QHttpHeaderParser *self,
    qsizetype size) {
  self->setMaxTotalHeaderSize(size);
}

//  qsizetype QHttpHeaderParser::maxTotalHeaderSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QHttpHeaderParser18maxTotalHeaderSizeEv(
    const QHttpHeaderParser *self) {
  return self->maxTotalHeaderSize();
}

//  void QHttpHeaderParser::setMaxHeaderFields(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParser18setMaxHeaderFieldsEx(
    QHttpHeaderParser *self,
    qsizetype size) {
  self->setMaxHeaderFields(size);
}

//  qsizetype QHttpHeaderParser::maxHeaderFields() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QHttpHeaderParser15maxHeaderFieldsEv(
    const QHttpHeaderParser *self) {
  return self->maxHeaderFields();
}

//  QHttpHeaderParser::~QHttpHeaderParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpHeaderParserD1Ev(QHttpHeaderParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHttpHeaderParser::QHttpHeaderParser(const QHttpHeaderParser &other)
extern "C" Q_DECL_EXPORT
QHttpHeaderParser *ritual_ZN17QHttpHeaderParserC1ERKS_(
    const QHttpHeaderParser *other) {
  return new QHttpHeaderParser(*other);
}

//  reads the data member QHttpHeaders QHttpHeaderParser::fields
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_get_17QHttpHeaderParser6fields(
    QHttpHeaderParser *self) {
  return &self->fields;
}

//  writes the data member QHttpHeaders QHttpHeaderParser::fields
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser6fields(
    QHttpHeaderParser *self,
    const QHttpHeaders *value) {
  self->fields = *value;
}

//  reads the data member QString QHttpHeaderParser::reasonPhrase
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QHttpHeaderParser12reasonPhrase(
    QHttpHeaderParser *self) {
  return new QString(self->reasonPhrase);
}

//  writes the data member QString QHttpHeaderParser::reasonPhrase
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser12reasonPhrase(
    QHttpHeaderParser *self,
    const QString *value) {
  self->reasonPhrase = *value;
}

//  reads the data member int QHttpHeaderParser::statusCode
extern "C" Q_DECL_EXPORT
int ritual_get_17QHttpHeaderParser10statusCode(QHttpHeaderParser *self) {
  return self->statusCode;
}

//  writes the data member int QHttpHeaderParser::statusCode
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser10statusCode(
    QHttpHeaderParser *self,
    int value) {
  self->statusCode = value;
}

//  reads the data member int QHttpHeaderParser::majorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_17QHttpHeaderParser12majorVersion(QHttpHeaderParser *self) {
  return self->majorVersion;
}

//  writes the data member int QHttpHeaderParser::majorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser12majorVersion(
    QHttpHeaderParser *self,
    int value) {
  self->majorVersion = value;
}

//  reads the data member int QHttpHeaderParser::minorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_17QHttpHeaderParser12minorVersion(QHttpHeaderParser *self) {
  return self->minorVersion;
}

//  writes the data member int QHttpHeaderParser::minorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser12minorVersion(
    QHttpHeaderParser *self,
    int value) {
  self->minorVersion = value;
}

//  reads the data member qsizetype QHttpHeaderParser::maxFieldSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpHeaderParser12maxFieldSize(
    QHttpHeaderParser *self) {
  return self->maxFieldSize;
}

//  writes the data member qsizetype QHttpHeaderParser::maxFieldSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser12maxFieldSize(
    QHttpHeaderParser *self,
    qsizetype value) {
  self->maxFieldSize = value;
}

//  reads the data member qsizetype QHttpHeaderParser::maxTotalSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpHeaderParser12maxTotalSize(
    QHttpHeaderParser *self) {
  return self->maxTotalSize;
}

//  writes the data member qsizetype QHttpHeaderParser::maxTotalSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser12maxTotalSize(
    QHttpHeaderParser *self,
    qsizetype value) {
  self->maxTotalSize = value;
}

//  reads the data member qsizetype QHttpHeaderParser::maxFieldCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QHttpHeaderParser13maxFieldCount(
    QHttpHeaderParser *self) {
  return self->maxFieldCount;
}

//  writes the data member qsizetype QHttpHeaderParser::maxFieldCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpHeaderParser13maxFieldCount(
    QHttpHeaderParser *self,
    qsizetype value) {
  self->maxFieldCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpHeaderParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpHeaderParser() {
  return new QMetaType(QMetaType::fromType<QHttpHeaderParser>());
}
