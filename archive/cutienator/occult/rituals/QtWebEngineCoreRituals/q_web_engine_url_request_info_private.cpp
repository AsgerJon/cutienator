//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebengineurlrequestinfo_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/qwebengineurlrequestinfo.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebengineurlrequestinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>

//  QWebEngineUrlRequestInfo *QWebEngineUrlRequestInfoPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfo *ritual_ZN31QWebEngineUrlRequestInfoPrivate6q_funcEv(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->q_func();
}

//  const QWebEngineUrlRequestInfo *QWebEngineUrlRequestInfoPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QWebEngineUrlRequestInfo *ritual_ZNK31QWebEngineUrlRequestInfoPrivate6q_funcEv(
    const QWebEngineUrlRequestInfoPrivate *self) {
  return self->q_func();
}

//  QWebEngineUrlRequestInfoPrivate::QWebEngineUrlRequestInfoPrivate(QWebEngi
//      neUrlRequestInfo::ResourceType resource,
//      QWebEngineUrlRequestInfo::NavigationType navigation, const QUrl &u,
//      const QUrl &fpu, const QUrl &i, const QByteArray &m,
//      QtWebEngineCore::ResourceRequestBody *const rb, const
//      QHash<QByteArray, QByteArray> &h, bool isDownload)
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfoPrivate *ritual_ZN31QWebEngineUrlRequestInfoPrivateC1EN24QWebEngineUrlRequestInfo12ResourceTypeENS0_14NavigationTypeERK4QUrlS5_S5_RK10QByteArrayPN15QtWebEngineCore19ResourceRequestBodyERK5QHashIS6_S6_Eb(
    QWebEngineUrlRequestInfo::ResourceType resource,
    QWebEngineUrlRequestInfo::NavigationType navigation,
    const QUrl *u,
    const QUrl *fpu,
    const QUrl *i,
    const QByteArray *m,
    QtWebEngineCore::ResourceRequestBody *const rb,
    const QHash<QByteArray, QByteArray> *h,
    bool isDownload) {
  return new QWebEngineUrlRequestInfoPrivate(
      resource,
      navigation,
      *u,
      *fpu,
      *i,
      *m,
      rb,
      *h,
      isDownload);
}

//  QWebEngineUrlRequestInfoPrivate::~QWebEngineUrlRequestInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWebEngineUrlRequestInfoPrivateD1Ev(
    QWebEngineUrlRequestInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineUrlRequestInfoPrivate::QWebEngineUrlRequestInfoPrivate(const
//      QWebEngineUrlRequestInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfoPrivate *ritual_ZN31QWebEngineUrlRequestInfoPrivateC1ERKS_(
    const QWebEngineUrlRequestInfoPrivate *other) {
  return new QWebEngineUrlRequestInfoPrivate(*other);
}

//  reads the data member QWebEngineUrlRequestInfo::ResourceType
//      QWebEngineUrlRequestInfoPrivate::resourceType
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfo::ResourceType ritual_get_31QWebEngineUrlRequestInfoPrivate12resourceType(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->resourceType;
}

//  writes the data member QWebEngineUrlRequestInfo::ResourceType
//      QWebEngineUrlRequestInfoPrivate::resourceType
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate12resourceType(
    QWebEngineUrlRequestInfoPrivate *self,
    QWebEngineUrlRequestInfo::ResourceType value) {
  self->resourceType = value;
}

//  reads the data member QWebEngineUrlRequestInfo::NavigationType
//      QWebEngineUrlRequestInfoPrivate::navigationType
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfo::NavigationType ritual_get_31QWebEngineUrlRequestInfoPrivate14navigationType(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->navigationType;
}

//  writes the data member QWebEngineUrlRequestInfo::NavigationType
//      QWebEngineUrlRequestInfoPrivate::navigationType
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate14navigationType(
    QWebEngineUrlRequestInfoPrivate *self,
    QWebEngineUrlRequestInfo::NavigationType value) {
  self->navigationType = value;
}

//  reads the data member bool
//      QWebEngineUrlRequestInfoPrivate::shouldBlockRequest
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineUrlRequestInfoPrivate18shouldBlockRequest(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->shouldBlockRequest;
}

//  writes the data member bool
//      QWebEngineUrlRequestInfoPrivate::shouldBlockRequest
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate18shouldBlockRequest(
    QWebEngineUrlRequestInfoPrivate *self,
    bool value) {
  self->shouldBlockRequest = value;
}

