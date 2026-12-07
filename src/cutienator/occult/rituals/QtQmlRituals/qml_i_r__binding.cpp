//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::Binding::~Binding()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR7BindingD1Ev(QmlIR::Binding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::Binding::Binding()
extern "C" Q_DECL_EXPORT
QmlIR::Binding *ritual_ZN5QmlIR7BindingC1Ev() {
  return new QmlIR::Binding();
}

//  QmlIR::Binding::Binding(const QmlIR::Binding &other)
extern "C" Q_DECL_EXPORT
QmlIR::Binding *ritual_ZN5QmlIR7BindingC1ERKS0_(
    const QmlIR::Binding *other) {
  return new QmlIR::Binding(*other);
}

//  reads the data member quint32 QmlIR::Binding::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QmlIR7Binding6offset(QmlIR::Binding *self) {
  return self->offset;
}

//  writes the data member quint32 QmlIR::Binding::offset
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR7Binding6offset(QmlIR::Binding *self, quint32 value) {
  self->offset = value;
}

//  reads the data member Binding * QmlIR::Binding::next
extern "C" Q_DECL_EXPORT
QmlIR::Binding *ritual_get_5QmlIR7Binding4next(QmlIR::Binding *self) {
  return self->next;
}

//  writes the data member Binding * QmlIR::Binding::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR7Binding4next(
    QmlIR::Binding *self,
    QmlIR::Binding *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Binding, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Binding() {
  return new QMetaType(QMetaType::fromType<QmlIR::Binding>());
}
