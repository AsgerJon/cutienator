//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_GetLookup::~instr_GetLookup()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr15instr_GetLookupD1Ev(
    QV4::Moth::Instr::instr_GetLookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_GetLookup::instr_GetLookup()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetLookup *ritual_ZN3QV44Moth5Instr15instr_GetLookupC1Ev() {
  return new QV4::Moth::Instr::instr_GetLookup();
}

//  QV4::Moth::Instr::instr_GetLookup::instr_GetLookup(const
//      QV4::Moth::Instr::instr_GetLookup &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetLookup *ritual_ZN3QV44Moth5Instr15instr_GetLookupC1ERKS2_(
    const QV4::Moth::Instr::instr_GetLookup *other) {
  return new QV4::Moth::Instr::instr_GetLookup(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_GetLookup::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr15instr_GetLookup5index(
    QV4::Moth::Instr::instr_GetLookup *self) {
  return self->index;
}

//  writes the data member int QV4::Moth::Instr::instr_GetLookup::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15instr_GetLookup5index(
    QV4::Moth::Instr::instr_GetLookup *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_GetLookup, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_GetLookup() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_GetLookup>());
}
