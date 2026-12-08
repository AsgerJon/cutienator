//  Written by dev_tooling.RitualGenerator from the records of QtLocation/6.1
//  2.0/QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/private/qdeclarativecategory_p.h>

//  reads the data member QSharedPointer<QDeclarativeCategory>
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::declCategory
extern "C" Q_DECL_EXPORT
QSharedPointer<QDeclarativeCategory> *ritual_get_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode12declCategory(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self) {
  return new QSharedPointer<QDeclarativeCategory>(self->declCategory);
}

//  writes the data member QSharedPointer<QDeclarativeCategory>
//      QDeclarativeSupportedCategoriesModel::PlaceCategoryNode::declCategory
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel17PlaceCategoryNode12declCategory(
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *self,
    const QSharedPointer<QDeclarativeCategory> *value) {
  self->declCategory = value ? *value : QSharedPointer<QDeclarativeCategory>();
}

//  a QSharedPointer<QDeclarativeCategory> Python holds (get)
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_get_QDeclarativeSupportedCategoriesModel_PlaceCategoryNode__qsp_QDeclarativeCategory(
    QSharedPointer<QDeclarativeCategory> *self) {
  return self->get();
}

//  a QSharedPointer<QDeclarativeCategory> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QDeclarativeCategory> *ritual_share_QDeclarativeSupportedCategoriesModel_PlaceCategoryNode__qsp_QDeclarativeCategory(
    QDeclarativeCategory *self) {
  return new QSharedPointer<QDeclarativeCategory>(self);
}

//  a QSharedPointer<QDeclarativeCategory> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeSupportedCategoriesModel_PlaceCategoryNode__qsp_QDeclarativeCategory(
    QSharedPointer<QDeclarativeCategory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDeclarativeSupportedCategoriesModel::PlaceCategoryNode,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDeclarativeSupportedCategoriesModel_PlaceCategoryNode() {
  return new QMetaType(QMetaType::fromType<QDeclarativeSupportedCategoriesModel::PlaceCategoryNode>());
}