//  reads the data member bool
//      QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineUrlRequestInfoPrivate21shouldRedirectRequest(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->shouldRedirectRequest;
}

//  writes the data member bool
//      QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate21shouldRedirectRequest(
    QWebEngineUrlRequestInfoPrivate *self,
    bool value) {
  self->shouldRedirectRequest = value;
}

//  reads the data member QUrl QWebEngineUrlRequestInfoPrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_31QWebEngineUrlRequestInfoPrivate3url(
    QWebEngineUrlRequestInfoPrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QWebEngineUrlRequestInfoPrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate3url(
    QWebEngineUrlRequestInfoPrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QUrl QWebEngineUrlRequestInfoPrivate::firstPartyUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_31QWebEngineUrlRequestInfoPrivate13firstPartyUrl(
    QWebEngineUrlRequestInfoPrivate *self) {
  return &self->firstPartyUrl;
}

//  writes the data member QUrl
//      QWebEngineUrlRequestInfoPrivate::firstPartyUrl
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate13firstPartyUrl(
    QWebEngineUrlRequestInfoPrivate *self,
    const QUrl *value) {
  self->firstPartyUrl = *value;
}

//  reads the data member QUrl QWebEngineUrlRequestInfoPrivate::initiator
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_31QWebEngineUrlRequestInfoPrivate9initiator(
    QWebEngineUrlRequestInfoPrivate *self) {
  return &self->initiator;
}

//  writes the data member QUrl QWebEngineUrlRequestInfoPrivate::initiator
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate9initiator(
    QWebEngineUrlRequestInfoPrivate *self,
    const QUrl *value) {
  self->initiator = *value;
}

//  reads the data member const QByteArray
//      QWebEngineUrlRequestInfoPrivate::method
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_31QWebEngineUrlRequestInfoPrivate6method(
    QWebEngineUrlRequestInfoPrivate *self) {
  return new QByteArray(self->method);
}

//  reads the data member bool QWebEngineUrlRequestInfoPrivate::changed
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineUrlRequestInfoPrivate7changed(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->changed;
}

//  writes the data member bool QWebEngineUrlRequestInfoPrivate::changed
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate7changed(
    QWebEngineUrlRequestInfoPrivate *self,
    bool value) {
  self->changed = value;
}

//  reads the data member QtWebEngineCore::ResourceRequestBody *const
//      QWebEngineUrlRequestInfoPrivate::resourceRequestBody
extern "C" Q_DECL_EXPORT
QtWebEngineCore::ResourceRequestBody *ritual_get_31QWebEngineUrlRequestInfoPrivate19resourceRequestBody(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->resourceRequestBody;
}

//  reads the data member bool QWebEngineUrlRequestInfoPrivate::isDownload
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineUrlRequestInfoPrivate10isDownload(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->isDownload;
}

//  writes the data member bool QWebEngineUrlRequestInfoPrivate::isDownload
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate10isDownload(
    QWebEngineUrlRequestInfoPrivate *self,
    bool value) {
  self->isDownload = value;
}

//  reads the data member QWebEngineUrlRequestInfo *
//      QWebEngineUrlRequestInfoPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QWebEngineUrlRequestInfo *ritual_get_31QWebEngineUrlRequestInfoPrivate5q_ptr(
    QWebEngineUrlRequestInfoPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QWebEngineUrlRequestInfo *
//      QWebEngineUrlRequestInfoPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate5q_ptr(
    QWebEngineUrlRequestInfoPrivate *self,
    QWebEngineUrlRequestInfo *value) {
  self->q_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QByteArray, QByteArray>
//      QWebEngineUrlRequestInfoPrivate::extraHeaders
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_get_31QWebEngineUrlRequestInfoPrivate12extraHeaders(
    QWebEngineUrlRequestInfoPrivate *self) {
  return &self->extraHeaders;
}

//  writes the data member QHash<QByteArray, QByteArray>
//      QWebEngineUrlRequestInfoPrivate::extraHeaders
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineUrlRequestInfoPrivate12extraHeaders(
    QWebEngineUrlRequestInfoPrivate *self,
    const QHash<QByteArray, QByteArray> *value) {
  self->extraHeaders = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineUrlRequestInfoPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineUrlRequestInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineUrlRequestInfoPrivate>());
}
