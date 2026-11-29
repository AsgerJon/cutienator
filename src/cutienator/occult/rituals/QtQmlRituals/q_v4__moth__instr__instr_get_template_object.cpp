//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_GetTemplateObject::~instr_GetTemplateObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr23instr_GetTemplateObjectD1Ev(
    QV4::Moth::Instr::instr_GetTemplateObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_GetTemplateObject::instr_GetTemplateObject()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetTemplateObject *ritual_ZN3QV44Moth5Instr23instr_GetTemplateObjectC1Ev() {
  return new QV4::Moth::Instr::instr_GetTemplateObject();
}

//  QV4::Moth::Instr::instr_GetTemplateObject::instr_GetTemplateObject(const
//      QV4::Moth::Instr::instr_GetTemplateObject &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetTemplateObject *ritual_ZN3QV44Moth5Instr23instr_GetTemplateObjectC1ERKS2_(
    const QV4::Moth::Instr::instr_GetTemplateObject *other) {
  return new QV4::Moth::Instr::instr_GetTemplateObject(*other);
}

//  reads the data member int
//      QV4::Moth::Instr::instr_GetTemplateObject::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr23instr_GetTemplateObject5index(
    QV4::Moth::Instr::instr_GetTemplateObject *self) {
  return self->index;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_GetTemplateObject::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr23instr_GetTemplateObject5index(
    QV4::Moth::Instr::instr_GetTemplateObject *self,
    int value) {
  self->index = value;
}
