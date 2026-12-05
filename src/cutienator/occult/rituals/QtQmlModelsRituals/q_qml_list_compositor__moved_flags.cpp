//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistcompositor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmllistcompositor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlListCompositor::MovedFlags::MovedFlags()
extern "C" Q_DECL_EXPORT
QQmlListCompositor::MovedFlags *ritual_ZN18QQmlListCompositor10MovedFlagsC1Ev() {
  return new QQmlListCompositor::MovedFlags();
}

//  QQmlListCompositor::MovedFlags::MovedFlags(int moveId, uint flags)
extern "C" Q_DECL_EXPORT
QQmlListCompositor::MovedFlags *ritual_ZN18QQmlListCompositor10MovedFlagsC1Eij(
    int moveId,
    uint flags) {
  return new QQmlListCompositor::MovedFlags(moveId, flags);
}

//  reads the data member int QQmlListCompositor::MovedFlags::moveId
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlListCompositor10MovedFlags6moveId(
    QQmlListCompositor::MovedFlags *self) {
  return self->moveId;
}

//  writes the data member int QQmlListCompositor::MovedFlags::moveId
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor10MovedFlags6moveId(
    QQmlListCompositor::MovedFlags *self,
    int value) {
  self->moveId = value;
}

//  reads the data member uint QQmlListCompositor::MovedFlags::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_18QQmlListCompositor10MovedFlags5flags(
    QQmlListCompositor::MovedFlags *self) {
  return self->flags;
}

//  writes the data member uint QQmlListCompositor::MovedFlags::flags
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor10MovedFlags5flags(
    QQmlListCompositor::MovedFlags *self,
    uint value) {
  self->flags = value;
}

#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)

//  QQmlListCompositor::MovedFlags::~MovedFlags()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlListCompositor10MovedFlagsD1Ev(
    QQmlListCompositor::MovedFlags *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
