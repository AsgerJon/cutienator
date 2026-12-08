//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>
#include <QtCore/qmetatype.h>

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

//  QJSPrimitiveUndefined::~QJSPrimitiveUndefined()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QJSPrimitiveUndefinedD1Ev(QJSPrimitiveUndefined *self) {
  delete self;
}

//  the QMetaType of QJSPrimitiveUndefined, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveUndefined() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveUndefined>());
}
