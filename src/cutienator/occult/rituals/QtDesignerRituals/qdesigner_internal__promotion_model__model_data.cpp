//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/promotionmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/promotionmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool qdesigner_internal::PromotionModel::ModelData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal14PromotionModel9ModelData7isValidEv(
    const qdesigner_internal::PromotionModel::ModelData *self) {
  return self->isValid();
}

//  qdesigner_internal::PromotionModel::ModelData::~ModelData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PromotionModel9ModelDataD1Ev(
    qdesigner_internal::PromotionModel::ModelData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::PromotionModel::ModelData::ModelData()
extern "C" Q_DECL_EXPORT
qdesigner_internal::PromotionModel::ModelData *ritual_ZN18qdesigner_internal14PromotionModel9ModelDataC1Ev() {
  return new qdesigner_internal::PromotionModel::ModelData();
}

//  qdesigner_internal::PromotionModel::ModelData::ModelData(const
//      qdesigner_internal::PromotionModel::ModelData &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PromotionModel::ModelData *ritual_ZN18qdesigner_internal14PromotionModel9ModelDataC1ERKS1_(
    const qdesigner_internal::PromotionModel::ModelData *other) {
  return new qdesigner_internal::PromotionModel::ModelData(*other);
}

//  reads the data member QDesignerWidgetDataBaseItemInterface *
//      qdesigner_internal::PromotionModel::ModelData::baseItem
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_get_18qdesigner_internal14PromotionModel9ModelData8baseItem(
    qdesigner_internal::PromotionModel::ModelData *self) {
  return self->baseItem;
}

//  writes the data member QDesignerWidgetDataBaseItemInterface *
//      qdesigner_internal::PromotionModel::ModelData::baseItem
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14PromotionModel9ModelData8baseItem(
    qdesigner_internal::PromotionModel::ModelData *self,
    QDesignerWidgetDataBaseItemInterface *value) {
  self->baseItem = value;
}

//  reads the data member QDesignerWidgetDataBaseItemInterface *
//      qdesigner_internal::PromotionModel::ModelData::promotedItem
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_get_18qdesigner_internal14PromotionModel9ModelData12promotedItem(
    qdesigner_internal::PromotionModel::ModelData *self) {
  return self->promotedItem;
}

//  writes the data member QDesignerWidgetDataBaseItemInterface *
//      qdesigner_internal::PromotionModel::ModelData::promotedItem
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14PromotionModel9ModelData12promotedItem(
    qdesigner_internal::PromotionModel::ModelData *self,
    QDesignerWidgetDataBaseItemInterface *value) {
  self->promotedItem = value;
}

//  reads the data member bool
//      qdesigner_internal::PromotionModel::ModelData::referenced
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal14PromotionModel9ModelData10referenced(
    qdesigner_internal::PromotionModel::ModelData *self) {
  return self->referenced;
}

//  writes the data member bool
//      qdesigner_internal::PromotionModel::ModelData::referenced
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14PromotionModel9ModelData10referenced(
    qdesigner_internal::PromotionModel::ModelData *self,
    bool value) {
  self->referenced = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::PromotionModel::ModelData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_PromotionModel_ModelData() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::PromotionModel::ModelData>());
}
