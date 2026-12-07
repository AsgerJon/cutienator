//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DSceneManager::LightmapSourceTracker::~LightmapSourceTracker()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerD1Ev(
    QQuick3DSceneManager::LightmapSourceTracker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQuick3DSceneManager::LightmapSourceTracker::LightmapSourceTracker()
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::LightmapSourceTracker *ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerC1Ev() {
  return new QQuick3DSceneManager::LightmapSourceTracker();
}

//  QQuick3DSceneManager::LightmapSourceTracker::LightmapSourceTracker(const
//      QQuick3DSceneManager::LightmapSourceTracker &other)
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::LightmapSourceTracker *ritual_ZN20QQuick3DSceneManager21LightmapSourceTrackerC1ERKS0_(
    const QQuick3DSceneManager::LightmapSourceTracker *other) {
  return new QQuick3DSceneManager::LightmapSourceTracker(*other);
}

//  reads the data member QString
//      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQuick3DSceneManager21LightmapSourceTracker14lightmapSource(
    QQuick3DSceneManager::LightmapSourceTracker *self) {
  return new QString(self->lightmapSource);
}

//  writes the data member QString
//      QQuick3DSceneManager::LightmapSourceTracker::lightmapSource
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager21LightmapSourceTracker14lightmapSource(
    QQuick3DSceneManager::LightmapSourceTracker *self,
    const QString *value) {
  self->lightmapSource = *value;
}

//  reads the data member bool
//      QQuick3DSceneManager::LightmapSourceTracker::isDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuick3DSceneManager21LightmapSourceTracker7isDirty(
    QQuick3DSceneManager::LightmapSourceTracker *self) {
  return self->isDirty;
}

//  writes the data member bool
//      QQuick3DSceneManager::LightmapSourceTracker::isDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager21LightmapSourceTracker7isDirty(
    QQuick3DSceneManager::LightmapSourceTracker *self,
    bool value) {
  self->isDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DSceneManager::LightmapSourceTracker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DSceneManager_LightmapSourceTracker() {
  return new QMetaType(QMetaType::fromType<QQuick3DSceneManager::LightmapSourceTracker>());
}
