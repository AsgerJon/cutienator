//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQuick3DUtils/qtquick3dutilsexports.h>
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DProfilerSceneGraphData::Timings::Timings()
extern "C" Q_DECL_EXPORT
QQuick3DProfilerSceneGraphData::Timings *ritual_ZN30QQuick3DProfilerSceneGraphData7TimingsC1Ev() {
  return new QQuick3DProfilerSceneGraphData::Timings();
}

//  reads the data member uint
//      QQuick3DProfilerSceneGraphData::Timings::nesting
extern "C" Q_DECL_EXPORT
uint ritual_get_30QQuick3DProfilerSceneGraphData7Timings7nesting(
    QQuick3DProfilerSceneGraphData::Timings *self) {
  return self->nesting;
}

//  writes the data member uint
//      QQuick3DProfilerSceneGraphData::Timings::nesting
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DProfilerSceneGraphData7Timings7nesting(
    QQuick3DProfilerSceneGraphData::Timings *self,
    uint value) {
  self->nesting = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !(!QT_CONFIG(qml_debug))

//  QQuick3DProfilerSceneGraphData::Timings::~Timings()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DProfilerSceneGraphData7TimingsD1Ev(
    QQuick3DProfilerSceneGraphData::Timings *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQuick3DProfilerSceneGraphData::Timings, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DProfilerSceneGraphData_Timings() {
  return new QMetaType(QMetaType::fromType<QQuick3DProfilerSceneGraphData::Timings>());
}

#endif  // !(!QT_CONFIG(qml_debug))
