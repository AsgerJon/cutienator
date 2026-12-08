//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebenginecookiestore.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWebEngineCore/qwebenginecookiestore.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetatype.h>

//  QWebEngineCookieStore::FilterRequest::FilterRequest()
extern "C" Q_DECL_EXPORT
QWebEngineCookieStore::FilterRequest *ritual_ZN21QWebEngineCookieStore13FilterRequestC1Ev() {
  return new QWebEngineCookieStore::FilterRequest();
}

//  QWebEngineCookieStore::FilterRequest::FilterRequest(const
//      QWebEngineCookieStore::FilterRequest &other)
extern "C" Q_DECL_EXPORT
QWebEngineCookieStore::FilterRequest *ritual_ZN21QWebEngineCookieStore13FilterRequestC1ERKS0_(
    const QWebEngineCookieStore::FilterRequest *other) {
  return new QWebEngineCookieStore::FilterRequest(*other);
}

//  QWebEngineCookieStore::FilterRequest::~FilterRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWebEngineCookieStore13FilterRequestD1Ev(
    QWebEngineCookieStore::FilterRequest *self) {
  delete self;
}

//  reads the data member QUrl
//      QWebEngineCookieStore::FilterRequest::firstPartyUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QWebEngineCookieStore13FilterRequest13firstPartyUrl(
    QWebEngineCookieStore::FilterRequest *self) {
  return &self->firstPartyUrl;
}

//  writes the data member QUrl
//      QWebEngineCookieStore::FilterRequest::firstPartyUrl
extern "C" Q_DECL_EXPORT
void ritual_set_21QWebEngineCookieStore13FilterRequest13firstPartyUrl(
    QWebEngineCookieStore::FilterRequest *self,
    const QUrl *value) {
  self->firstPartyUrl = *value;
}

//  reads the data member QUrl QWebEngineCookieStore::FilterRequest::origin
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QWebEngineCookieStore13FilterRequest6origin(
    QWebEngineCookieStore::FilterRequest *self) {
  return &self->origin;
}

//  writes the data member QUrl QWebEngineCookieStore::FilterRequest::origin
extern "C" Q_DECL_EXPORT
void ritual_set_21QWebEngineCookieStore13FilterRequest6origin(
    QWebEngineCookieStore::FilterRequest *self,
    const QUrl *value) {
  self->origin = *value;
}

//  reads the data member bool
//      QWebEngineCookieStore::FilterRequest::thirdParty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QWebEngineCookieStore13FilterRequest10thirdParty(
    QWebEngineCookieStore::FilterRequest *self) {
  return self->thirdParty;
}

//  writes the data member bool
//      QWebEngineCookieStore::FilterRequest::thirdParty
extern "C" Q_DECL_EXPORT
void ritual_set_21QWebEngineCookieStore13FilterRequest10thirdParty(
    QWebEngineCookieStore::FilterRequest *self,
    bool value) {
  self->thirdParty = value;
}

//  reads the data member bool
//      QWebEngineCookieStore::FilterRequest::_reservedFlag
extern "C" Q_DECL_EXPORT
bool ritual_get_21QWebEngineCookieStore13FilterRequest13_reservedFlag(
    QWebEngineCookieStore::FilterRequest *self) {
  return self->_reservedFlag;
}

//  writes the data member bool
//      QWebEngineCookieStore::FilterRequest::_reservedFlag
extern "C" Q_DECL_EXPORT
void ritual_set_21QWebEngineCookieStore13FilterRequest13_reservedFlag(
    QWebEngineCookieStore::FilterRequest *self,
    bool value) {
  self->_reservedFlag = value;
}

//  reads the data member ushort
//      QWebEngineCookieStore::FilterRequest::_reservedType
extern "C" Q_DECL_EXPORT
ushort ritual_get_21QWebEngineCookieStore13FilterRequest13_reservedType(
    QWebEngineCookieStore::FilterRequest *self) {
  return self->_reservedType;
}

//  writes the data member ushort
//      QWebEngineCookieStore::FilterRequest::_reservedType
extern "C" Q_DECL_EXPORT
void ritual_set_21QWebEngineCookieStore13FilterRequest13_reservedType(
    QWebEngineCookieStore::FilterRequest *self,
    ushort value) {
  self->_reservedType = value;
}

//  the QMetaType of QWebEngineCookieStore::FilterRequest, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineCookieStore_FilterRequest() {
  return new QMetaType(QMetaType::fromType<QWebEngineCookieStore::FilterRequest>());
}
