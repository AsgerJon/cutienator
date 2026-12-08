//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgmaterialtype.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgmaterialtype.h>
#include <QtCore/qmetatype.h>

//  QSGMaterialType::QSGMaterialType()
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_ZN15QSGMaterialTypeC1Ev() {
  return new QSGMaterialType();
}

//  QSGMaterialType::QSGMaterialType(const QSGMaterialType &other)
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_ZN15QSGMaterialTypeC1ERKS_(
    const QSGMaterialType *other) {
  return new QSGMaterialType(*other);
}

//  QSGMaterialType::~QSGMaterialType()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGMaterialTypeD1Ev(QSGMaterialType *self) {
  delete self;
}

//  the QMetaType of QSGMaterialType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGMaterialType() {
  return new QMetaType(QMetaType::fromType<QSGMaterialType>());
}
