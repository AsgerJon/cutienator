//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>

//  QJSPrimitiveUndefined::~QJSPrimitiveUndefined()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QJSPrimitiveUndefinedD1Ev(QJSPrimitiveUndefined *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJSPrimitiveUndefined::QJSPrimitiveUndefined()
extern "C" Q_DECL_EXPORT
QJSPrimitiveUndefined *ritual_ZN21QJSPrimitiveUndefinedC1Ev() {
  return new QJSPrimitiveUndefined();
}

//  QJSPrimitiveUndefined::QJSPrimitiveUndefined(const QJSPrimitiveUndefined
//      &other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveUndefined *ritual_ZN21QJSPrimitiveUndefinedC1ERKS_(
    const QJSPrimitiveUndefined *other) {
  return new QJSPrimitiveUndefined(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSPrimitiveUndefined, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveUndefined() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveUndefined>());
}
