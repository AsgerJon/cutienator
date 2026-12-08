//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicstransform_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicstransform.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicstransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qgraphicstransform.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicstransform_p.h>
#include <QtCore/QDebug>
#include <QtCore/qmath.h>
#include <QtCore/qnumeric.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicstransform.cpp, line 63, as _ZN25QGraphicsTransformPrivateD1Ev
inline QGraphicsTransformPrivate::~QGraphicsTransformPrivate()
{
}

//  from src/widgets/graphicsview/qgraphicstransform.cpp, line 67, as _ZN25QGraphicsTransformPrivate7setItemEP13QGraphicsItem
inline void QGraphicsTransformPrivate::setItem(QGraphicsItem *i)
{
    if (item == i)
        return;

    if (item) {
        Q_Q(QGraphicsTransform);
        QGraphicsItemPrivate *d_ptr = item->d_ptr.data();

        item->prepareGeometryChange();
        Q_ASSERT(d_ptr->transformData);
        d_ptr->transformData->graphicsTransforms.removeAll(q);
        d_ptr->dirtySceneTransform = 1;
        item = nullptr;
    }

    item = i;
}

//  from src/widgets/graphicsview/qgraphicstransform.cpp, line 86, as _ZN25QGraphicsTransformPrivate10updateItemEP13QGraphicsItem
inline void QGraphicsTransformPrivate::updateItem(QGraphicsItem *item)
{
    item->prepareGeometryChange();
    item->d_ptr->dirtySceneTransform = 1;
}
//  -----------------------------------------------------------------------

//  A QGraphicsTransformPrivate that Python can take functions over in. Every QGraphicsTransformPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsTransformPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsTransformPrivate : public QGraphicsTransformPrivate {
public:
  using QGraphicsTransformPrivate::QGraphicsTransformPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsTransformPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsTransformPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsTransform *QGraphicsTransformPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsTransform *ritual_ZN25QGraphicsTransformPrivate6q_funcEv(
    QGraphicsTransformPrivate *self) {
  return self->q_func();
}

//  const QGraphicsTransform *QGraphicsTransformPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsTransform *ritual_ZNK25QGraphicsTransformPrivate6q_funcEv(
    const QGraphicsTransformPrivate *self) {
  return self->q_func();
}

//  QGraphicsTransformPrivate::QGraphicsTransformPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsTransformPrivate *ritual_ZN25QGraphicsTransformPrivateC1Ev() {
  return new CuteQGraphicsTransformPrivate();
}

//  QGraphicsTransformPrivate::~QGraphicsTransformPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsTransformPrivateD1Ev(
    QGraphicsTransformPrivate *self) {
  delete self;
}

//  void QGraphicsTransformPrivate::setItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsTransformPrivate7setItemEP13QGraphicsItem(
    QGraphicsTransformPrivate *self,
    QGraphicsItem *item) {
  self->setItem(item);
}

//  void QGraphicsTransformPrivate::updateItem(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGraphicsTransformPrivate10updateItemEP13QGraphicsItem(
    QGraphicsItem *item) {
  QGraphicsTransformPrivate::updateItem(item);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QGraphicsItem * QGraphicsTransformPrivate::item
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_get_25QGraphicsTransformPrivate4item(
    QGraphicsTransformPrivate *self) {
  return self->item;
}

//  writes the data member QGraphicsItem * QGraphicsTransformPrivate::item
extern "C" Q_DECL_EXPORT
void ritual_set_25QGraphicsTransformPrivate4item(
    QGraphicsTransformPrivate *self,
    QGraphicsItem *value) {
  self->item = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  a Python function taken by a CuteQGraphicsTransformPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsTransformPrivate(
    QGraphicsTransformPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsTransformPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsTransformPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsTransformPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsTransformPrivate>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
