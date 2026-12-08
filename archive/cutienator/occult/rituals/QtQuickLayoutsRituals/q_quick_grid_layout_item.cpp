//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquickgridlayoutengine_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquickgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicklayouts/qquicklayout.cpp, line 63, as _Z14lcQuickLayoutsv
inline const QLoggingCategory &lcQuickLayouts()
{
    static const QLoggingCategory category("qt.quick.layouts");
    return category;
}
//  -----------------------------------------------------------------------

//  QQuickGridLayoutItem::QQuickGridLayoutItem(QQuickItem *item, int row, int
//      column, int rowSpan, int columnSpan, Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
QQuickGridLayoutItem *ritual_ZN20QQuickGridLayoutItemC1EP10QQuickItemiiii6QFlagsIN2Qt13AlignmentFlagEE(
    QQuickItem *item,
    int row,
    int column,
    int rowSpan,
    int columnSpan,
    int alignment) {
  return new QQuickGridLayoutItem(
      item,
      row,
      column,
      rowSpan,
      columnSpan,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  QSizeF QQuickGridLayoutItem::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK20QQuickGridLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QQuickGridLayoutItem *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  QSizeF *QQuickGridLayoutItem::effectiveSizeHints() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK20QQuickGridLayoutItem18effectiveSizeHintsEv(
    const QQuickGridLayoutItem *self) {
  return self->effectiveSizeHints();
}

//  void QQuickGridLayoutItem::setCachedSizeHints(QSizeF *sizeHints)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickGridLayoutItem18setCachedSizeHintsEP6QSizeF(
    QQuickGridLayoutItem *self,
    QSizeF *sizeHints) {
  self->setCachedSizeHints(sizeHints);
}

//  void QQuickGridLayoutItem::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickGridLayoutItem10invalidateEv(
    QQuickGridLayoutItem *self) {
  self->invalidate();
}

//  QLayoutPolicy::Policy QQuickGridLayoutItem::sizePolicy(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQuickGridLayoutItem10sizePolicyEN2Qt11OrientationE(
    const QQuickGridLayoutItem *self,
    Qt::Orientation orientation) {
  return static_cast<int>(self->sizePolicy(orientation).toInt());
}

//  void QQuickGridLayoutItem::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickGridLayoutItem11setGeometryERK6QRectF(
    QQuickGridLayoutItem *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  QString QQuickGridLayoutItem::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQuickGridLayoutItem8toStringEv(
    const QQuickGridLayoutItem *self) {
  return new QString(self->toString());
}

//  QQuickItem *QQuickGridLayoutItem::layoutItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK20QQuickGridLayoutItem10layoutItemEv(
    const QQuickGridLayoutItem *self) {
  return self->layoutItem();
}

//  QQuickGridLayoutItem::~QQuickGridLayoutItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickGridLayoutItemD1Ev(QQuickGridLayoutItem *self) {
  delete self;
}

//  QSizeF QQuickGridLayoutItem::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK20QQuickGridLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QQuickGridLayoutItem *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      self->QQuickGridLayoutItem::sizeHint(
          which,
          *constraint));
}

//  QLayoutPolicy::Policy QQuickGridLayoutItem::sizePolicy(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QQuickGridLayoutItem10sizePolicyEN2Qt11OrientationE(
    const QQuickGridLayoutItem *self,
    Qt::Orientation orientation) {
  return static_cast<int>(
      self->QQuickGridLayoutItem::sizePolicy(
          orientation).toInt());
}

//  void QQuickGridLayoutItem::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QQuickGridLayoutItem11setGeometryERK6QRectF(
    QQuickGridLayoutItem *self,
    const QRectF *rect) {
  self->QQuickGridLayoutItem::setGeometry(*rect);
}

//  QString QQuickGridLayoutItem::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QQuickGridLayoutItem8toStringEv(
    const QQuickGridLayoutItem *self) {
  return new QString(self->QQuickGridLayoutItem::toString());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGridLayoutItem::QQuickGridLayoutItem(const QQuickGridLayoutItem
//      &other)
extern "C" Q_DECL_EXPORT
QQuickGridLayoutItem *ritual_ZN20QQuickGridLayoutItemC1ERKS_(
    const QQuickGridLayoutItem *other) {
  return new QQuickGridLayoutItem(*other);
}

//  reads the data member QQuickItem * QQuickGridLayoutItem::m_item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickGridLayoutItem6m_item(
    QQuickGridLayoutItem *self) {
  return self->m_item;
}

//  writes the data member QQuickItem * QQuickGridLayoutItem::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickGridLayoutItem6m_item(
    QQuickGridLayoutItem *self,
    QQuickItem *value) {
  self->m_item = value;
}

//  reads the data member unsigned int
//      QQuickGridLayoutItem::sizeHintCacheDirty
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_20QQuickGridLayoutItem18sizeHintCacheDirty(
    QQuickGridLayoutItem *self) {
  return self->sizeHintCacheDirty;
}

//  writes the data member unsigned int
//      QQuickGridLayoutItem::sizeHintCacheDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickGridLayoutItem18sizeHintCacheDirty(
    QQuickGridLayoutItem *self,
    unsigned int value) {
  self->sizeHintCacheDirty = value;
}

//  reads the data member unsigned int
//      QQuickGridLayoutItem::useFallbackToWidthOrHeight
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_20QQuickGridLayoutItem26useFallbackToWidthOrHeight(
    QQuickGridLayoutItem *self) {
  return self->useFallbackToWidthOrHeight;
}

//  writes the data member unsigned int
//      QQuickGridLayoutItem::useFallbackToWidthOrHeight
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickGridLayoutItem26useFallbackToWidthOrHeight(
    QQuickGridLayoutItem *self,
    unsigned int value) {
  self->useFallbackToWidthOrHeight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGridLayoutItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGridLayoutItem() {
  return new QMetaType(QMetaType::fromType<QQuickGridLayoutItem>());
}
