//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebenginewebauthuxrequest.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWebEngineCore/qwebenginewebauthuxrequest.h>
#include <QtCore/qmetatype.h>

//  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest()
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthPinRequest *ritual_ZN27QWebEngineWebAuthPinRequestC1Ev() {
  return new QWebEngineWebAuthPinRequest();
}

//  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest(const
//      QWebEngineWebAuthPinRequest &other)
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthPinRequest *ritual_ZN27QWebEngineWebAuthPinRequestC1ERKS_(
    const QWebEngineWebAuthPinRequest *other) {
  return new QWebEngineWebAuthPinRequest(*other);
}

//  QWebEngineWebAuthPinRequest::~QWebEngineWebAuthPinRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QWebEngineWebAuthPinRequestD1Ev(
    QWebEngineWebAuthPinRequest *self) {
  delete self;
}

//  reads the data member QWebEngineWebAuthUxRequest::PinEntryReason
//      QWebEngineWebAuthPinRequest::reason
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthUxRequest::PinEntryReason ritual_get_27QWebEngineWebAuthPinRequest6reason(
    QWebEngineWebAuthPinRequest *self) {
  return self->reason;
}

//  writes the data member QWebEngineWebAuthUxRequest::PinEntryReason
//      QWebEngineWebAuthPinRequest::reason
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEngineWebAuthPinRequest6reason(
    QWebEngineWebAuthPinRequest *self,
    QWebEngineWebAuthUxRequest::PinEntryReason value) {
  self->reason = value;
}

//  reads the data member QWebEngineWebAuthUxRequest::PinEntryError
//      QWebEngineWebAuthPinRequest::error
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthUxRequest::PinEntryError ritual_get_27QWebEngineWebAuthPinRequest5error(
    QWebEngineWebAuthPinRequest *self) {
  return self->error;
}

//  writes the data member QWebEngineWebAuthUxRequest::PinEntryError
//      QWebEngineWebAuthPinRequest::error
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEngineWebAuthPinRequest5error(
    QWebEngineWebAuthPinRequest *self,
    QWebEngineWebAuthUxRequest::PinEntryError value) {
  self->error = value;
}

//  reads the data member qint32 QWebEngineWebAuthPinRequest::minPinLength
extern "C" Q_DECL_EXPORT
qint32 ritual_get_27QWebEngineWebAuthPinRequest12minPinLength(
    QWebEngineWebAuthPinRequest *self) {
  return self->minPinLength;
}

//  writes the data member qint32 QWebEngineWebAuthPinRequest::minPinLength
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEngineWebAuthPinRequest12minPinLength(
    QWebEngineWebAuthPinRequest *self,
    qint32 value) {
  self->minPinLength = value;
}

//  reads the data member int QWebEngineWebAuthPinRequest::remainingAttempts
extern "C" Q_DECL_EXPORT
int ritual_get_27QWebEngineWebAuthPinRequest17remainingAttempts(
    QWebEngineWebAuthPinRequest *self) {
  return self->remainingAttempts;
}

//  writes the data member int QWebEngineWebAuthPinRequest::remainingAttempts
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEngineWebAuthPinRequest17remainingAttempts(
    QWebEngineWebAuthPinRequest *self,
    int value) {
  self->remainingAttempts = value;
}

//  the QMetaType of QWebEngineWebAuthPinRequest, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineWebAuthPinRequest() {
  return new QMetaType(QMetaType::fromType<QWebEngineWebAuthPinRequest>());
}

//  the meta-object moc wrote for QWebEngineWebAuthPinRequest, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebEngineWebAuthPinRequest() {
  return &QWebEngineWebAuthPinRequest::staticMetaObject;
}
