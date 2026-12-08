//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>
#include <QtCore/qmetatype.h>

//  QJSPrimitiveNull::QJSPrimitiveNull()
extern "C" Q_DECL_EXPORT
QJSPrimitiveNull *ritual_ZN16QJSPrimitiveNullC1Ev() {
  return new QJSPrimitiveNull();
}

//  QJSPrimitiveNull::QJSPrimitiveNull(const QJSPrimitiveNull &other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveNull *ritual_ZN16QJSPrimitiveNullC1ERKS_(
    const QJSPrimitiveNull *other) {
  return new QJSPrimitiveNull(*other);
}

//  QJSPrimitiveNull::~QJSPrimitiveNull()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QJSPrimitiveNullD1Ev(QJSPrimitiveNull *self) {
  delete self;
}

//  the QMetaType of QJSPrimitiveNull, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveNull() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveNull>());
}
