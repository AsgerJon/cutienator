//  Written by dev_tooling.RitualGenerator from the records of QtLocation/6.1
//  2.0/QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::PlaceCategoryNod
//      e()
extern "C" Q_DECL_EXPORT
QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *ritual_ZN36QDeclarativeSupportedCategoriesModel17PlaceCategoryNodeC1Ev() {
  return new QDeclarativeSupportedCategoriesModel::PlaceCategoryNode();
}

//  reads the data member QString
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::parentId
extern "C" Q_DECL_EXPORT
QString *ritual_get_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode8parentId(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self) {
  return new QString(self->parentId);
}

//  writes the data member QString
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::parentId
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode8parentId(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self,
    const QString *value) {
  self->parentId = *value;
}

//  reads the data member QStringList
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::childIds
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode8childIds(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self) {
  return &self->childIds;
}

//  writes the data member QStringList
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::childIds
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode8childIds(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self,
    const QList<QString> *value) {
  self->childIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::~PlaceCategoryNo
//      de()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel17PlaceCategoryNodeD1Ev(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self) {
  delete self;
}
