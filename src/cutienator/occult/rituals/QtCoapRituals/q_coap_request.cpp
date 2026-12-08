//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/qcoaprequest.h, Qt 6.12.0. Changes made here are lost.
#include <QtCoap/qcoaprequest.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetatype.h>

//  QCoapRequest::QCoapRequest(const QUrl &url, Type type, const QUrl
//      &proxyUrl)
extern "C" Q_DECL_EXPORT
QCoapRequest *ritual_ZN12QCoapRequestC1ERK4QUrlN12QCoapMessage4TypeES2_(
    const QUrl *url,
    QCoapMessage::Type type,
    const QUrl *proxyUrl) {
  return new QCoapRequest(*url, type, *proxyUrl);
}

//  QCoapRequest::QCoapRequest(const char *url, Type type)
extern "C" Q_DECL_EXPORT
QCoapRequest *ritual_ZN12QCoapRequestC1EPKcN12QCoapMessage4TypeE(
    const char *url,
    QCoapMessage::Type type) {
  return new QCoapRequest(url, type);
}

//  QCoapRequest::QCoapRequest(const QCoapRequest &other)
extern "C" Q_DECL_EXPORT
QCoapRequest *ritual_ZN12QCoapRequestC1ERKS_(const QCoapRequest *other) {
  return new QCoapRequest(*other);
}

//  QCoapRequest::~QCoapRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCoapRequestD1Ev(QCoapRequest *self) {
  delete self;
}

//  QCoapRequest &QCoapRequest::operator=(const QCoapRequest &other)
extern "C" Q_DECL_EXPORT
QCoapRequest *ritual_ZN12QCoapRequestaSERKS_(
    QCoapRequest *self,
    const QCoapRequest *other) {
  return &(self->operator=(*other));
}

//  QUrl QCoapRequest::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK12QCoapRequest3urlEv(const QCoapRequest *self) {
  return new QUrl(self->url());
}

//  QUrl QCoapRequest::proxyUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK12QCoapRequest8proxyUrlEv(const QCoapRequest *self) {
  return new QUrl(self->proxyUrl());
}

//  QtCoap::Method QCoapRequest::method() const
extern "C" Q_DECL_EXPORT
QtCoap::Method ritual_ZNK12QCoapRequest6methodEv(const QCoapRequest *self) {
  return self->method();
}

//  bool QCoapRequest::isObserve() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCoapRequest9isObserveEv(const QCoapRequest *self) {
  return self->isObserve();
}

//  void QCoapRequest::setUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCoapRequest6setUrlERK4QUrl(
    QCoapRequest *self,
    const QUrl *url) {
  self->setUrl(*url);
}

//  void QCoapRequest::setProxyUrl(const QUrl &proxyUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCoapRequest11setProxyUrlERK4QUrl(
    QCoapRequest *self,
    const QUrl *proxyUrl) {
  self->setProxyUrl(*proxyUrl);
}

//  void QCoapRequest::enableObserve()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCoapRequest13enableObserveEv(QCoapRequest *self) {
  self->enableObserve();
}

//  the QMetaType of QCoapRequest, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapRequest() {
  return new QMetaType(QMetaType::fromType<QCoapRequest>());
}
