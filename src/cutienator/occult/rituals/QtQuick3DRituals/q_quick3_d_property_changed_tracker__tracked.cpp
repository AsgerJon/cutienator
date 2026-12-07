//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dshaderutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DPropertyChangedTracker::Tracked::Tracked()
extern "C" Q_DECL_EXPORT
QQuick3DPropertyChangedTracker::Tracked *ritual_ZN30QQuick3DPropertyChangedTracker7TrackedC1Ev() {
  return new QQuick3DPropertyChangedTracker::Tracked();
}

//  reads the data member QQuick3DPropertyWatcher *
//      QQuick3DPropertyChangedTracker::Tracked::watcher
extern "C" Q_DECL_EXPORT
QQuick3DPropertyWatcher *ritual_get_30QQuick3DPropertyChangedTracker7Tracked7watcher(
    QQuick3DPropertyChangedTracker::Tracked *self) {
  return self->watcher;
}

//  writes the data member QQuick3DPropertyWatcher *
//      QQuick3DPropertyChangedTracker::Tracked::watcher
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DPropertyChangedTracker7Tracked7watcher(
    QQuick3DPropertyChangedTracker::Tracked *self,
    QQuick3DPropertyWatcher *value) {
  self->watcher = value;
}

//  reads the data member int QQuick3DPropertyChangedTracker::Tracked::pid
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DPropertyChangedTracker7Tracked3pid(
    QQuick3DPropertyChangedTracker::Tracked *self) {
  return self->pid;
}

//  writes the data member int QQuick3DPropertyChangedTracker::Tracked::pid
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DPropertyChangedTracker7Tracked3pid(
    QQuick3DPropertyChangedTracker::Tracked *self,
    int value) {
  self->pid = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DPropertyChangedTracker::Tracked::~Tracked()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DPropertyChangedTracker7TrackedD1Ev(
    QQuick3DPropertyChangedTracker::Tracked *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3D/qquick3dobject.h>

//  reads the data member QPointer<QQuick3DObject>
//      QQuick3DPropertyChangedTracker::Tracked::object
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_30QQuick3DPropertyChangedTracker7Tracked6object(
    QQuick3DPropertyChangedTracker::Tracked *self) {
  return (self->object).data();
}

//  writes the data member QPointer<QQuick3DObject>
//      QQuick3DPropertyChangedTracker::Tracked::object
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DPropertyChangedTracker7Tracked6object(
    QQuick3DPropertyChangedTracker::Tracked *self,
    QQuick3DObject *value) {
  self->object = QPointer<QQuick3DObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DPropertyChangedTracker::Tracked, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DPropertyChangedTracker_Tracked() {
  return new QMetaType(QMetaType::fromType<QQuick3DPropertyChangedTracker::Tracked>());
}
