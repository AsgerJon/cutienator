//  Written by hand on 2026-12-07, whole: the rituals of Qt's list of
//  promoted classes, 'QList<QDesignerPromotionInterface::PromotedClass>'
//  (Qt's 'QDesignerPromotionInterface::PromotedClasses'), which
//  'QDesignerPromotionInterface::promotedClasses()' gives. RitualGenerator's
//  ListExpert wrote no rituals of this list in the ritual file of
//  PromotedClass, so they are here, in the same shape: a PromotedClass
//  crosses as a value, a copy made for Python where the list gives one.
//  The cute class of the list is completed by
//  'QDesignerPromotionInterface._createPromotedClassList' of QtDesigner.
#include <QtDesigner/abstractpromotioninterface.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QList<QDesignerPromotionInterface::PromotedClass>::QList()
extern "C" Q_DECL_EXPORT
QList<QDesignerPromotionInterface::PromotedClass> *
ritual_cute_promoted_class_list_make() {
  return new QList<QDesignerPromotionInterface::PromotedClass>();
}

//  the QMetaType of QList<QDesignerPromotionInterface::PromotedClass>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_promoted_class_list_meta_type() {
  return new QMetaType(QMetaType::fromType<
      QList<QDesignerPromotionInterface::PromotedClass>>());
}

//  the QMetaSequence of QList<QDesignerPromotionInterface::PromotedClass>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_promoted_class_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QDesignerPromotionInterface::PromotedClass>>());
}

//  void QList<QDesignerPromotionInterface::PromotedClass>::append(const
//      QDesignerPromotionInterface::PromotedClass &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_promoted_class_list_add(
    QList<QDesignerPromotionInterface::PromotedClass> *self,
    const QDesignerPromotionInterface::PromotedClass *element) {
  self->append(*element);
}

//  qsizetype QList<QDesignerPromotionInterface::PromotedClass>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_cute_promoted_class_list_size(
    const QList<QDesignerPromotionInterface::PromotedClass> *self) {
  return self->size();
}

//  const QDesignerPromotionInterface::PromotedClass
//      &QList<QDesignerPromotionInterface::PromotedClass>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QDesignerPromotionInterface::PromotedClass *
ritual_cute_promoted_class_list_at(
    const QList<QDesignerPromotionInterface::PromotedClass> *self,
    long long index) {
  return new QDesignerPromotionInterface::PromotedClass(self->at(index));
}

//  QList<QDesignerPromotionInterface::PromotedClass>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_promoted_class_list_drop(
    QList<QDesignerPromotionInterface::PromotedClass> *self) {
  delete self;
}
