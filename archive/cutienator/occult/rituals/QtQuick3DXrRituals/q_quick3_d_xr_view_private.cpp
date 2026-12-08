//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrview_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#include <QtQuick3DXr/QtQuick3DXr>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/private/qquick3dxrview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DViewport *QQuick3DXrViewPrivate::getView3d(QQuick3DXrView *view)
extern "C" Q_DECL_EXPORT
QQuick3DViewport *ritual_ZN21QQuick3DXrViewPrivate9getView3dEP14QQuick3DXrView(
    QQuick3DXrView *view) {
  return QQuick3DXrViewPrivate::getView3d(view);
}

//  QQuick3DXrViewPrivate::~QQuick3DXrViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DXrViewPrivateD1Ev(QQuick3DXrViewPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DXrViewPrivate::QQuick3DXrViewPrivate(const QQuick3DXrViewPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DXrViewPrivate *ritual_ZN21QQuick3DXrViewPrivateC1ERKS_(
    const QQuick3DXrViewPrivate *other) {
  return new QQuick3DXrViewPrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DXrViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DXrViewPrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DXrViewPrivate>());
}
