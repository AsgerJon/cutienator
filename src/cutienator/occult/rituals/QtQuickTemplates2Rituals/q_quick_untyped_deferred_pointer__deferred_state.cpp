//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickdeferredpointer_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickdeferredpointer_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickUntypedDeferredPointer::DeferredState::DeferredState()
extern "C" Q_DECL_EXPORT
QQuickUntypedDeferredPointer::DeferredState *ritual_ZN28QQuickUntypedDeferredPointer13DeferredStateC1Ev() {
  return new QQuickUntypedDeferredPointer::DeferredState();
}

//  reads the data member void *
//      QQuickUntypedDeferredPointer::DeferredState::value
extern "C" Q_DECL_EXPORT
void *ritual_get_28QQuickUntypedDeferredPointer13DeferredState5value(
    QQuickUntypedDeferredPointer::DeferredState *self) {
  return self->value;
}

//  writes the data member void *
//      QQuickUntypedDeferredPointer::DeferredState::value
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickUntypedDeferredPointer13DeferredState5value(
    QQuickUntypedDeferredPointer::DeferredState *self,
    void *value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickUntypedDeferredPointer::DeferredState::~DeferredState()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickUntypedDeferredPointer13DeferredStateD1Ev(
    QQuickUntypedDeferredPointer::DeferredState *self) {
  delete self;
}
