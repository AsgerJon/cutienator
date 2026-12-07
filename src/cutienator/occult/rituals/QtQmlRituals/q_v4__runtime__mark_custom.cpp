//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Runtime::MarkCustom::call(const Value &toBeMarked)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime10MarkCustom4callERKNS_5ValueE(
    const QV4::Value *toBeMarked) {
  QV4::Runtime::MarkCustom::call(*toBeMarked);
}

//  QV4::Runtime::MarkCustom::~MarkCustom()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime10MarkCustomD1Ev(QV4::Runtime::MarkCustom *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::MarkCustom::MarkCustom()
extern "C" Q_DECL_EXPORT
QV4::Runtime::MarkCustom *ritual_ZN3QV47Runtime10MarkCustomC1Ev() {
  return new QV4::Runtime::MarkCustom();
}

//  QV4::Runtime::MarkCustom::MarkCustom(const QV4::Runtime::MarkCustom
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::MarkCustom *ritual_ZN3QV47Runtime10MarkCustomC1ERKS1_(
    const QV4::Runtime::MarkCustom *other) {
  return new QV4::Runtime::MarkCustom(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::MarkCustom, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_MarkCustom() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::MarkCustom>());
}
