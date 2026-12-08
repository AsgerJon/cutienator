//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/QMatrix3x3>

//  RotationData::RotationData()
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataC1Ev() {
  return new RotationData();
}

//  RotationData::RotationData(const QVector3D &r)
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataC1ERK9QVector3D(const QVector3D *r) {
  return new RotationData(*r);
}

//  RotationData::RotationData(const QQuaternion &r)
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataC1ERK11QQuaternion(
    const QQuaternion *r) {
  return new RotationData(*r);
}

//  RotationData &RotationData::operator=(const QVector3D &r)
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataaSERK9QVector3D(
    RotationData *self,
    const QVector3D *r) {
  return &(self->operator=(*r));
}

//  RotationData &RotationData::operator=(const QQuaternion &r)
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataaSERK11QQuaternion(
    RotationData *self,
    const QQuaternion *r) {
  return &(self->operator=(*r));
}

//  bool operator==(const RotationData &a, const RotationData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12RotationDataS1_(
    const RotationData *a,
    const RotationData *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const RotationData &a, const RotationData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12RotationDataS1_(
    const RotationData *a,
    const RotationData *b) {
  return operator!=(*a, *b);
}

//  bool operator==(const RotationData &a, const QVector3D &eulerRotation)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12RotationDataRK9QVector3D(
    const RotationData *a,
    const QVector3D *eulerRotation) {
  return operator==(*a, *eulerRotation);
}

//  bool operator!=(const RotationData &a, const QVector3D &eulerRotation)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12RotationDataRK9QVector3D(
    const RotationData *a,
    const QVector3D *eulerRotation) {
  return operator!=(*a, *eulerRotation);
}

//  bool operator==(const QVector3D &eulerRotation, const RotationData &a)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QVector3DRK12RotationData(
    const QVector3D *eulerRotation,
    const RotationData *a) {
  return operator==(*eulerRotation, *a);
}

//  bool operator!=(const QVector3D &eulerRotation, const RotationData &a)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QVector3DRK12RotationData(
    const QVector3D *eulerRotation,
    const RotationData *a) {
  return operator!=(*eulerRotation, *a);
}

//  bool operator==(const RotationData &a, const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12RotationDataRK11QQuaternion(
    const RotationData *a,
    const QQuaternion *rotation) {
  return operator==(*a, *rotation);
}

//  bool operator!=(const RotationData &a, const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12RotationDataRK11QQuaternion(
    const RotationData *a,
    const QQuaternion *rotation) {
  return operator!=(*a, *rotation);
}

//  bool operator==(const QQuaternion &rotation, const RotationData &a)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK11QQuaternionRK12RotationData(
    const QQuaternion *rotation,
    const RotationData *a) {
  return operator==(*rotation, *a);
}

//  bool operator!=(const QQuaternion &rotation, const RotationData &a)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK11QQuaternionRK12RotationData(
    const QQuaternion *rotation,
    const RotationData *a) {
  return operator!=(*rotation, *a);
}

//  QVector3D RotationData::toEulerAngles() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK12RotationData13toEulerAnglesEv(
    const RotationData *self) {
  return new QVector3D(self->toEulerAngles());
}

//  QQuaternion RotationData::toQuaternion() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK12RotationData12toQuaternionEv(
    const RotationData *self) {
  return new QQuaternion(self->toQuaternion());
}

//  QMatrix3x3 RotationData::toRotationMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_ZNK12RotationData16toRotationMatrixEv(
    const RotationData *self) {
  return new QMatrix3x3(self->toRotationMatrix());
}

//  double RotationData::dotProduct(const QQuaternion &q1, const QQuaternion
//      &q2)
extern "C" Q_DECL_EXPORT
double ritual_ZN12RotationData10dotProductERK11QQuaternionS2_(
    const QQuaternion *q1,
    const QQuaternion *q2) {
  return RotationData::dotProduct(*q1, *q2);
}

//  bool RotationData::fuzzyQuaternionCompare(const QQuaternion &a, const
//      QQuaternion &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12RotationData22fuzzyQuaternionCompareERK11QQuaternionS2_(
    const QQuaternion *a,
    const QQuaternion *b) {
  return RotationData::fuzzyQuaternionCompare(*a, *b);
}

//  RotationData::~RotationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12RotationDataD1Ev(RotationData *self) {
  delete self;
}

//  a QMatrix3x3 a ritual of RotationData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_RotationData__QMatrix3x3(QMatrix3x3 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  RotationData::RotationData(const RotationData &other)
extern "C" Q_DECL_EXPORT
RotationData *ritual_ZN12RotationDataC1ERKS_(const RotationData *other) {
  return new RotationData(*other);
}

//  reads the data member QQuaternion RotationData::m_quatRot
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_12RotationData9m_quatRot(RotationData *self) {
  return &self->m_quatRot;
}

//  writes the data member QQuaternion RotationData::m_quatRot
extern "C" Q_DECL_EXPORT
void ritual_set_12RotationData9m_quatRot(
    RotationData *self,
    const QQuaternion *value) {
  self->m_quatRot = *value;
}

//  reads the data member QVector3D RotationData::m_eulerRot
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_12RotationData10m_eulerRot(RotationData *self) {
  return &self->m_eulerRot;
}

//  writes the data member QVector3D RotationData::m_eulerRot
extern "C" Q_DECL_EXPORT
void ritual_set_12RotationData10m_eulerRot(
    RotationData *self,
    const QVector3D *value) {
  self->m_eulerRot = *value;
}

//  reads the data member Dirty RotationData::m_dirty
extern "C" Q_DECL_EXPORT
RotationData::Dirty ritual_get_12RotationData7m_dirty(RotationData *self) {
  return self->m_dirty;
}

//  writes the data member Dirty RotationData::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_12RotationData7m_dirty(
    RotationData *self,
    RotationData::Dirty value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RotationData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RotationData() {
  return new QMetaType(QMetaType::fromType<RotationData>());
}
