//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractpromotioninterface.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/abstractpromotioninterface.h>

//  QDesignerPromotionInterface::PromotedClass::~PromotedClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDesignerPromotionInterface13PromotedClassD1Ev(
    QDesignerPromotionInterface::PromotedClass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDesignerPromotionInterface::PromotedClass::PromotedClass()
extern "C" Q_DECL_EXPORT
QDesignerPromotionInterface::PromotedClass *ritual_ZN27QDesignerPromotionInterface13PromotedClassC1Ev() {
  return new QDesignerPromotionInterface::PromotedClass();
}

//  QDesignerPromotionInterface::PromotedClass::PromotedClass(const
//      QDesignerPromotionInterface::PromotedClass &other)
extern "C" Q_DECL_EXPORT
QDesignerPromotionInterface::PromotedClass *ritual_ZN27QDesignerPromotionInterface13PromotedClassC1ERKS0_(
    const QDesignerPromotionInterface::PromotedClass *other) {
  return new QDesignerPromotionInterface::PromotedClass(*other);
}

//  reads the data member QDesignerWidgetDataBaseItemInterface *
//      QDesignerPromotionInterface::PromotedClass::baseItem
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_get_27QDesignerPromotionInterface13PromotedClass8baseItem(
    QDesignerPromotionInterface::PromotedClass *self) {
  return self->baseItem;
}

//  writes the data member QDesignerWidgetDataBaseItemInterface *
//      QDesignerPromotionInterface::PromotedClass::baseItem
extern "C" Q_DECL_EXPORT
void ritual_set_27QDesignerPromotionInterface13PromotedClass8baseItem(
    QDesignerPromotionInterface::PromotedClass *self,
    QDesignerWidgetDataBaseItemInterface *value) {
  self->baseItem = value;
}

//  reads the data member QDesignerWidgetDataBaseItemInterface *
//      QDesignerPromotionInterface::PromotedClass::promotedItem
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_get_27QDesignerPromotionInterface13PromotedClass12promotedItem(
    QDesignerPromotionInterface::PromotedClass *self) {
  return self->promotedItem;
}

//  writes the data member QDesignerWidgetDataBaseItemInterface *
//      QDesignerPromotionInterface::PromotedClass::promotedItem
extern "C" Q_DECL_EXPORT
void ritual_set_27QDesignerPromotionInterface13PromotedClass12promotedItem(
    QDesignerPromotionInterface::PromotedClass *self,
    QDesignerWidgetDataBaseItemInterface *value) {
  self->promotedItem = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerPromotionInterface::PromotedClass, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerPromotionInterface_PromotedClass() {
  return new QMetaType(QMetaType::fromType<QDesignerPromotionInterface::PromotedClass>());
}
