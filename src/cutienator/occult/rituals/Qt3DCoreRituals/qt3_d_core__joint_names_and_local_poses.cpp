//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/sqt_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/sqt_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::JointNamesAndLocalPoses::~JointNamesAndLocalPoses()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore23JointNamesAndLocalPosesD1Ev(
    Qt3DCore::JointNamesAndLocalPoses *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses()
extern "C" Q_DECL_EXPORT
Qt3DCore::JointNamesAndLocalPoses *ritual_ZN8Qt3DCore23JointNamesAndLocalPosesC1Ev() {
  return new Qt3DCore::JointNamesAndLocalPoses();
}

//  Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses(const
//      Qt3DCore::JointNamesAndLocalPoses &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::JointNamesAndLocalPoses *ritual_ZN8Qt3DCore23JointNamesAndLocalPosesC1ERKS0_(
    const Qt3DCore::JointNamesAndLocalPoses *other) {
  return new Qt3DCore::JointNamesAndLocalPoses(*other);
}

//  reads the data member QList<QString>
//      Qt3DCore::JointNamesAndLocalPoses::names
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8Qt3DCore23JointNamesAndLocalPoses5names(
    Qt3DCore::JointNamesAndLocalPoses *self) {
  return &self->names;
}

//  writes the data member QList<QString>
//      Qt3DCore::JointNamesAndLocalPoses::names
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore23JointNamesAndLocalPoses5names(
    Qt3DCore::JointNamesAndLocalPoses *self,
    const QList<QString> *value) {
  self->names = *value;
}

//  reads the data member QList<Sqt>
//      Qt3DCore::JointNamesAndLocalPoses::localPoses
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::Sqt> *ritual_get_8Qt3DCore23JointNamesAndLocalPoses10localPoses(
    Qt3DCore::JointNamesAndLocalPoses *self) {
  return &self->localPoses;
}

//  writes the data member QList<Sqt>
//      Qt3DCore::JointNamesAndLocalPoses::localPoses
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore23JointNamesAndLocalPoses10localPoses(
    Qt3DCore::JointNamesAndLocalPoses *self,
    const QList<Qt3DCore::Sqt> *value) {
  self->localPoses = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::JointNamesAndLocalPoses, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_JointNamesAndLocalPoses() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::JointNamesAndLocalPoses>());
}
