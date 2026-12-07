//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsmeshutils_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsmeshutils_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DPhysicsMeshManager::~QQuick3DPhysicsMeshManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuick3DPhysicsMeshManagerD1Ev(
    QQuick3DPhysicsMeshManager *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DPhysicsMeshManager::QQuick3DPhysicsMeshManager()
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsMeshManager *ritual_ZN26QQuick3DPhysicsMeshManagerC1Ev() {
  return new QQuick3DPhysicsMeshManager();
}

//  QQuick3DPhysicsMeshManager::QQuick3DPhysicsMeshManager(const
//      QQuick3DPhysicsMeshManager &other)
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsMeshManager *ritual_ZN26QQuick3DPhysicsMeshManagerC1ERKS_(
    const QQuick3DPhysicsMeshManager *other) {
  return new QQuick3DPhysicsMeshManager(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DPhysicsMeshManager, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DPhysicsMeshManager() {
  return new QMetaType(QMetaType::fromType<QQuick3DPhysicsMeshManager>());
}
