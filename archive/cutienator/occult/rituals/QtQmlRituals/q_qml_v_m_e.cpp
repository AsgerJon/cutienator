//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvme_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlVME::enableComponentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QQmlVME23enableComponentCompleteEv() {
  QQmlVME::enableComponentComplete();
}

//  void QQmlVME::disableComponentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QQmlVME24disableComponentCompleteEv() {
  QQmlVME::disableComponentComplete();
}

//  bool QQmlVME::componentCompleteEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QQmlVME24componentCompleteEnabledEv() {
  return QQmlVME::componentCompleteEnabled();
}

//  QQmlVME::~QQmlVME()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QQmlVMED1Ev(QQmlVME *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlVME::QQmlVME()
extern "C" Q_DECL_EXPORT
QQmlVME *ritual_ZN7QQmlVMEC1Ev() {
  return new QQmlVME();
}

//  QQmlVME::QQmlVME(const QQmlVME &other)
extern "C" Q_DECL_EXPORT
QQmlVME *ritual_ZN7QQmlVMEC1ERKS_(const QQmlVME *other) {
  return new QQmlVME(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlVME, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlVME() {
  return new QMetaType(QMetaType::fromType<QQmlVME>());
}
