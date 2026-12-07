//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttpmultipart.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)
#include <QtNetwork/qhttpmultipart.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>

//  QHttpPart::QHttpPart()
extern "C" Q_DECL_EXPORT
QHttpPart *ritual_ZN9QHttpPartC1Ev() {
  return new QHttpPart();
}

//  QHttpPart::QHttpPart(const QHttpPart &other)
extern "C" Q_DECL_EXPORT
QHttpPart *ritual_ZN9QHttpPartC1ERKS_(const QHttpPart *other) {
  return new QHttpPart(*other);
}

//  QHttpPart::~QHttpPart()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPartD1Ev(QHttpPart *self) {
  delete self;
}

//  QHttpPart &QHttpPart::operator=(QHttpPart &&other)
extern "C" Q_DECL_EXPORT
QHttpPart *ritual_ZN9QHttpPartaSEOS_(QHttpPart *self, QHttpPart *other) {
  return &(self->operator=(std::move(*other)));
}

//  QHttpPart &QHttpPart::operator=(const QHttpPart &other)
extern "C" Q_DECL_EXPORT
QHttpPart *ritual_ZN9QHttpPartaSERKS_(
    QHttpPart *self,
    const QHttpPart *other) {
  return &(self->operator=(*other));
}

//  void QHttpPart::swap(QHttpPart &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPart4swapERS_(QHttpPart *self, QHttpPart *other) {
  self->swap(*other);
}

//  bool QHttpPart::operator==(const QHttpPart &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QHttpParteqERKS_(
    const QHttpPart *self,
    const QHttpPart *other) {
  return self->operator==(*other);
}

//  bool QHttpPart::operator!=(const QHttpPart &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QHttpPartneERKS_(
    const QHttpPart *self,
    const QHttpPart *other) {
  return self->operator!=(*other);
}

//  void QHttpPart::setHeader(QNetworkRequest::KnownHeaders header, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPart9setHeaderEN15QNetworkRequest12KnownHeadersERK8QVariant(
    QHttpPart *self,
    QNetworkRequest::KnownHeaders header,
    const QVariant *value) {
  self->setHeader(header, *value);
}

//  void QHttpPart::setRawHeader(const QByteArray &headerName, const
//      QByteArray &headerValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPart12setRawHeaderERK10QByteArrayS2_(
    QHttpPart *self,
    const QByteArray *headerName,
    const QByteArray *headerValue) {
  self->setRawHeader(*headerName, *headerValue);
}

//  void QHttpPart::setBody(const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPart7setBodyERK10QByteArray(
    QHttpPart *self,
    const QByteArray *body) {
  self->setBody(*body);
}

//  void QHttpPart::setBodyDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHttpPart13setBodyDeviceEP9QIODevice(
    QHttpPart *self,
    QIODevice *device) {
  self->setBodyDevice(device);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QHttpPart &httpPart)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK9QHttpPart(
    const QDebug *debug,
    const QHttpPart *httpPart) {
  return new QDebug(operator<<(*debug, *httpPart));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)
#include <QtCore/qlist.h>

//  QList<QHttpPart>::QList()
extern "C" Q_DECL_EXPORT
QList<QHttpPart> *ritual_list_make_QHttpPart() {
  return new QList<QHttpPart>();
}

//  void QList<QHttpPart>::append(const QHttpPart &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHttpPart(
    QList<QHttpPart> *self,
    const QHttpPart *element) {
  self->append(*element);
}

//  qsizetype QList<QHttpPart>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHttpPart(const QList<QHttpPart> *self) {
  return self->size();
}

//  const QHttpPart &QList<QHttpPart>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHttpPart *ritual_list_at_QHttpPart(
    const QList<QHttpPart> *self,
    long long index) {
  return new QHttpPart(self->at(index));
}

//  QList<QHttpPart>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHttpPart(QList<QHttpPart> *self) {
  delete self;
}

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)

//  the QMetaType of QHttpPart, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpPart() {
  return new QMetaType(QMetaType::fromType<QHttpPart>());
}

//  the QMetaType of QList<QHttpPart>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHttpPart() {
  return new QMetaType(QMetaType::fromType<QList<QHttpPart>>());
}

//  the QMetaSequence of QList<QHttpPart>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHttpPart() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHttpPart>>());
}

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))
