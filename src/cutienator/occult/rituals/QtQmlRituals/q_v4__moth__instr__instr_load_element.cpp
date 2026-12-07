//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_LoadElement::~instr_LoadElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr17instr_LoadElementD1Ev(
    QV4::Moth::Instr::instr_LoadElement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_LoadElement::instr_LoadElement()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadElement *ritual_ZN3QV44Moth5Instr17instr_LoadElementC1Ev() {
  return new QV4::Moth::Instr::instr_LoadElement();
}

//  QV4::Moth::Instr::instr_LoadElement::instr_LoadElement(const
//      QV4::Moth::Instr::instr_LoadElement &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadElement *ritual_ZN3QV44Moth5Instr17instr_LoadElementC1ERKS2_(
    const QV4::Moth::Instr::instr_LoadElement *other) {
  return new QV4::Moth::Instr::instr_LoadElement(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_LoadElement::base
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr17instr_LoadElement4base(
    QV4::Moth::Instr::instr_LoadElement *self) {
  return self->base;
}

//  writes the data member int QV4::Moth::Instr::instr_LoadElement::base
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17instr_LoadElement4base(
    QV4::Moth::Instr::instr_LoadElement *self,
    int value) {
  self->base = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_LoadElement, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_LoadElement() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_LoadElement>());
}
