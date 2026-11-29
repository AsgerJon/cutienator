//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickstate_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickStateOperation *QQuickStateOperationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickStateOperation *ritual_ZN27QQuickStateOperationPrivate6q_funcEv(
    QQuickStateOperationPrivate *self) {
  return self->q_func();
}

//  const QQuickStateOperation *QQuickStateOperationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickStateOperation *ritual_ZNK27QQuickStateOperationPrivate6q_funcEv(
    const QQuickStateOperationPrivate *self) {
  return self->q_func();
}

//  QQuickStateOperationPrivate::QQuickStateOperationPrivate()
extern "C" Q_DECL_EXPORT
QQuickStateOperationPrivate *ritual_ZN27QQuickStateOperationPrivateC1Ev() {
  return new QQuickStateOperationPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickState * QQuickStateOperationPrivate::m_state
extern "C" Q_DECL_EXPORT
QQuickState *ritual_get_27QQuickStateOperationPrivate7m_state(
    QQuickStateOperationPrivate *self) {
  return self->m_state;
}

//  writes the data member QQuickState * QQuickStateOperationPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickStateOperationPrivate7m_state(
    QQuickStateOperationPrivate *self,
    QQuickState *value) {
  self->m_state = value;
}
