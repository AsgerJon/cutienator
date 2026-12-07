//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_IteratorNextForYieldStar::~instr_IteratorNextForY
//      ieldStar()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr30instr_IteratorNextForYieldStarD1Ev(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_IteratorNextForYieldStar::instr_IteratorNextForYi
//      eldStar()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_IteratorNextForYieldStar *ritual_ZN3QV44Moth5Instr30instr_IteratorNextForYieldStarC1Ev() {
  return new QV4::Moth::Instr::instr_IteratorNextForYieldStar();
}

//  QV4::Moth::Instr::instr_IteratorNextForYieldStar::instr_IteratorNextForYi
//      eldStar(const QV4::Moth::Instr::instr_IteratorNextForYieldStar
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_IteratorNextForYieldStar *ritual_ZN3QV44Moth5Instr30instr_IteratorNextForYieldStarC1ERKS2_(
    const QV4::Moth::Instr::instr_IteratorNextForYieldStar *other) {
  return new QV4::Moth::Instr::instr_IteratorNextForYieldStar(*other);
}

//  reads the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::iterator
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr30instr_IteratorNextForYieldStar8iterator(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self) {
  return self->iterator;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::iterator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr30instr_IteratorNextForYieldStar8iterator(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self,
    int value) {
  self->iterator = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::object
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr30instr_IteratorNextForYieldStar6object(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self) {
  return self->object;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::object
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr30instr_IteratorNextForYieldStar6object(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self,
    int value) {
  self->object = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::offset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr30instr_IteratorNextForYieldStar6offset(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self) {
  return self->offset;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_IteratorNextForYieldStar::offset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr30instr_IteratorNextForYieldStar6offset(
    QV4::Moth::Instr::instr_IteratorNextForYieldStar *self,
    int value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_IteratorNextForYieldStar, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_IteratorNextForYieldStar() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_IteratorNextForYieldStar>());
}
