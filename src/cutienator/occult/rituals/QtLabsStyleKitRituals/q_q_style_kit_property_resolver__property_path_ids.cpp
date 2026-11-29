//  Written by dev_tooling.RitualGenerator from the records of QtLabsStyleKit
//  /6.12.0/QtLabsStyleKit/private/qqstylekitpropertyresolver_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitpropertyresolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQStyleKitPropertyResolver::PropertyPathIds::~PropertyPathIds()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsD1Ev(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQStyleKitPropertyResolver::PropertyPathIds::PropertyPathIds()
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyResolver::PropertyPathIds *ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsC1Ev() {
  return new QQStyleKitPropertyResolver::PropertyPathIds();
}

//  QQStyleKitPropertyResolver::PropertyPathIds::PropertyPathIds(const
//      QQStyleKitPropertyResolver::PropertyPathIds &other)
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyResolver::PropertyPathIds *ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsC1ERKS0_(
    const QQStyleKitPropertyResolver::PropertyPathIds *other) {
  return new QQStyleKitPropertyResolver::PropertyPathIds(*other);
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::property
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds8property(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->property;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::property
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds8property(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->property = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::alternative
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds11alternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->alternative;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::alternative
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds11alternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->alternative = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeProperty
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds15subTypeProperty(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->subTypeProperty;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeProperty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds15subTypeProperty(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->subTypeProperty = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeAlternative
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds18subTypeAlternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->subTypeAlternative;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeAlternative
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds18subTypeAlternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->subTypeAlternative = *value;
}
