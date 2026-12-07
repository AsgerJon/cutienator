//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlnotifier_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlnotifier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlNotifier::QQmlNotifier()
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_ZN12QQmlNotifierC1Ev() {
  return new QQmlNotifier();
}

//  QQmlNotifier::~QQmlNotifier()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlNotifierD1Ev(QQmlNotifier *self) {
  delete self;
}

//  void QQmlNotifier::notify()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlNotifier6notifyEv(QQmlNotifier *self) {
  self->notify();
}

//  void QQmlNotifier::connect(QQmlNotifierEndpoint *endpoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlNotifier7connectEP20QQmlNotifierEndpoint(
    QQmlNotifier *self,
    QQmlNotifierEndpoint *endpoint) {
  self->connect(endpoint);
}

//  void QQmlNotifier::notify(QQmlData *ddata, int notifierIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlNotifier6notifyEP8QQmlDatai(
    QQmlData *ddata,
    int notifierIndex) {
  QQmlNotifier::notify(ddata, notifierIndex);
}

//  void QQmlNotifier::emitNotify(QQmlNotifierEndpoint *a0, void **a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlNotifier10emitNotifyEP20QQmlNotifierEndpointPPv(
    QQmlNotifierEndpoint *a0,
    void **a) {
  QQmlNotifier::emitNotify(a0, a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlNotifier::QQmlNotifier(const QQmlNotifier &other)
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_ZN12QQmlNotifierC1ERKS_(const QQmlNotifier *other) {
  return new QQmlNotifier(*other);
}

//  reads the data member QQmlNotifierEndpoint * QQmlNotifier::endpoints
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_get_12QQmlNotifier9endpoints(
    QQmlNotifier *self) {
  return self->endpoints;
}

//  writes the data member QQmlNotifierEndpoint * QQmlNotifier::endpoints
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlNotifier9endpoints(
    QQmlNotifier *self,
    QQmlNotifierEndpoint *value) {
  self->endpoints = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlNotifier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNotifier() {
  return new QMetaType(QMetaType::fromType<QQmlNotifier>());
}
