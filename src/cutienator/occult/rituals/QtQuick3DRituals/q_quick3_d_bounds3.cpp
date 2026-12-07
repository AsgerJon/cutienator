//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QVector3D QQuick3DBounds3::minimum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK15QQuick3DBounds37minimumEv(
    const QQuick3DBounds3 *self) {
  return new QVector3D(self->minimum());
}

//  QVector3D QQuick3DBounds3::maximum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK15QQuick3DBounds37maximumEv(
    const QQuick3DBounds3 *self) {
  return new QVector3D(self->maximum());
}

//  QQuick3DBounds3::~QQuick3DBounds3()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuick3DBounds3D1Ev(QQuick3DBounds3 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgbounds3_p.h>

//  QQuick3DBounds3::QQuick3DBounds3()
extern "C" Q_DECL_EXPORT
QQuick3DBounds3 *ritual_ZN15QQuick3DBounds3C1Ev() {
  return new QQuick3DBounds3();
}

//  QQuick3DBounds3::QQuick3DBounds3(const QQuick3DBounds3 &other)
extern "C" Q_DECL_EXPORT
QQuick3DBounds3 *ritual_ZN15QQuick3DBounds3C1ERKS_(
    const QQuick3DBounds3 *other) {
  return new QQuick3DBounds3(*other);
}

//  reads the data member QSSGBounds3 QQuick3DBounds3::bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_15QQuick3DBounds36bounds(QQuick3DBounds3 *self) {
  return &self->bounds;
}

//  writes the data member QSSGBounds3 QQuick3DBounds3::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuick3DBounds36bounds(
    QQuick3DBounds3 *self,
    const QSSGBounds3 *value) {
  self->bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DBounds3, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DBounds3() {
  return new QMetaType(QMetaType::fromType<QQuick3DBounds3>());
}

//  the meta-object moc wrote for QQuick3DBounds3, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DBounds3() {
  return &QQuick3DBounds3::staticMetaObject;
}
