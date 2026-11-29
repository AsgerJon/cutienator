//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DTextureInternalChange::~QQuick3DTextureInternalChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DTextureInternalChangeD1Ev(
    QQuick3DTextureInternalChange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DTextureInternalChange::QQuick3DTextureInternalChange()
extern "C" Q_DECL_EXPORT
QQuick3DTextureInternalChange *ritual_ZN29QQuick3DTextureInternalChangeC1Ev() {
  return new QQuick3DTextureInternalChange();
}

//  QQuick3DTextureInternalChange::QQuick3DTextureInternalChange(const
//      QQuick3DTextureInternalChange &other)
extern "C" Q_DECL_EXPORT
QQuick3DTextureInternalChange *ritual_ZN29QQuick3DTextureInternalChangeC1ERKS_(
    const QQuick3DTextureInternalChange *other) {
  return new QQuick3DTextureInternalChange(*other);
}

//  reads the data member Type QQuick3DTextureInternalChange::type
extern "C" Q_DECL_EXPORT
QQuick3DTextureInternalChange::Type ritual_get_29QQuick3DTextureInternalChange4type(
    QQuick3DTextureInternalChange *self) {
  return self->type;
}

//  writes the data member Type QQuick3DTextureInternalChange::type
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DTextureInternalChange4type(
    QQuick3DTextureInternalChange *self,
    QQuick3DTextureInternalChange::Type value) {
  self->type = value;
}
