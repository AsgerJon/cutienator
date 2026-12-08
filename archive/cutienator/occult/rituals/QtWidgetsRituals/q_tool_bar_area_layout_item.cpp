//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtoolbararealayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtoolbararealayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/QWidgetItem>
#include <QtWidgets/QToolBar>
#include <QtWidgets/QStyleOption>
#include <QtWidgets/QApplication>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qtoolbararealayout_p.h>
#include <QtWidgets/private/qmainwindowlayout_p.h>
#include <QtWidgets/private/qtoolbarlayout_p.h>
#include <QtWidgets/private/qtoolbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/widgets/qtoolbararealayout.cpp, line 55, as _ZNK22QToolBarAreaLayoutItem4skipEv
inline bool QToolBarAreaLayoutItem::skip() const
{
    if (gap)
        return false;
    return widgetItem == nullptr || widgetItem->isEmpty();
}

//  from src/widgets/widgets/qtoolbararealayout.cpp, line 26, as _ZNK22QToolBarAreaLayoutItem11minimumSizeEv
inline QSize QToolBarAreaLayoutItem::minimumSize() const
{
    if (skip())
        return QSize(0, 0);
    return qSmartMinSize(static_cast<QWidgetItem*>(widgetItem));
}

//  from src/widgets/widgets/qtoolbararealayout.cpp, line 33, as _ZNK22QToolBarAreaLayoutItem8sizeHintEv
inline QSize QToolBarAreaLayoutItem::sizeHint() const
{
    if (skip())
        return QSize(0, 0);

    return realSizeHint();
}

//  from src/widgets/widgets/qtoolbararealayout.cpp, line 42, as _ZNK22QToolBarAreaLayoutItem12realSizeHintEv
inline QSize QToolBarAreaLayoutItem::realSizeHint() const
{
    QWidget *wid = widgetItem->widget();
    QSize s = wid->sizeHint().expandedTo(wid->minimumSizeHint());
    if (wid->sizePolicy().horizontalPolicy() == QSizePolicy::Ignored)
        s.setWidth(0);
    if (wid->sizePolicy().verticalPolicy() == QSizePolicy::Ignored)
        s.setHeight(0);
    s = s.boundedTo(wid->maximumSize())
        .expandedTo(wid->minimumSize());
    return s;
}
//  -----------------------------------------------------------------------

//  QToolBarAreaLayoutItem::QToolBarAreaLayoutItem(QLayoutItem *item)
extern "C" Q_DECL_EXPORT
QToolBarAreaLayoutItem *ritual_ZN22QToolBarAreaLayoutItemC1EP11QLayoutItem(
    QLayoutItem *item) {
  return new QToolBarAreaLayoutItem(item);
}

//  bool QToolBarAreaLayoutItem::skip() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QToolBarAreaLayoutItem4skipEv(
    const QToolBarAreaLayoutItem *self) {
  return self->skip();
}

//  QSize QToolBarAreaLayoutItem::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QToolBarAreaLayoutItem11minimumSizeEv(
    const QToolBarAreaLayoutItem *self) {
  return new QSize(self->minimumSize());
}

//  QSize QToolBarAreaLayoutItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QToolBarAreaLayoutItem8sizeHintEv(
    const QToolBarAreaLayoutItem *self) {
  return new QSize(self->sizeHint());
}

//  QSize QToolBarAreaLayoutItem::realSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QToolBarAreaLayoutItem12realSizeHintEv(
    const QToolBarAreaLayoutItem *self) {
  return new QSize(self->realSizeHint());
}

//  void QToolBarAreaLayoutItem::resize(Qt::Orientation o, int newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QToolBarAreaLayoutItem6resizeEN2Qt11OrientationEi(
    QToolBarAreaLayoutItem *self,
    Qt::Orientation o,
    int newSize) {
  self->resize(o, newSize);
}

//  void QToolBarAreaLayoutItem::extendSize(Qt::Orientation o, int extent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QToolBarAreaLayoutItem10extendSizeEN2Qt11OrientationEi(
    QToolBarAreaLayoutItem *self,
    Qt::Orientation o,
    int extent) {
  self->extendSize(o, extent);
}

//  QToolBarAreaLayoutItem::~QToolBarAreaLayoutItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QToolBarAreaLayoutItemD1Ev(QToolBarAreaLayoutItem *self) {
  delete self;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtCore/qlist.h>

