//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qheaderview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qheaderview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHeaderViewPrivate::LayoutChangeItem::~LayoutChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QHeaderViewPrivate16LayoutChangeItemD1Ev(
    QHeaderViewPrivate::LayoutChangeItem *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qlist.h>

//  QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem()
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::LayoutChangeItem *ritual_ZN18QHeaderViewPrivate16LayoutChangeItemC1Ev() {
  return new QHeaderViewPrivate::LayoutChangeItem();
}

//  QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem(const
//      QHeaderViewPrivate::LayoutChangeItem &other)
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::LayoutChangeItem *ritual_ZN18QHeaderViewPrivate16LayoutChangeItemC1ERKS0_(
    const QHeaderViewPrivate::LayoutChangeItem *other) {
  return new QHeaderViewPrivate::LayoutChangeItem(*other);
}

//  reads the data member QPersistentModelIndex
//      QHeaderViewPrivate::LayoutChangeItem::index
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_18QHeaderViewPrivate16LayoutChangeItem5index(
    QHeaderViewPrivate::LayoutChangeItem *self) {
  return &self->index;
}

//  writes the data member QPersistentModelIndex
//      QHeaderViewPrivate::LayoutChangeItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate16LayoutChangeItem5index(
    QHeaderViewPrivate::LayoutChangeItem *self,
    const QPersistentModelIndex *value) {
  self->index = *value;
}

//  reads the data member SectionItem
//      QHeaderViewPrivate::LayoutChangeItem::section
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::SectionItem *ritual_get_18QHeaderViewPrivate16LayoutChangeItem7section(
    QHeaderViewPrivate::LayoutChangeItem *self) {
  return &self->section;
}

//  writes the data member SectionItem
//      QHeaderViewPrivate::LayoutChangeItem::section
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate16LayoutChangeItem7section(
    QHeaderViewPrivate::LayoutChangeItem *self,
    const QHeaderViewPrivate::SectionItem *value) {
  self->section = *value;
}

//  QList<QHeaderViewPrivate::LayoutChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QHeaderViewPrivate::LayoutChangeItem> *ritual_list_make_QHeaderViewPrivate__LayoutChangeItem() {
  return new QList<QHeaderViewPrivate::LayoutChangeItem>();
}

//  void QList<QHeaderViewPrivate::LayoutChangeItem>::append(const
//      QHeaderViewPrivate::LayoutChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHeaderViewPrivate__LayoutChangeItem(
    QList<QHeaderViewPrivate::LayoutChangeItem> *self,
    const QHeaderViewPrivate::LayoutChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<QHeaderViewPrivate::LayoutChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHeaderViewPrivate__LayoutChangeItem(
    const QList<QHeaderViewPrivate::LayoutChangeItem> *self) {
  return self->size();
}

//  const QHeaderViewPrivate::LayoutChangeItem
//      &QList<QHeaderViewPrivate::LayoutChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::LayoutChangeItem *ritual_list_at_QHeaderViewPrivate__LayoutChangeItem(
    const QList<QHeaderViewPrivate::LayoutChangeItem> *self,
    long long index) {
  return new QHeaderViewPrivate::LayoutChangeItem(self->at(index));
}

//  QList<QHeaderViewPrivate::LayoutChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHeaderViewPrivate__LayoutChangeItem(
    QList<QHeaderViewPrivate::LayoutChangeItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  the QMetaType of QHeaderViewPrivate::LayoutChangeItem, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHeaderViewPrivate_LayoutChangeItem() {
  return new QMetaType(QMetaType::fromType<QHeaderViewPrivate::LayoutChangeItem>());
}

//  the QMetaType of QList<QHeaderViewPrivate::LayoutChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHeaderViewPrivate__LayoutChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<QHeaderViewPrivate::LayoutChangeItem>>());
}

//  the QMetaSequence of QList<QHeaderViewPrivate::LayoutChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHeaderViewPrivate__LayoutChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHeaderViewPrivate::LayoutChangeItem>>());
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
