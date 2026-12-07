//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dinstancing.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3dinstancing.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qcolor.h>

//  QVector3D QQuick3DInstancing::InstanceTableEntry::getPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DInstancing18InstanceTableEntry11getPositionEv(
    const QQuick3DInstancing::InstanceTableEntry *self) {
  return new QVector3D(self->getPosition());
}

//  QVector3D QQuick3DInstancing::InstanceTableEntry::getScale() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DInstancing18InstanceTableEntry8getScaleEv(
    const QQuick3DInstancing::InstanceTableEntry *self) {
  return new QVector3D(self->getScale());
}

//  QQuaternion QQuick3DInstancing::InstanceTableEntry::getRotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK18QQuick3DInstancing18InstanceTableEntry11getRotationEv(
    const QQuick3DInstancing::InstanceTableEntry *self) {
  return new QQuaternion(self->getRotation());
}

//  QColor QQuick3DInstancing::InstanceTableEntry::getColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK18QQuick3DInstancing18InstanceTableEntry8getColorEv(
    const QQuick3DInstancing::InstanceTableEntry *self) {
  return new QColor(self->getColor());
}

//  QQuick3DInstancing::InstanceTableEntry::~InstanceTableEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing18InstanceTableEntryD1Ev(
    QQuick3DInstancing::InstanceTableEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry()
extern "C" Q_DECL_EXPORT
QQuick3DInstancing::InstanceTableEntry *ritual_ZN18QQuick3DInstancing18InstanceTableEntryC1Ev() {
  return new QQuick3DInstancing::InstanceTableEntry();
}

//  QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry(const
//      QQuick3DInstancing::InstanceTableEntry &other)
extern "C" Q_DECL_EXPORT
QQuick3DInstancing::InstanceTableEntry *ritual_ZN18QQuick3DInstancing18InstanceTableEntryC1ERKS0_(
    const QQuick3DInstancing::InstanceTableEntry *other) {
  return new QQuick3DInstancing::InstanceTableEntry(*other);
}

//  reads the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row0
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QQuick3DInstancing18InstanceTableEntry4row0(
    QQuick3DInstancing::InstanceTableEntry *self) {
  return &self->row0;
}

//  writes the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row0
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DInstancing18InstanceTableEntry4row0(
    QQuick3DInstancing::InstanceTableEntry *self,
    const QVector4D *value) {
  self->row0 = *value;
}

//  reads the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row1
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QQuick3DInstancing18InstanceTableEntry4row1(
    QQuick3DInstancing::InstanceTableEntry *self) {
  return &self->row1;
}

//  writes the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row1
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DInstancing18InstanceTableEntry4row1(
    QQuick3DInstancing::InstanceTableEntry *self,
    const QVector4D *value) {
  self->row1 = *value;
}

//  reads the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row2
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QQuick3DInstancing18InstanceTableEntry4row2(
    QQuick3DInstancing::InstanceTableEntry *self) {
  return &self->row2;
}

//  writes the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::row2
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DInstancing18InstanceTableEntry4row2(
    QQuick3DInstancing::InstanceTableEntry *self,
    const QVector4D *value) {
  self->row2 = *value;
}

//  reads the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QQuick3DInstancing18InstanceTableEntry5color(
    QQuick3DInstancing::InstanceTableEntry *self) {
  return &self->color;
}

//  writes the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::color
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DInstancing18InstanceTableEntry5color(
    QQuick3DInstancing::InstanceTableEntry *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::instanceData
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QQuick3DInstancing18InstanceTableEntry12instanceData(
    QQuick3DInstancing::InstanceTableEntry *self) {
  return &self->instanceData;
}

//  writes the data member QVector4D
//      QQuick3DInstancing::InstanceTableEntry::instanceData
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DInstancing18InstanceTableEntry12instanceData(
    QQuick3DInstancing::InstanceTableEntry *self,
    const QVector4D *value) {
  self->instanceData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DInstancing::InstanceTableEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DInstancing_InstanceTableEntry() {
  return new QMetaType(QMetaType::fromType<QQuick3DInstancing::InstanceTableEntry>());
}
