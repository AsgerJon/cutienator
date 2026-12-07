//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicslayoutitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qgraphicslayoutitem.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicslayoutitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>
#include <QtWidgets/qgraphicslayout.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/qgraphicslayoutitem.h>
#include <QtWidgets/private/qgraphicslayoutitem_p.h>
#include <QtWidgets/qwidget.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtCore/QtDebug>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 53, as local:qgraphicslayoutitem.cpp:normalizeHints
static void normalizeHints(qreal &minimum, qreal &preferred, qreal &maximum, qreal &descent)
{
    if (minimum >= 0 && maximum >= 0 && minimum > maximum)
        minimum = maximum;

    if (preferred >= 0) {
        if (minimum >= 0 && preferred < minimum) {
            preferred = minimum;
        } else if (maximum >= 0 && preferred > maximum) {
            preferred = maximum;
        }
    }

    if (minimum >= 0 && descent > minimum)
        descent = minimum;
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 81, as _ZN26QGraphicsLayoutItemPrivateD1Ev
inline QGraphicsLayoutItemPrivate::~QGraphicsLayoutItemPrivate()
{
    // Remove any lazily allocated data
    delete[] userSizeHints;
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 73, as _ZN26QGraphicsLayoutItemPrivateC1EP19QGraphicsLayoutItemb
inline QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(QGraphicsLayoutItem *par, bool layout)
    : parent(par), userSizeHints(nullptr), isLayout(layout), ownedByLayout(false), graphicsItem(nullptr)
{
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 90, as _ZN26QGraphicsLayoutItemPrivate4initEv
inline void QGraphicsLayoutItemPrivate::init()
{
    sizeHintCacheDirty = true;
    sizeHintWithConstraintCacheDirty = true;
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 175, as _ZNK26QGraphicsLayoutItemPrivate10parentItemEv
inline QGraphicsItem *QGraphicsLayoutItemPrivate::parentItem() const
{
    Q_Q(const QGraphicsLayoutItem);

    const QGraphicsLayoutItem *parent = q;
    while (parent && parent->isLayout()) {
        parent = parent->parentLayoutItem();
    }
    return parent ? parent->graphicsItem() : nullptr;
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 192, as _ZN26QGraphicsLayoutItemPrivate19ensureUserSizeHintsEv
inline void QGraphicsLayoutItemPrivate::ensureUserSizeHints()
{
    if (!userSizeHints)
        userSizeHints = new QSizeF[Qt::NSizeHints];
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 203, as _ZN26QGraphicsLayoutItemPrivate7setSizeEN2Qt8SizeHintERK6QSizeF
inline void QGraphicsLayoutItemPrivate::setSize(Qt::SizeHint which, const QSizeF &size)
{
    Q_Q(QGraphicsLayoutItem);

    if (userSizeHints) {
        if (size == userSizeHints[which])
            return;
    } else if (size.width() < 0 && size.height() < 0) {
        return;
    }

    ensureUserSizeHints();
    userSizeHints[which] = size;
    q->updateGeometry();
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 224, as _ZN26QGraphicsLayoutItemPrivate16setSizeComponentEN2Qt8SizeHintENS_13SizeComponentEd
inline void QGraphicsLayoutItemPrivate::setSizeComponent(
    Qt::SizeHint which, SizeComponent component, qreal value)
{
    Q_Q(QGraphicsLayoutItem);
    ensureUserSizeHints();
    qreal &userValue = (component == Width)
        ? userSizeHints[which].rwidth()
        : userSizeHints[which].rheight();
    if (value == userValue)
        return;
    userValue = value;
    q->updateGeometry();
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 239, as _ZNK26QGraphicsLayoutItemPrivate17hasHeightForWidthEv
inline bool QGraphicsLayoutItemPrivate::hasHeightForWidth() const
{
    Q_Q(const QGraphicsLayoutItem);
    if (isLayout) {
        const QGraphicsLayout *l = static_cast<const QGraphicsLayout *>(q);
        for (int i = l->count() - 1; i >= 0; --i) {
            if (QGraphicsLayoutItemPrivate::get(l->itemAt(i))->hasHeightForWidth())
                return true;
        }
    } else if (QGraphicsItem *item = q->graphicsItem()) {
        if (item->isWidget()) {
            QGraphicsWidget *w = static_cast<QGraphicsWidget *>(item);
            if (w->layout()) {
                return QGraphicsLayoutItemPrivate::get(w->layout())->hasHeightForWidth();
            }
        }
    }
    return q->sizePolicy().hasHeightForWidth();
}

//  from src/widgets/graphicsview/qgraphicslayoutitem.cpp, line 259, as _ZNK26QGraphicsLayoutItemPrivate17hasWidthForHeightEv
inline bool QGraphicsLayoutItemPrivate::hasWidthForHeight() const
{
    Q_Q(const QGraphicsLayoutItem);
    if (isLayout) {
        const QGraphicsLayout *l = static_cast<const QGraphicsLayout *>(q);
        for (int i = l->count() - 1; i >= 0; --i) {
            if (QGraphicsLayoutItemPrivate::get(l->itemAt(i))->hasWidthForHeight())
                return true;
        }
    } else if (QGraphicsItem *item = q->graphicsItem()) {
        if (item->isWidget()) {
            QGraphicsWidget *w = static_cast<QGraphicsWidget *>(item);
            if (w->layout()) {
                return QGraphicsLayoutItemPrivate::get(w->layout())->hasWidthForHeight();
            }
        }
    }
    return q->sizePolicy().hasWidthForHeight();
}
//  -----------------------------------------------------------------------

//  QGraphicsLayoutItem *QGraphicsLayoutItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_ZN26QGraphicsLayoutItemPrivate6q_funcEv(
    QGraphicsLayoutItemPrivate *self) {
  return self->q_func();
}

//  const QGraphicsLayoutItem *QGraphicsLayoutItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsLayoutItem *ritual_ZNK26QGraphicsLayoutItemPrivate6q_funcEv(
    const QGraphicsLayoutItemPrivate *self) {
  return self->q_func();
}

//  QGraphicsLayoutItemPrivate::~QGraphicsLayoutItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsLayoutItemPrivateD1Ev(
    QGraphicsLayoutItemPrivate *self) {
  delete self;
}

//  QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(QGraphicsLayoutIte
//      m *parent, bool isLayout)
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItemPrivate *ritual_ZN26QGraphicsLayoutItemPrivateC1EP19QGraphicsLayoutItemb(
    QGraphicsLayoutItem *parent,
    bool isLayout) {
  return new QGraphicsLayoutItemPrivate(parent, isLayout);
}

//  QGraphicsLayoutItemPrivate
//      *QGraphicsLayoutItemPrivate::get(QGraphicsLayoutItem *q)
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItemPrivate *ritual_ZN26QGraphicsLayoutItemPrivate3getEP19QGraphicsLayoutItem(
    QGraphicsLayoutItem *q) {
  return QGraphicsLayoutItemPrivate::get(q);
}

//  const QGraphicsLayoutItemPrivate *QGraphicsLayoutItemPrivate::get(const
//      QGraphicsLayoutItem *q)
extern "C" Q_DECL_EXPORT
const QGraphicsLayoutItemPrivate *ritual_ZN26QGraphicsLayoutItemPrivate3getEPK19QGraphicsLayoutItem(
    const QGraphicsLayoutItem *q) {
  return QGraphicsLayoutItemPrivate::get(q);
}

//  void QGraphicsLayoutItemPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsLayoutItemPrivate4initEv(
    QGraphicsLayoutItemPrivate *self) {
  self->init();
}

//  QGraphicsItem *QGraphicsLayoutItemPrivate::parentItem() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK26QGraphicsLayoutItemPrivate10parentItemEv(
    const QGraphicsLayoutItemPrivate *self) {
  return self->parentItem();
}

//  void QGraphicsLayoutItemPrivate::ensureUserSizeHints()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsLayoutItemPrivate19ensureUserSizeHintsEv(
    QGraphicsLayoutItemPrivate *self) {
  self->ensureUserSizeHints();
}

//  void QGraphicsLayoutItemPrivate::setSize(Qt::SizeHint which, const QSizeF
//      &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsLayoutItemPrivate7setSizeEN2Qt8SizeHintERK6QSizeF(
    QGraphicsLayoutItemPrivate *self,
    Qt::SizeHint which,
    const QSizeF *size) {
  self->setSize(which, *size);
}

//  void QGraphicsLayoutItemPrivate::setSizeComponent(Qt::SizeHint which,
//      SizeComponent component, qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsLayoutItemPrivate16setSizeComponentEN2Qt8SizeHintENS_13SizeComponentEd(
    QGraphicsLayoutItemPrivate *self,
    Qt::SizeHint which,
    QGraphicsLayoutItemPrivate::SizeComponent component,
    qreal value) {
  self->setSizeComponent(which, component, value);
}

