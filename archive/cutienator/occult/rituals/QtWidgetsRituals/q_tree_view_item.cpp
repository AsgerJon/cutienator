//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtreeview_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtreeview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTreeViewItem::QTreeViewItem()
extern "C" Q_DECL_EXPORT
QTreeViewItem *ritual_ZN13QTreeViewItemC1Ev() {
  return new QTreeViewItem();
}

//  QTreeViewItem::~QTreeViewItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTreeViewItemD1Ev(QTreeViewItem *self) {
  delete self;
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qlist.h>

//  QTreeViewItem::QTreeViewItem(const QTreeViewItem &other)
extern "C" Q_DECL_EXPORT
QTreeViewItem *ritual_ZN13QTreeViewItemC1ERKS_(const QTreeViewItem *other) {
  return new QTreeViewItem(*other);
}

//  reads the data member QModelIndex QTreeViewItem::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_13QTreeViewItem5index(QTreeViewItem *self) {
  return &self->index;
}

//  writes the data member QModelIndex QTreeViewItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem5index(
    QTreeViewItem *self,
    const QModelIndex *value) {
  self->index = *value;
}

//  reads the data member int QTreeViewItem::parentItem
extern "C" Q_DECL_EXPORT
int ritual_get_13QTreeViewItem10parentItem(QTreeViewItem *self) {
  return self->parentItem;
}

//  writes the data member int QTreeViewItem::parentItem
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem10parentItem(QTreeViewItem *self, int value) {
  self->parentItem = value;
}

//  reads the data member uint QTreeViewItem::expanded
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem8expanded(QTreeViewItem *self) {
  return self->expanded;
}

//  writes the data member uint QTreeViewItem::expanded
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem8expanded(QTreeViewItem *self, uint value) {
  self->expanded = value;
}

//  reads the data member uint QTreeViewItem::spanning
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem8spanning(QTreeViewItem *self) {
  return self->spanning;
}

//  writes the data member uint QTreeViewItem::spanning
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem8spanning(QTreeViewItem *self, uint value) {
  self->spanning = value;
}

//  reads the data member uint QTreeViewItem::hasChildren
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem11hasChildren(QTreeViewItem *self) {
  return self->hasChildren;
}

//  writes the data member uint QTreeViewItem::hasChildren
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem11hasChildren(
    QTreeViewItem *self,
    uint value) {
  self->hasChildren = value;
}

//  reads the data member uint QTreeViewItem::hasMoreSiblings
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem15hasMoreSiblings(QTreeViewItem *self) {
  return self->hasMoreSiblings;
}

//  writes the data member uint QTreeViewItem::hasMoreSiblings
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem15hasMoreSiblings(
    QTreeViewItem *self,
    uint value) {
  self->hasMoreSiblings = value;
}

//  reads the data member uint QTreeViewItem::total
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem5total(QTreeViewItem *self) {
  return self->total;
}

//  writes the data member uint QTreeViewItem::total
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem5total(QTreeViewItem *self, uint value) {
  self->total = value;
}

//  reads the data member uint QTreeViewItem::level
extern "C" Q_DECL_EXPORT
uint ritual_get_13QTreeViewItem5level(QTreeViewItem *self) {
  return self->level;
}

//  writes the data member uint QTreeViewItem::level
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem5level(QTreeViewItem *self, uint value) {
  self->level = value;
}

//  reads the data member int QTreeViewItem::height
extern "C" Q_DECL_EXPORT
int ritual_get_13QTreeViewItem6height(QTreeViewItem *self) {
  return self->height;
}

//  writes the data member int QTreeViewItem::height
extern "C" Q_DECL_EXPORT
void ritual_set_13QTreeViewItem6height(QTreeViewItem *self, int value) {
  self->height = value;
}

//  QList<QTreeViewItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QTreeViewItem> *ritual_list_make_QTreeViewItem() {
  return new QList<QTreeViewItem>();
}

//  void QList<QTreeViewItem>::append(const QTreeViewItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTreeViewItem(
    QList<QTreeViewItem> *self,
    const QTreeViewItem *element) {
  self->append(*element);
}

//  qsizetype QList<QTreeViewItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTreeViewItem(const QList<QTreeViewItem> *self) {
  return self->size();
}

//  const QTreeViewItem &QList<QTreeViewItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTreeViewItem *ritual_list_at_QTreeViewItem(
    const QList<QTreeViewItem> *self,
    long long index) {
  return new QTreeViewItem(self->at(index));
}

//  QList<QTreeViewItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTreeViewItem(QList<QTreeViewItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)

//  the QMetaType of QTreeViewItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTreeViewItem() {
  return new QMetaType(QMetaType::fromType<QTreeViewItem>());
}

//  the QMetaType of QList<QTreeViewItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTreeViewItem() {
  return new QMetaType(QMetaType::fromType<QList<QTreeViewItem>>());
}

//  the QMetaSequence of QList<QTreeViewItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTreeViewItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTreeViewItem>>());
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)