//  QToolBarAreaLayoutItem::QToolBarAreaLayoutItem(const
//      QToolBarAreaLayoutItem &other)
extern "C" Q_DECL_EXPORT
QToolBarAreaLayoutItem *ritual_ZN22QToolBarAreaLayoutItemC1ERKS_(
    const QToolBarAreaLayoutItem *other) {
  return new QToolBarAreaLayoutItem(*other);
}

//  reads the data member QLayoutItem * QToolBarAreaLayoutItem::widgetItem
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_get_22QToolBarAreaLayoutItem10widgetItem(
    QToolBarAreaLayoutItem *self) {
  return self->widgetItem;
}

//  writes the data member QLayoutItem * QToolBarAreaLayoutItem::widgetItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QToolBarAreaLayoutItem10widgetItem(
    QToolBarAreaLayoutItem *self,
    QLayoutItem *value) {
  self->widgetItem = value;
}

//  reads the data member int QToolBarAreaLayoutItem::pos
extern "C" Q_DECL_EXPORT
int ritual_get_22QToolBarAreaLayoutItem3pos(QToolBarAreaLayoutItem *self) {
  return self->pos;
}

//  writes the data member int QToolBarAreaLayoutItem::pos
extern "C" Q_DECL_EXPORT
void ritual_set_22QToolBarAreaLayoutItem3pos(
    QToolBarAreaLayoutItem *self,
    int value) {
  self->pos = value;
}

//  reads the data member int QToolBarAreaLayoutItem::size
extern "C" Q_DECL_EXPORT
int ritual_get_22QToolBarAreaLayoutItem4size(QToolBarAreaLayoutItem *self) {
  return self->size;
}

//  writes the data member int QToolBarAreaLayoutItem::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QToolBarAreaLayoutItem4size(
    QToolBarAreaLayoutItem *self,
    int value) {
  self->size = value;
}

//  reads the data member int QToolBarAreaLayoutItem::preferredSize
extern "C" Q_DECL_EXPORT
int ritual_get_22QToolBarAreaLayoutItem13preferredSize(
    QToolBarAreaLayoutItem *self) {
  return self->preferredSize;
}

//  writes the data member int QToolBarAreaLayoutItem::preferredSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QToolBarAreaLayoutItem13preferredSize(
    QToolBarAreaLayoutItem *self,
    int value) {
  self->preferredSize = value;
}

//  reads the data member bool QToolBarAreaLayoutItem::gap
extern "C" Q_DECL_EXPORT
bool ritual_get_22QToolBarAreaLayoutItem3gap(QToolBarAreaLayoutItem *self) {
  return self->gap;
}

//  writes the data member bool QToolBarAreaLayoutItem::gap
extern "C" Q_DECL_EXPORT
void ritual_set_22QToolBarAreaLayoutItem3gap(
    QToolBarAreaLayoutItem *self,
    bool value) {
  self->gap = value;
}

//  QList<QToolBarAreaLayoutItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QToolBarAreaLayoutItem> *ritual_list_make_QToolBarAreaLayoutItem() {
  return new QList<QToolBarAreaLayoutItem>();
}

//  void QList<QToolBarAreaLayoutItem>::append(const QToolBarAreaLayoutItem
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QToolBarAreaLayoutItem(
    QList<QToolBarAreaLayoutItem> *self,
    const QToolBarAreaLayoutItem *element) {
  self->append(*element);
}

//  qsizetype QList<QToolBarAreaLayoutItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QToolBarAreaLayoutItem(
    const QList<QToolBarAreaLayoutItem> *self) {
  return self->size();
}

//  const QToolBarAreaLayoutItem &QList<QToolBarAreaLayoutItem>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QToolBarAreaLayoutItem *ritual_list_at_QToolBarAreaLayoutItem(
    const QList<QToolBarAreaLayoutItem> *self,
    long long index) {
  return new QToolBarAreaLayoutItem(self->at(index));
}

//  QList<QToolBarAreaLayoutItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QToolBarAreaLayoutItem(
    QList<QToolBarAreaLayoutItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)

//  the QMetaType of QToolBarAreaLayoutItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QToolBarAreaLayoutItem() {
  return new QMetaType(QMetaType::fromType<QToolBarAreaLayoutItem>());
}

//  the QMetaType of QList<QToolBarAreaLayoutItem>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QToolBarAreaLayoutItem() {
  return new QMetaType(QMetaType::fromType<QList<QToolBarAreaLayoutItem>>());
}

//  the QMetaSequence of QList<QToolBarAreaLayoutItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QToolBarAreaLayoutItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QToolBarAreaLayoutItem>>());
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)