//  bool QGraphicsLayoutItemPrivate::hasHeightForWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QGraphicsLayoutItemPrivate17hasHeightForWidthEv(
    const QGraphicsLayoutItemPrivate *self) {
  return self->hasHeightForWidth();
}

//  bool QGraphicsLayoutItemPrivate::hasWidthForHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QGraphicsLayoutItemPrivate17hasWidthForHeightEv(
    const QGraphicsLayoutItemPrivate *self) {
  return self->hasWidthForHeight();
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qsizepolicy.h>
#include <QtCore/qrect.h>

//  QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(const
//      QGraphicsLayoutItemPrivate &other)
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItemPrivate *ritual_ZN26QGraphicsLayoutItemPrivateC1ERKS_(
    const QGraphicsLayoutItemPrivate *other) {
  return new QGraphicsLayoutItemPrivate(*other);
}

//  reads the data member QSizePolicy QGraphicsLayoutItemPrivate::sizePolicy
extern "C" Q_DECL_EXPORT
QSizePolicy *ritual_get_26QGraphicsLayoutItemPrivate10sizePolicy(
    QGraphicsLayoutItemPrivate *self) {
  return &self->sizePolicy;
}

//  writes the data member QSizePolicy QGraphicsLayoutItemPrivate::sizePolicy
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate10sizePolicy(
    QGraphicsLayoutItemPrivate *self,
    const QSizePolicy *value) {
  self->sizePolicy = *value;
}

//  reads the data member QGraphicsLayoutItem *
//      QGraphicsLayoutItemPrivate::parent
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_get_26QGraphicsLayoutItemPrivate6parent(
    QGraphicsLayoutItemPrivate *self) {
  return self->parent;
}

//  writes the data member QGraphicsLayoutItem *
//      QGraphicsLayoutItemPrivate::parent
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate6parent(
    QGraphicsLayoutItemPrivate *self,
    QGraphicsLayoutItem *value) {
  self->parent = value;
}

//  reads the data member QSizeF * QGraphicsLayoutItemPrivate::userSizeHints
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_26QGraphicsLayoutItemPrivate13userSizeHints(
    QGraphicsLayoutItemPrivate *self) {
  return self->userSizeHints;
}

//  writes the data member QSizeF * QGraphicsLayoutItemPrivate::userSizeHints
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate13userSizeHints(
    QGraphicsLayoutItemPrivate *self,
    QSizeF *value) {
  self->userSizeHints = value;
}

//  reads the data member QSizeF QGraphicsLayoutItemPrivate::cachedConstraint
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_26QGraphicsLayoutItemPrivate16cachedConstraint(
    QGraphicsLayoutItemPrivate *self) {
  return &self->cachedConstraint;
}

//  writes the data member QSizeF
//      QGraphicsLayoutItemPrivate::cachedConstraint
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate16cachedConstraint(
    QGraphicsLayoutItemPrivate *self,
    const QSizeF *value) {
  self->cachedConstraint = *value;
}

//  reads the data member quint32
//      QGraphicsLayoutItemPrivate::sizeHintCacheDirty
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QGraphicsLayoutItemPrivate18sizeHintCacheDirty(
    QGraphicsLayoutItemPrivate *self) {
  return self->sizeHintCacheDirty;
}

//  writes the data member quint32
//      QGraphicsLayoutItemPrivate::sizeHintCacheDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate18sizeHintCacheDirty(
    QGraphicsLayoutItemPrivate *self,
    quint32 value) {
  self->sizeHintCacheDirty = value;
}

