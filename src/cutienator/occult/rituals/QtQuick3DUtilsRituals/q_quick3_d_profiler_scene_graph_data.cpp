//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQuick3DUtils/qtquick3dutilsexports.h>
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DProfilerSceneGraphData::~QQuick3DProfilerSceneGraphData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DProfilerSceneGraphDataD1Ev(
    QQuick3DProfilerSceneGraphData *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData()
extern "C" Q_DECL_EXPORT
QQuick3DProfilerSceneGraphData *ritual_ZN30QQuick3DProfilerSceneGraphDataC1Ev() {
  return new QQuick3DProfilerSceneGraphData();
}

//  QQuick3DProfilerSceneGraphData::QQuick3DProfilerSceneGraphData(const
//      QQuick3DProfilerSceneGraphData &other)
extern "C" Q_DECL_EXPORT
QQuick3DProfilerSceneGraphData *ritual_ZN30QQuick3DProfilerSceneGraphDataC1ERKS_(
    const QQuick3DProfilerSceneGraphData *other) {
  return new QQuick3DProfilerSceneGraphData(*other);
}

#endif  // !(!QT_CONFIG(qml_debug))
