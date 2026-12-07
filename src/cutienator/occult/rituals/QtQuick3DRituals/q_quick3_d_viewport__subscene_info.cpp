//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dviewport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dviewport_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DViewport::SubsceneInfo::~SubsceneInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DViewport12SubsceneInfoD1Ev(
    QQuick3DViewport::SubsceneInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DViewport::SubsceneInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DViewport_SubsceneInfo() {
  return new QMetaType(QMetaType::fromType<QQuick3DViewport::SubsceneInfo>());
}
