//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qguiapplication_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(wayland) || defined(Q_QDOC)
#include <QtGui/qguiapplication.h>

//  QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandApplication::TypeInfo *ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoC1Ev() {
  return new QNativeInterface::QWaylandApplication::TypeInfo();
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)
