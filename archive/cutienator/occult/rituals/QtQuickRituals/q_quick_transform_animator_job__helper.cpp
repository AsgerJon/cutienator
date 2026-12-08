//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimatorjob_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimatorjob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimatorcontroller_p.h>
#include <QtQuick/private/qquickanimatorjob_p.h>
#include <QtQuick/private/qquickanimator_p.h>
#include <QtQuick/private/qquickanimator_p_p.h>
#include <QtQuick/private/qquickitem_p.h>
#if QT_CONFIG(quick_shadereffect)
#include <QtQuick/private/qquickshadereffect_p.h>
#endif
#include <QtQml/private/qanimationgroupjob_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickanimatorjob.cpp, line 347, as _ZN26QQuickTransformAnimatorJob6Helper4syncEv
inline void QQuickTransformAnimatorJob::Helper::sync()
{
    const quint32 mask = QQuickItemPrivate::Position
            | QQuickItemPrivate::BasicTransform
            | QQuickItemPrivate::TransformOrigin
            | QQuickItemPrivate::Size;

    QQuickItemPrivate *d = QQuickItemPrivate::get(item);
#if QT_CONFIG(quick_shadereffect)
    if (d->extra.isAllocated()
            && d->extra->layer
            && d->extra->layer->enabled()) {
        d = QQuickItemPrivate::get(d->extra->layer->m_effectSource);
    }
#endif

    quint32 dirty = mask & d->dirtyAttributes;

    if (!wasSynced) {
        dirty = 0xffffffffu;
        wasSynced = true;
    }

    // We update the node before checking on dirty, as the node might have changed without the animator running
    node = d->itemNode();

    if (dirty == 0)
        return;

    if (dirty & QQuickItemPrivate::Position) {
        dx = item->x();
        dy = item->y();
    }

    if (dirty & QQuickItemPrivate::BasicTransform) {
        scale = item->scale();
        rotation = item->rotation();
    }

    if (dirty & (QQuickItemPrivate::TransformOrigin | QQuickItemPrivate::Size)) {
        QPointF o = item->transformOriginPoint();
        ox = o.x();
        oy = o.y();
    }
}

//  from ../qtdeclarative/src/quick/util/qquickanimatorjob.cpp, line 393, as _ZN26QQuickTransformAnimatorJob6Helper6commitEv
inline void QQuickTransformAnimatorJob::Helper::commit()
{
    if (!wasChanged || !node)
        return;

    QMatrix4x4 m;
    m.translate(dx, dy);
    m.translate(ox, oy);
    m.scale(scale);
    m.rotate(rotation, 0, 0, 1);
    m.translate(-ox, -oy);
    node->setMatrix(m);

    wasChanged = false;
}
//  -----------------------------------------------------------------------

//  QQuickTransformAnimatorJob::Helper::Helper()
extern "C" Q_DECL_EXPORT
QQuickTransformAnimatorJob::Helper *ritual_ZN26QQuickTransformAnimatorJob6HelperC1Ev() {
  return new QQuickTransformAnimatorJob::Helper();
}

//  void QQuickTransformAnimatorJob::Helper::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickTransformAnimatorJob6Helper4syncEv(
    QQuickTransformAnimatorJob::Helper *self) {
  self->sync();
}

//  void QQuickTransformAnimatorJob::Helper::commit()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickTransformAnimatorJob6Helper6commitEv(
    QQuickTransformAnimatorJob::Helper *self) {
  self->commit();
}

//  QQuickTransformAnimatorJob::Helper::~Helper()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickTransformAnimatorJob6HelperD1Ev(
    QQuickTransformAnimatorJob::Helper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTransformAnimatorJob::Helper::Helper(const
//      QQuickTransformAnimatorJob::Helper &other)
extern "C" Q_DECL_EXPORT
QQuickTransformAnimatorJob::Helper *ritual_ZN26QQuickTransformAnimatorJob6HelperC1ERKS0_(
    const QQuickTransformAnimatorJob::Helper *other) {
  return new QQuickTransformAnimatorJob::Helper(*other);
}

//  reads the data member int QQuickTransformAnimatorJob::Helper::ref
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickTransformAnimatorJob6Helper3ref(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->ref;
}

//  writes the data member int QQuickTransformAnimatorJob::Helper::ref
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper3ref(
    QQuickTransformAnimatorJob::Helper *self,
    int value) {
  self->ref = value;
}

//  reads the data member QQuickItem *
//      QQuickTransformAnimatorJob::Helper::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_26QQuickTransformAnimatorJob6Helper4item(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->item;
}

//  writes the data member QQuickItem *
//      QQuickTransformAnimatorJob::Helper::item
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper4item(
    QQuickTransformAnimatorJob::Helper *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member QSGTransformNode *
//      QQuickTransformAnimatorJob::Helper::node
extern "C" Q_DECL_EXPORT
QSGTransformNode *ritual_get_26QQuickTransformAnimatorJob6Helper4node(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->node;
}

//  writes the data member QSGTransformNode *
//      QQuickTransformAnimatorJob::Helper::node
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper4node(
    QQuickTransformAnimatorJob::Helper *self,
    QSGTransformNode *value) {
  self->node = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::ox
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper2ox(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->ox;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::ox
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper2ox(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->ox = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::oy
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper2oy(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->oy;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::oy
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper2oy(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->oy = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::dx
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper2dx(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->dx;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::dx
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper2dx(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->dx = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::dy
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper2dy(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->dy;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::dy
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper2dy(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->dy = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::scale
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper5scale(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->scale;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::scale
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper5scale(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->scale = value;
}

//  reads the data member float QQuickTransformAnimatorJob::Helper::rotation
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickTransformAnimatorJob6Helper8rotation(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->rotation;
}

//  writes the data member float QQuickTransformAnimatorJob::Helper::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper8rotation(
    QQuickTransformAnimatorJob::Helper *self,
    float value) {
  self->rotation = value;
}

//  reads the data member uint QQuickTransformAnimatorJob::Helper::wasSynced
extern "C" Q_DECL_EXPORT
uint ritual_get_26QQuickTransformAnimatorJob6Helper9wasSynced(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->wasSynced;
}

//  writes the data member uint QQuickTransformAnimatorJob::Helper::wasSynced
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper9wasSynced(
    QQuickTransformAnimatorJob::Helper *self,
    uint value) {
  self->wasSynced = value;
}

//  reads the data member uint QQuickTransformAnimatorJob::Helper::wasChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_26QQuickTransformAnimatorJob6Helper10wasChanged(
    QQuickTransformAnimatorJob::Helper *self) {
  return self->wasChanged;
}

//  writes the data member uint
//      QQuickTransformAnimatorJob::Helper::wasChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickTransformAnimatorJob6Helper10wasChanged(
    QQuickTransformAnimatorJob::Helper *self,
    uint value) {
  self->wasChanged = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTransformAnimatorJob::Helper, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTransformAnimatorJob_Helper() {
  return new QMetaType(QMetaType::fromType<QQuickTransformAnimatorJob::Helper>());
}
