//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/qquickrendercontrol.h>
#include <QtQml/qjsengine.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/private/qquickevents_p_p.h>
#include <QtQuick/private/qquickscreen_p.h>
#include <QtQuick/private/qquicksafearea_p.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlcomponent.h>
#include <QtQml/qqmlinfo.h>
#include <QtGui/qpen.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qstylehints.h>
#include <QtGui/private/qeventpoint_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qpointingdevice_p.h>
#include <QtGui/qinputmethod.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQuick/private/qquickstategroup_p.h>
#include <QtQml/private/qqmlopenmetaobject_p.h>
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qquickaccessibleattached_p.h>
#include <QtQuick/private/qquickattachedpropertypropagator_p.h>
#include <QtQuick/private/qquickhoverhandler_p.h>
#include <QtQuick/private/qquickpointerhandler_p.h>
#include <QtQuick/private/qquickpointerhandler_p_p.h>
#include <QtQml/private/qv4engine_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtCore/private/qdebug_p.h>
#include <QtQml/private/qqmlvaluetypewrapper_p.h>
#if QT_CONFIG(cursor)
# include <QtGui/qcursor.h>
#endif
#if QT_CONFIG(accessibility)
# include <QtGui/private/qaccessiblecache_p.h>
#endif
#include <QtCore/qpointer.h>
#include <algorithm>
#include <limits>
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

//  from ../qtdeclarative/src/quick/items/qquickitem.cpp, line 127, as _ZN22QQuickTransformPrivateC1Ev
inline QQuickTransformPrivate::QQuickTransformPrivate()
{
}
//  -----------------------------------------------------------------------

//  A QQuickTransformPrivate that Python can take functions over in. Every QQuickTransformPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTransformPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTransformPrivate : public QQuickTransformPrivate {
public:
  using QQuickTransformPrivate::QQuickTransformPrivate;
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
      CuteQQuickTransformPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickTransformPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTransform *QQuickTransformPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTransform *ritual_ZN22QQuickTransformPrivate6q_funcEv(
    QQuickTransformPrivate *self) {
  return self->q_func();
}

//  const QQuickTransform *QQuickTransformPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTransform *ritual_ZNK22QQuickTransformPrivate6q_funcEv(
    const QQuickTransformPrivate *self) {
  return self->q_func();
}

//  QQuickTransformPrivate *QQuickTransformPrivate::get(QQuickTransform
//      *transform)
extern "C" Q_DECL_EXPORT
QQuickTransformPrivate *ritual_ZN22QQuickTransformPrivate3getEP15QQuickTransform(
    QQuickTransform *transform) {
  return QQuickTransformPrivate::get(transform);
}

//  QQuickTransformPrivate::QQuickTransformPrivate()
extern "C" Q_DECL_EXPORT
QQuickTransformPrivate *ritual_ZN22QQuickTransformPrivateC1Ev() {
  return new CuteQQuickTransformPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<QQuickItem *> QQuickTransformPrivate::items
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_22QQuickTransformPrivate5items(
    QQuickTransformPrivate *self) {
  return &self->items;
}

//  writes the data member QList<QQuickItem *> QQuickTransformPrivate::items
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTransformPrivate5items(
    QQuickTransformPrivate *self,
    const QList<QQuickItem *> *value) {
  self->items = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickTransformPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTransformPrivate(
    QQuickTransformPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTransformPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickTransformPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTransformPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTransformPrivate>());
}
