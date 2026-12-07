//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectInternalTypes::GadgetData::~GadgetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes10GadgetDataD1Ev(
    QRemoteObjectInternalTypes::GadgetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::GadgetData::GadgetData()
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::GadgetData *ritual_ZN26QRemoteObjectInternalTypes10GadgetDataC1Ev() {
  return new QRemoteObjectInternalTypes::GadgetData();
}

//  QRemoteObjectInternalTypes::GadgetData::GadgetData(const
//      QRemoteObjectInternalTypes::GadgetData &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::GadgetData *ritual_ZN26QRemoteObjectInternalTypes10GadgetDataC1ERKS0_(
    const QRemoteObjectInternalTypes::GadgetData *other) {
  return new QRemoteObjectInternalTypes::GadgetData(*other);
}

//  reads the data member QList<GadgetProperty>
//      QRemoteObjectInternalTypes::GadgetData::properties
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::GadgetProperty> *ritual_get_26QRemoteObjectInternalTypes10GadgetData10properties(
    QRemoteObjectInternalTypes::GadgetData *self) {
  return &self->properties;
}

//  writes the data member QList<GadgetProperty>
//      QRemoteObjectInternalTypes::GadgetData::properties
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes10GadgetData10properties(
    QRemoteObjectInternalTypes::GadgetData *self,
    const QList<QRemoteObjectInternalTypes::GadgetProperty> *value) {
  self->properties = *value;
}

//  reads the data member QList<EnumData>
//      QRemoteObjectInternalTypes::GadgetData::enums
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::EnumData> *ritual_get_26QRemoteObjectInternalTypes10GadgetData5enums(
    QRemoteObjectInternalTypes::GadgetData *self) {
  return &self->enums;
}

//  writes the data member QList<EnumData>
//      QRemoteObjectInternalTypes::GadgetData::enums
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes10GadgetData5enums(
    QRemoteObjectInternalTypes::GadgetData *self,
    const QList<QRemoteObjectInternalTypes::EnumData> *value) {
  self->enums = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::GadgetData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_GadgetData() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::GadgetData>());
}
