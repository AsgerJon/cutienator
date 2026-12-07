//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3d.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3d.h>
#include <QtGui/qsurfaceformat.h>

//  QSurfaceFormat QQuick3D::idealSurfaceFormat(int samples)
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_ZN8QQuick3D18idealSurfaceFormatEi(int samples) {
  return new QSurfaceFormat(QQuick3D::idealSurfaceFormat(samples));
}

//  QQuick3D::~QQuick3D()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQuick3DD1Ev(QQuick3D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3D::QQuick3D()
extern "C" Q_DECL_EXPORT
QQuick3D *ritual_ZN8QQuick3DC1Ev() {
  return new QQuick3D();
}

//  QQuick3D::QQuick3D(const QQuick3D &other)
extern "C" Q_DECL_EXPORT
QQuick3D *ritual_ZN8QQuick3DC1ERKS_(const QQuick3D *other) {
  return new QQuick3D(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3D, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3D() {
  return new QMetaType(QMetaType::fromType<QQuick3D>());
}
