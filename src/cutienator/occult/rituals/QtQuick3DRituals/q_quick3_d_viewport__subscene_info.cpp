//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dviewport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dviewport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DViewport::SubsceneInfo::SubsceneInfo()
extern "C" Q_DECL_EXPORT
QQuick3DViewport::SubsceneInfo *ritual_ZN16QQuick3DViewport12SubsceneInfoC1Ev() {
  return new QQuick3DViewport::SubsceneInfo();
}

//  reads the data member QQuick3DObject *
//      QQuick3DViewport::SubsceneInfo::obj
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_16QQuick3DViewport12SubsceneInfo3obj(
    QQuick3DViewport::SubsceneInfo *self) {
  return self->obj;
}

//  writes the data member QQuick3DObject *
//      QQuick3DViewport::SubsceneInfo::obj
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DViewport12SubsceneInfo3obj(
    QQuick3DViewport::SubsceneInfo *self,
    QQuick3DObject *value) {
  self->obj = value;
}
