//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Bool QV4::Runtime::CompareGreaterEqual::call(const Value &a0, const Value
//      &a1)
extern "C" Q_DECL_EXPORT
QV4::Bool ritual_ZN3QV47Runtime19CompareGreaterEqual4callERKNS_5ValueES4_(
    const QV4::Value *a0,
    const QV4::Value *a1) {
  return QV4::Runtime::CompareGreaterEqual::call(*a0, *a1);
}

//  QV4::Runtime::CompareGreaterEqual::~CompareGreaterEqual()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime19CompareGreaterEqualD1Ev(
    QV4::Runtime::CompareGreaterEqual *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual()
extern "C" Q_DECL_EXPORT
QV4::Runtime::CompareGreaterEqual *ritual_ZN3QV47Runtime19CompareGreaterEqualC1Ev() {
  return new QV4::Runtime::CompareGreaterEqual();
}

//  QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual(const
//      QV4::Runtime::CompareGreaterEqual &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::CompareGreaterEqual *ritual_ZN3QV47Runtime19CompareGreaterEqualC1ERKS1_(
    const QV4::Runtime::CompareGreaterEqual *other) {
  return new QV4::Runtime::CompareGreaterEqual(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::CompareGreaterEqual, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_CompareGreaterEqual() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::CompareGreaterEqual>());
}
