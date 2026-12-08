//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplacecontentrequest.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplacecontentrequest.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

//  QPlaceContentRequest::QPlaceContentRequest()
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_ZN20QPlaceContentRequestC1Ev() {
  return new QPlaceContentRequest();
}

//  QPlaceContentRequest::QPlaceContentRequest(const QPlaceContentRequest
//      &other)
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_ZN20QPlaceContentRequestC1ERKS_(
    const QPlaceContentRequest *other) {
  return new QPlaceContentRequest(*other);
}

//  QPlaceContentRequest::QPlaceContentRequest(QPlaceContentRequest &&other)
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_ZN20QPlaceContentRequestC1EOS_(
    QPlaceContentRequest *other) {
  return new QPlaceContentRequest(std::move(*other));
}

//  QPlaceContentRequest::~QPlaceContentRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequestD1Ev(QPlaceContentRequest *self) {
  delete self;
}

//  QPlaceContentRequest &QPlaceContentRequest::operator=(const
//      QPlaceContentRequest &other)
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_ZN20QPlaceContentRequestaSERKS_(
    QPlaceContentRequest *self,
    const QPlaceContentRequest *other) {
  return &(self->operator=(*other));
}

//  QPlaceContentRequest
//      &QPlaceContentRequest::operator=(QPlaceContentRequest &&other)
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_ZN20QPlaceContentRequestaSEOS_(
    QPlaceContentRequest *self,
    QPlaceContentRequest *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPlaceContentRequest::swap(QPlaceContentRequest &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest4swapERS_(
    QPlaceContentRequest *self,
    QPlaceContentRequest *other) {
  self->swap(*other);
}

//  bool operator==(const QPlaceContentRequest &lhs, const
//      QPlaceContentRequest &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK20QPlaceContentRequestS1_(
    const QPlaceContentRequest *lhs,
    const QPlaceContentRequest *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPlaceContentRequest &lhs, const
//      QPlaceContentRequest &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK20QPlaceContentRequestS1_(
    const QPlaceContentRequest *lhs,
    const QPlaceContentRequest *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QPlaceContent::Type QPlaceContentRequest::contentType() const
extern "C" Q_DECL_EXPORT
QPlaceContent::Type ritual_ZNK20QPlaceContentRequest11contentTypeEv(
    const QPlaceContentRequest *self) {
  return self->contentType();
}

//  void QPlaceContentRequest::setContentType(QPlaceContent::Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest14setContentTypeEN13QPlaceContent4TypeE(
    QPlaceContentRequest *self,
    QPlaceContent::Type type) {
  self->setContentType(type);
}

//  QString QPlaceContentRequest::placeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QPlaceContentRequest7placeIdEv(
    const QPlaceContentRequest *self) {
  return new QString(self->placeId());
}

//  void QPlaceContentRequest::setPlaceId(const QString &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest10setPlaceIdERK7QString(
    QPlaceContentRequest *self,
    const QString *identifier) {
  self->setPlaceId(*identifier);
}

//  QVariant QPlaceContentRequest::contentContext() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QPlaceContentRequest14contentContextEv(
    const QPlaceContentRequest *self) {
  return new QVariant(self->contentContext());
}

//  void QPlaceContentRequest::setContentContext(const QVariant &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest17setContentContextERK8QVariant(
    QPlaceContentRequest *self,
    const QVariant *context) {
  self->setContentContext(*context);
}

//  int QPlaceContentRequest::limit() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QPlaceContentRequest5limitEv(
    const QPlaceContentRequest *self) {
  return self->limit();
}

//  void QPlaceContentRequest::setLimit(int limit)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest8setLimitEi(
    QPlaceContentRequest *self,
    int limit) {
  self->setLimit(limit);
}

//  void QPlaceContentRequest::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentRequest5clearEv(QPlaceContentRequest *self) {
  self->clear();
}

//  the QMetaType of QPlaceContentRequest, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceContentRequest() {
  return new QMetaType(QMetaType::fromType<QPlaceContentRequest>());
}
