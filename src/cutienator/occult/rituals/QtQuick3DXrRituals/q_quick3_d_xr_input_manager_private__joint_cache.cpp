//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DXr/6.
//  12.0/QtQuick3DXr/private/qquick3dxrinputmanager_visionos_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DXr/qtquick3dxrglobal.h>
#include <QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#if defined(Q_OS_VISIONOS)
#include <QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#include <QtQuick3DXr/QtQuick3DXr>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/private/qquick3dxrinputmanager_visionos_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qlist.h>

//  QQuick3DXrInputManagerPrivate::JointCache::JointCache()
extern "C" Q_DECL_EXPORT
QQuick3DXrInputManagerPrivate::JointCache *ritual_ZN29QQuick3DXrInputManagerPrivate10JointCacheC1Ev() {
  return new QQuick3DXrInputManagerPrivate::JointCache();
}

//  reads the data member QList<QVector3D>
//      QQuick3DXrInputManagerPrivate::JointCache::positions
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_29QQuick3DXrInputManagerPrivate10JointCache9positions(
    QQuick3DXrInputManagerPrivate::JointCache *self) {
  return &self->positions;
}

//  writes the data member QList<QVector3D>
//      QQuick3DXrInputManagerPrivate::JointCache::positions
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DXrInputManagerPrivate10JointCache9positions(
    QQuick3DXrInputManagerPrivate::JointCache *self,
    const QList<QVector3D> *value) {
  self->positions = *value;
}

//  reads the data member QList<QQuaternion>
//      QQuick3DXrInputManagerPrivate::JointCache::rotations
extern "C" Q_DECL_EXPORT
QList<QQuaternion> *ritual_get_29QQuick3DXrInputManagerPrivate10JointCache9rotations(
    QQuick3DXrInputManagerPrivate::JointCache *self) {
  return &self->rotations;
}

//  writes the data member QList<QQuaternion>
//      QQuick3DXrInputManagerPrivate::JointCache::rotations
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DXrInputManagerPrivate10JointCache9rotations(
    QQuick3DXrInputManagerPrivate::JointCache *self,
    const QList<QQuaternion> *value) {
  self->rotations = *value;
}

#endif  // defined(Q_OS_VISIONOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_VISIONOS)

//  QQuick3DXrInputManagerPrivate::JointCache::~JointCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DXrInputManagerPrivate10JointCacheD1Ev(
    QQuick3DXrInputManagerPrivate::JointCache *self) {
  delete self;
}

#endif  // defined(Q_OS_VISIONOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_VISIONOS)

//  the QMetaType of QQuick3DXrInputManagerPrivate::JointCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DXrInputManagerPrivate_JointCache() {
  return new QMetaType(QMetaType::fromType<QQuick3DXrInputManagerPrivate::JointCache>());
}

#endif  // defined(Q_OS_VISIONOS)
