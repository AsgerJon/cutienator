//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4vme_moth_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4vme_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::VME::~VME()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth3VMED1Ev(QV4::Moth::VME *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::VME::VME()
extern "C" Q_DECL_EXPORT
QV4::Moth::VME *ritual_ZN3QV44Moth3VMEC1Ev() {
  return new QV4::Moth::VME();
}

//  QV4::Moth::VME::VME(const QV4::Moth::VME &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::VME *ritual_ZN3QV44Moth3VMEC1ERKS1_(const QV4::Moth::VME *other) {
  return new QV4::Moth::VME(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::VME, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_VME() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::VME>());
}
