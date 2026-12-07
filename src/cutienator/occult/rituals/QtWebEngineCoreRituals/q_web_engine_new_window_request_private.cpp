//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebenginenewwindowrequest_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginenewwindowrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QWebEngineNewWindowRequestPrivate::setHandled()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QWebEngineNewWindowRequestPrivate10setHandledEv(
    QWebEngineNewWindowRequestPrivate *self) {
  self->setHandled();
}

//  QWebEngineNewWindowRequestPrivate::~QWebEngineNewWindowRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QWebEngineNewWindowRequestPrivateD1Ev(
    QWebEngineNewWindowRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qurl.h>

//  QWebEngineNewWindowRequestPrivate::QWebEngineNewWindowRequestPrivate()
extern "C" Q_DECL_EXPORT
QWebEngineNewWindowRequestPrivate *ritual_ZN33QWebEngineNewWindowRequestPrivateC1Ev() {
  return new QWebEngineNewWindowRequestPrivate();
}

//  QWebEngineNewWindowRequestPrivate::QWebEngineNewWindowRequestPrivate(cons
//      t QWebEngineNewWindowRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineNewWindowRequestPrivate *ritual_ZN33QWebEngineNewWindowRequestPrivateC1ERKS_(
    const QWebEngineNewWindowRequestPrivate *other) {
  return new QWebEngineNewWindowRequestPrivate(*other);
}

//  reads the data member QWebEngineNewWindowRequest::DestinationType
//      QWebEngineNewWindowRequestPrivate::destination
extern "C" Q_DECL_EXPORT
QWebEngineNewWindowRequest::DestinationType ritual_get_33QWebEngineNewWindowRequestPrivate11destination(
    QWebEngineNewWindowRequestPrivate *self) {
  return self->destination;
}

//  writes the data member QWebEngineNewWindowRequest::DestinationType
//      QWebEngineNewWindowRequestPrivate::destination
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineNewWindowRequestPrivate11destination(
    QWebEngineNewWindowRequestPrivate *self,
    QWebEngineNewWindowRequest::DestinationType value) {
  self->destination = value;
}

//  reads the data member QRect
//      QWebEngineNewWindowRequestPrivate::requestedGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_33QWebEngineNewWindowRequestPrivate17requestedGeometry(
    QWebEngineNewWindowRequestPrivate *self) {
  return &self->requestedGeometry;
}

//  writes the data member QRect
//      QWebEngineNewWindowRequestPrivate::requestedGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineNewWindowRequestPrivate17requestedGeometry(
    QWebEngineNewWindowRequestPrivate *self,
    const QRect *value) {
  self->requestedGeometry = *value;
}

//  reads the data member QUrl
//      QWebEngineNewWindowRequestPrivate::requestedUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_33QWebEngineNewWindowRequestPrivate12requestedUrl(
    QWebEngineNewWindowRequestPrivate *self) {
  return &self->requestedUrl;
}

//  writes the data member QUrl
//      QWebEngineNewWindowRequestPrivate::requestedUrl
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineNewWindowRequestPrivate12requestedUrl(
    QWebEngineNewWindowRequestPrivate *self,
    const QUrl *value) {
  self->requestedUrl = *value;
}

//  reads the data member bool
//      QWebEngineNewWindowRequestPrivate::isUserInitiated
extern "C" Q_DECL_EXPORT
bool ritual_get_33QWebEngineNewWindowRequestPrivate15isUserInitiated(
    QWebEngineNewWindowRequestPrivate *self) {
  return self->isUserInitiated;
}

//  writes the data member bool
//      QWebEngineNewWindowRequestPrivate::isUserInitiated
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineNewWindowRequestPrivate15isUserInitiated(
    QWebEngineNewWindowRequestPrivate *self,
    bool value) {
  self->isUserInitiated = value;
}

//  reads the data member bool
//      QWebEngineNewWindowRequestPrivate::isRequestHandled
extern "C" Q_DECL_EXPORT
bool ritual_get_33QWebEngineNewWindowRequestPrivate16isRequestHandled(
    QWebEngineNewWindowRequestPrivate *self) {
  return self->isRequestHandled;
}

//  writes the data member bool
//      QWebEngineNewWindowRequestPrivate::isRequestHandled
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineNewWindowRequestPrivate16isRequestHandled(
    QWebEngineNewWindowRequestPrivate *self,
    bool value) {
  self->isRequestHandled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineNewWindowRequestPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineNewWindowRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineNewWindowRequestPrivate>());
}
