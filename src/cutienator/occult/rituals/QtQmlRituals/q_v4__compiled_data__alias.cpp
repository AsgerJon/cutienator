//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::CompiledData::Alias::isReadOnly() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData5Alias10isReadOnlyEv(
    const QV4::CompiledData::Alias *self) {
  return self->isReadOnly();
}

//  void QV4::CompiledData::Alias::setIsReadOnly(bool isReadOnly)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias13setIsReadOnlyEb(
    QV4::CompiledData::Alias *self,
    bool isReadOnly) {
  self->setIsReadOnly(isReadOnly);
}

//  quint32 QV4::CompiledData::Alias::nameIndex() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData5Alias9nameIndexEv(
    const QV4::CompiledData::Alias *self) {
  return self->nameIndex();
}

//  void QV4::CompiledData::Alias::setNameIndex(quint32 nameIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias12setNameIndexEj(
    QV4::CompiledData::Alias *self,
    quint32 nameIndex) {
  self->setNameIndex(nameIndex);
}

//  quint32 QV4::CompiledData::Alias::idIndex() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData5Alias7idIndexEv(
    const QV4::CompiledData::Alias *self) {
  return self->idIndex();
}

//  void QV4::CompiledData::Alias::setIdIndex(quint32 idIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias10setIdIndexEj(
    QV4::CompiledData::Alias *self,
    quint32 idIndex) {
  self->setIdIndex(idIndex);
}

//  quint32 QV4::CompiledData::Alias::propertyNameIndex() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData5Alias17propertyNameIndexEv(
    const QV4::CompiledData::Alias *self) {
  return self->propertyNameIndex();
}

//  void QV4::CompiledData::Alias::setPropertyNameIndex(quint32
//      propertyNameIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias20setPropertyNameIndexEj(
    QV4::CompiledData::Alias *self,
    quint32 propertyNameIndex) {
  self->setPropertyNameIndex(propertyNameIndex);
}

//  Location QV4::CompiledData::Alias::location() const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_ZNK3QV412CompiledData5Alias8locationEv(
    const QV4::CompiledData::Alias *self) {
  return new QV4::CompiledData::Location(self->location());
}

//  void QV4::CompiledData::Alias::setLocation(Location location)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias11setLocationENS0_8LocationE(
    QV4::CompiledData::Alias *self,
    const QV4::CompiledData::Location *location) {
  self->setLocation(*location);
}

//  Location QV4::CompiledData::Alias::referenceLocation() const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_ZNK3QV412CompiledData5Alias17referenceLocationEv(
    const QV4::CompiledData::Alias *self) {
  return new QV4::CompiledData::Location(self->referenceLocation());
}

//  void QV4::CompiledData::Alias::setReferenceLocation(Location
//      referenceLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5Alias20setReferenceLocationENS0_8LocationE(
    QV4::CompiledData::Alias *self,
    const QV4::CompiledData::Location *referenceLocation) {
  self->setReferenceLocation(*referenceLocation);
}

//  QV4::CompiledData::Alias::~Alias()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5AliasD1Ev(QV4::CompiledData::Alias *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Alias::Alias()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Alias *ritual_ZN3QV412CompiledData5AliasC1Ev() {
  return new QV4::CompiledData::Alias();
}

//  QV4::CompiledData::Alias::Alias(const QV4::CompiledData::Alias &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Alias *ritual_ZN3QV412CompiledData5AliasC1ERKS1_(
    const QV4::CompiledData::Alias *other) {
  return new QV4::CompiledData::Alias(*other);
}

//  reads the data member Location QV4::CompiledData::Alias::m_location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData5Alias10m_location(
    QV4::CompiledData::Alias *self) {
  return &self->m_location;
}

//  writes the data member Location QV4::CompiledData::Alias::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData5Alias10m_location(
    QV4::CompiledData::Alias *self,
    const QV4::CompiledData::Location *value) {
  self->m_location = *value;
}

//  reads the data member Location
//      QV4::CompiledData::Alias::m_referenceLocation
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData5Alias19m_referenceLocation(
    QV4::CompiledData::Alias *self) {
  return &self->m_referenceLocation;
}

//  writes the data member Location
//      QV4::CompiledData::Alias::m_referenceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData5Alias19m_referenceLocation(
    QV4::CompiledData::Alias *self,
    const QV4::CompiledData::Location *value) {
  self->m_referenceLocation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Alias, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Alias() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Alias>());
}
