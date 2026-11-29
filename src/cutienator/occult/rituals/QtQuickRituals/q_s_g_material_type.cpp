//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgmaterialtype.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgmaterialtype.h>

//  QSGMaterialType::~QSGMaterialType()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSGMaterialTypeD1Ev(QSGMaterialType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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
