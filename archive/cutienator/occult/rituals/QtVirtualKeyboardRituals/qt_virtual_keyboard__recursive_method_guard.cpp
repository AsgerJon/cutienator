//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/recursivemethodguard_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/private/recursivemethodguard_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtVirtualKeyboard::RecursiveMethodGuard::RecursiveMethodGuard(bool &flag)
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::RecursiveMethodGuard *ritual_ZN17QtVirtualKeyboard20RecursiveMethodGuardC1ERb(
    bool *flag) {
  return new QtVirtualKeyboard::RecursiveMethodGuard(*flag);
}

//  QtVirtualKeyboard::RecursiveMethodGuard::~RecursiveMethodGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20RecursiveMethodGuardD1Ev(
    QtVirtualKeyboard::RecursiveMethodGuard *self) {
  delete self;
}

//  bool QtVirtualKeyboard::RecursiveMethodGuard::locked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtVirtualKeyboard20RecursiveMethodGuard6lockedEv(
    const QtVirtualKeyboard::RecursiveMethodGuard *self) {
  return self->locked();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const bool
//      QtVirtualKeyboard::RecursiveMethodGuard::m_acquired
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard20RecursiveMethodGuard10m_acquired(
    QtVirtualKeyboard::RecursiveMethodGuard *self) {
  return self->m_acquired;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtVirtualKeyboard::RecursiveMethodGuard, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtVirtualKeyboard_RecursiveMethodGuard() {
  return new QMetaType(QMetaType::fromType<QtVirtualKeyboard::RecursiveMethodGuard>());
}
