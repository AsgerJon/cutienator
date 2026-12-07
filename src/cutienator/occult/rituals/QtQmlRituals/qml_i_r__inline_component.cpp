//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::InlineComponent::~InlineComponent()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR15InlineComponentD1Ev(QmlIR::InlineComponent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::InlineComponent::InlineComponent()
extern "C" Q_DECL_EXPORT
QmlIR::InlineComponent *ritual_ZN5QmlIR15InlineComponentC1Ev() {
  return new QmlIR::InlineComponent();
}

//  QmlIR::InlineComponent::InlineComponent(const QmlIR::InlineComponent
//      &other)
extern "C" Q_DECL_EXPORT
QmlIR::InlineComponent *ritual_ZN5QmlIR15InlineComponentC1ERKS0_(
    const QmlIR::InlineComponent *other) {
  return new QmlIR::InlineComponent(*other);
}

//  reads the data member InlineComponent * QmlIR::InlineComponent::next
extern "C" Q_DECL_EXPORT
QmlIR::InlineComponent *ritual_get_5QmlIR15InlineComponent4next(
    QmlIR::InlineComponent *self) {
  return self->next;
}

//  writes the data member InlineComponent * QmlIR::InlineComponent::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR15InlineComponent4next(
    QmlIR::InlineComponent *self,
    QmlIR::InlineComponent *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::InlineComponent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_InlineComponent() {
  return new QMetaType(QMetaType::fromType<QmlIR::InlineComponent>());
}
