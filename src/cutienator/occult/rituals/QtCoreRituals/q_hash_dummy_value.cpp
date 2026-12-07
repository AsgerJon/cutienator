//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qhash.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qhash.h>

//  QHashDummyValue::QHashDummyValue()
extern "C" Q_DECL_EXPORT
QHashDummyValue *ritual_ZN15QHashDummyValueC1Ev() {
  return new QHashDummyValue();
}

//  bool operator==(QHashDummyValue a0, QHashDummyValue a1)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq15QHashDummyValueS_(
    const QHashDummyValue *a0,
    const QHashDummyValue *a1) {
  return operator==(*a0, *a1);
}

#if !defined(__cpp_impl_three_way_comparison)
//  bool operator!=(QHashDummyValue a0, QHashDummyValue a1)
extern "C" Q_DECL_EXPORT
bool ritual_Zne15QHashDummyValueS_(
    const QHashDummyValue *a0,
    const QHashDummyValue *a1) {
  return operator!=(*a0, *a1);
}
#endif  // !defined(__cpp_impl_three_way_comparison)

//  QHashDummyValue::~QHashDummyValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHashDummyValueD1Ev(QHashDummyValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHashDummyValue::QHashDummyValue(const QHashDummyValue &other)
extern "C" Q_DECL_EXPORT
QHashDummyValue *ritual_ZN15QHashDummyValueC1ERKS_(
    const QHashDummyValue *other) {
  return new QHashDummyValue(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHashDummyValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHashDummyValue() {
  return new QMetaType(QMetaType::fromType<QHashDummyValue>());
}
