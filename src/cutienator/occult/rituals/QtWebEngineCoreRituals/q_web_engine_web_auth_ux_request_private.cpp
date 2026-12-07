//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebenginewebauthuxrequest_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginewebauthuxrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineWebAuthUxRequestPrivate::QWebEngineWebAuthUxRequestPrivate(QtWe
//      bEngineCore::AuthenticatorRequestDialogController *controller)
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthUxRequestPrivate *ritual_ZN33QWebEngineWebAuthUxRequestPrivateC1EPN15QtWebEngineCore36AuthenticatorRequestDialogControllerE(
    QtWebEngineCore::AuthenticatorRequestDialogController *controller) {
  return new QWebEngineWebAuthUxRequestPrivate(controller);
}

//  QWebEngineWebAuthUxRequestPrivate::~QWebEngineWebAuthUxRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QWebEngineWebAuthUxRequestPrivateD1Ev(
    QWebEngineWebAuthUxRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineWebAuthUxRequestPrivate::QWebEngineWebAuthUxRequestPrivate(cons
//      t QWebEngineWebAuthUxRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthUxRequestPrivate *ritual_ZN33QWebEngineWebAuthUxRequestPrivateC1ERKS_(
    const QWebEngineWebAuthUxRequestPrivate *other) {
  return new QWebEngineWebAuthUxRequestPrivate(*other);
}

//  reads the data member QWebEngineWebAuthUxRequest::WebAuthUxState
//      QWebEngineWebAuthUxRequestPrivate::m_currentState
extern "C" Q_DECL_EXPORT
QWebEngineWebAuthUxRequest::WebAuthUxState ritual_get_33QWebEngineWebAuthUxRequestPrivate14m_currentState(
    QWebEngineWebAuthUxRequestPrivate *self) {
  return self->m_currentState;
}

//  writes the data member QWebEngineWebAuthUxRequest::WebAuthUxState
//      QWebEngineWebAuthUxRequestPrivate::m_currentState
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineWebAuthUxRequestPrivate14m_currentState(
    QWebEngineWebAuthUxRequestPrivate *self,
    QWebEngineWebAuthUxRequest::WebAuthUxState value) {
  self->m_currentState = value;
}

//  reads the data member
//      QtWebEngineCore::AuthenticatorRequestDialogController *
//      QWebEngineWebAuthUxRequestPrivate::webAuthDialogController
extern "C" Q_DECL_EXPORT
QtWebEngineCore::AuthenticatorRequestDialogController *ritual_get_33QWebEngineWebAuthUxRequestPrivate23webAuthDialogController(
    QWebEngineWebAuthUxRequestPrivate *self) {
  return self->webAuthDialogController;
}

//  writes the data member
//      QtWebEngineCore::AuthenticatorRequestDialogController *
//      QWebEngineWebAuthUxRequestPrivate::webAuthDialogController
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebEngineWebAuthUxRequestPrivate23webAuthDialogController(
    QWebEngineWebAuthUxRequestPrivate *self,
    QtWebEngineCore::AuthenticatorRequestDialogController *value) {
  self->webAuthDialogController = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineWebAuthUxRequestPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineWebAuthUxRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineWebAuthUxRequestPrivate>());
}
