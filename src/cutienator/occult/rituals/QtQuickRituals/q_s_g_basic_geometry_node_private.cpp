//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgnode_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate()
extern "C" Q_DECL_EXPORT
QSGBasicGeometryNodePrivate *ritual_ZN27QSGBasicGeometryNodePrivateC1Ev() {
  return new QSGBasicGeometryNodePrivate();
}

//  QSGBasicGeometryNodePrivate::~QSGBasicGeometryNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGBasicGeometryNodePrivateD1Ev(
    QSGBasicGeometryNodePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate(const
//      QSGBasicGeometryNodePrivate &other)
extern "C" Q_DECL_EXPORT
QSGBasicGeometryNodePrivate *ritual_ZN27QSGBasicGeometryNodePrivateC1ERKS_(
    const QSGBasicGeometryNodePrivate *other) {
  return new QSGBasicGeometryNodePrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBasicGeometryNodePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBasicGeometryNodePrivate() {
  return new QMetaType(QMetaType::fromType<QSGBasicGeometryNodePrivate>());
}