//  reads the data member quint32
//      QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QGraphicsLayoutItemPrivate32sizeHintWithConstraintCacheDirty(
    QGraphicsLayoutItemPrivate *self) {
  return self->sizeHintWithConstraintCacheDirty;
}

//  writes the data member quint32
//      QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate32sizeHintWithConstraintCacheDirty(
    QGraphicsLayoutItemPrivate *self,
    quint32 value) {
  self->sizeHintWithConstraintCacheDirty = value;
}

//  reads the data member quint32 QGraphicsLayoutItemPrivate::isLayout
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QGraphicsLayoutItemPrivate8isLayout(
    QGraphicsLayoutItemPrivate *self) {
  return self->isLayout;
}

//  writes the data member quint32 QGraphicsLayoutItemPrivate::isLayout
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate8isLayout(
    QGraphicsLayoutItemPrivate *self,
    quint32 value) {
  self->isLayout = value;
}

//  reads the data member quint32 QGraphicsLayoutItemPrivate::ownedByLayout
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QGraphicsLayoutItemPrivate13ownedByLayout(
    QGraphicsLayoutItemPrivate *self) {
  return self->ownedByLayout;
}

//  writes the data member quint32 QGraphicsLayoutItemPrivate::ownedByLayout
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate13ownedByLayout(
    QGraphicsLayoutItemPrivate *self,
    quint32 value) {
  self->ownedByLayout = value;
}

//  reads the data member QGraphicsLayoutItem *
//      QGraphicsLayoutItemPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_get_26QGraphicsLayoutItemPrivate5q_ptr(
    QGraphicsLayoutItemPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QGraphicsLayoutItem *
//      QGraphicsLayoutItemPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate5q_ptr(
    QGraphicsLayoutItemPrivate *self,
    QGraphicsLayoutItem *value) {
  self->q_ptr = value;
}

//  reads the data member QRectF QGraphicsLayoutItemPrivate::geom
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_26QGraphicsLayoutItemPrivate4geom(
    QGraphicsLayoutItemPrivate *self) {
  return &self->geom;
}

//  writes the data member QRectF QGraphicsLayoutItemPrivate::geom
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate4geom(
    QGraphicsLayoutItemPrivate *self,
    const QRectF *value) {
  self->geom = *value;
}

//  reads the data member QGraphicsItem *
//      QGraphicsLayoutItemPrivate::graphicsItem
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_get_26QGraphicsLayoutItemPrivate12graphicsItem(
    QGraphicsLayoutItemPrivate *self) {
  return self->graphicsItem;
}

//  writes the data member QGraphicsItem *
//      QGraphicsLayoutItemPrivate::graphicsItem
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsLayoutItemPrivate12graphicsItem(
    QGraphicsLayoutItemPrivate *self,
    QGraphicsItem *value) {
  self->graphicsItem = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsLayoutItemPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsLayoutItemPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsLayoutItemPrivate>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
