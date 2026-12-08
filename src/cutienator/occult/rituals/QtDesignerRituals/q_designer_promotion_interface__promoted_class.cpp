//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractpromotioninterface.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/abstractpromotioninterface.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  QDesignerPromotionInterface::PromotedClass::~PromotedClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDesignerPromotionInterface13PromotedClassD1Ev(
    QDesignerPromotionInterface::PromotedClass *self) {
  delete self;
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

//  the QMetaType of QDesignerPromotionInterface::PromotedClass, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerPromotionInterface_PromotedClass() {
  return new QMetaType(QMetaType::fromType<QDesignerPromotionInterface::PromotedClass>());
}

//  QList<QDesignerPromotionInterface::PromotedClass>::QList()
extern "C" Q_DECL_EXPORT
QList<QDesignerPromotionInterface::PromotedClass> *ritual_list_make_QDesignerPromotionInterface__PromotedClass() {
  return new QList<QDesignerPromotionInterface::PromotedClass>();
}

//  void QList<QDesignerPromotionInterface::PromotedClass>::append(const
//      QDesignerPromotionInterface::PromotedClass &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDesignerPromotionInterface__PromotedClass(
    QList<QDesignerPromotionInterface::PromotedClass> *self,
    const QDesignerPromotionInterface::PromotedClass *element) {
  self->append(*element);
}

//  qsizetype QList<QDesignerPromotionInterface::PromotedClass>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDesignerPromotionInterface__PromotedClass(
    const QList<QDesignerPromotionInterface::PromotedClass> *self) {
  return self->size();
}

//  const QDesignerPromotionInterface::PromotedClass
//      &QList<QDesignerPromotionInterface::PromotedClass>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QDesignerPromotionInterface::PromotedClass *ritual_list_at_QDesignerPromotionInterface__PromotedClass(
    const QList<QDesignerPromotionInterface::PromotedClass> *self,
    long long index) {
  return new QDesignerPromotionInterface::PromotedClass(self->at(index));
}

//  QList<QDesignerPromotionInterface::PromotedClass>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDesignerPromotionInterface__PromotedClass(
    QList<QDesignerPromotionInterface::PromotedClass> *self) {
  delete self;
}

//  the QMetaType of QList<QDesignerPromotionInterface::PromotedClass>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDesignerPromotionInterface__PromotedClass() {
  return new QMetaType(QMetaType::fromType<QList<QDesignerPromotionInterface::PromotedClass>>());
}

//  the QMetaSequence of QList<QDesignerPromotionInterface::PromotedClass>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDesignerPromotionInterface__PromotedClass() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDesignerPromotionInterface::PromotedClass>>());
}
