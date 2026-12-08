//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  StackSlot QV4::Moth::StackSlot::createRegister(int index)
extern "C" Q_DECL_EXPORT
QV4::Moth::StackSlot *ritual_ZN3QV44Moth9StackSlot14createRegisterEi(
    int index) {
  return new QV4::Moth::StackSlot(
      QV4::Moth::StackSlot::createRegister(
          index));
}

//  int QV4::Moth::StackSlot::stackSlot() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth9StackSlot9stackSlotEv(
    const QV4::Moth::StackSlot *self) {
  return self->stackSlot();
}

//  int QV4::Moth::StackSlot::operator int() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth9StackSlotcviEv(const QV4::Moth::StackSlot *self) {
  return self->operator int();
}

//  QV4::Moth::StackSlot::~StackSlot()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth9StackSlotD1Ev(QV4::Moth::StackSlot *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::StackSlot::StackSlot()
extern "C" Q_DECL_EXPORT
QV4::Moth::StackSlot *ritual_ZN3QV44Moth9StackSlotC1Ev() {
  return new QV4::Moth::StackSlot();
}

//  QV4::Moth::StackSlot::StackSlot(const QV4::Moth::StackSlot &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::StackSlot *ritual_ZN3QV44Moth9StackSlotC1ERKS1_(
    const QV4::Moth::StackSlot *other) {
  return new QV4::Moth::StackSlot(*other);
}

//  reads the data member int QV4::Moth::StackSlot::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth9StackSlot5index(QV4::Moth::StackSlot *self) {
  return self->index;
}

//  writes the data member int QV4::Moth::StackSlot::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth9StackSlot5index(
    QV4::Moth::StackSlot *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::StackSlot, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_StackSlot() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::StackSlot>());
}
