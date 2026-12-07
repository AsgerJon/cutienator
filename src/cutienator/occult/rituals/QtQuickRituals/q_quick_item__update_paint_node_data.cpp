//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquickitem.cpp, line 4046, as _ZN10QQuickItem19UpdatePaintNodeDataC1Ev
inline QQuickItem::UpdatePaintNodeData::UpdatePaintNodeData()
: transformNode(nullptr)
{
}
//  -----------------------------------------------------------------------

//  QQuickItem::UpdatePaintNodeData::UpdatePaintNodeData()
extern "C" Q_DECL_EXPORT
QQuickItem::UpdatePaintNodeData *ritual_ZN10QQuickItem19UpdatePaintNodeDataC1Ev() {
  return new QQuickItem::UpdatePaintNodeData();
}

//  QQuickItem::UpdatePaintNodeData::~UpdatePaintNodeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickItem19UpdatePaintNodeDataD1Ev(
    QQuickItem::UpdatePaintNodeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickItem::UpdatePaintNodeData::UpdatePaintNodeData(const
//      QQuickItem::UpdatePaintNodeData &other)
extern "C" Q_DECL_EXPORT
QQuickItem::UpdatePaintNodeData *ritual_ZN10QQuickItem19UpdatePaintNodeDataC1ERKS0_(
    const QQuickItem::UpdatePaintNodeData *other) {
  return new QQuickItem::UpdatePaintNodeData(*other);
}

//  reads the data member QSGTransformNode *
//      QQuickItem::UpdatePaintNodeData::transformNode
extern "C" Q_DECL_EXPORT
QSGTransformNode *ritual_get_10QQuickItem19UpdatePaintNodeData13transformNode(
    QQuickItem::UpdatePaintNodeData *self) {
  return self->transformNode;
}

//  writes the data member QSGTransformNode *
//      QQuickItem::UpdatePaintNodeData::transformNode
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickItem19UpdatePaintNodeData13transformNode(
    QQuickItem::UpdatePaintNodeData *self,
    QSGTransformNode *value) {
  self->transformNode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickItem::UpdatePaintNodeData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItem_UpdatePaintNodeData() {
  return new QMetaType(QMetaType::fromType<QQuickItem::UpdatePaintNodeData>());
}
