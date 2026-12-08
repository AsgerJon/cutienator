//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequiredPropertyInfo::~RequiredPropertyInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20RequiredPropertyInfoD1Ev(RequiredPropertyInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  RequiredPropertyInfo::RequiredPropertyInfo()
extern "C" Q_DECL_EXPORT
RequiredPropertyInfo *ritual_ZN20RequiredPropertyInfoC1Ev() {
  return new RequiredPropertyInfo();
}

//  RequiredPropertyInfo::RequiredPropertyInfo(const RequiredPropertyInfo
//      &other)
extern "C" Q_DECL_EXPORT
RequiredPropertyInfo *ritual_ZN20RequiredPropertyInfoC1ERKS_(
    const RequiredPropertyInfo *other) {
  return new RequiredPropertyInfo(*other);
}

//  reads the data member QString RequiredPropertyInfo::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20RequiredPropertyInfo12propertyName(
    RequiredPropertyInfo *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString RequiredPropertyInfo::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_20RequiredPropertyInfo12propertyName(
    RequiredPropertyInfo *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QUrl RequiredPropertyInfo::fileUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_20RequiredPropertyInfo7fileUrl(RequiredPropertyInfo *self) {
  return &self->fileUrl;
}

//  writes the data member QUrl RequiredPropertyInfo::fileUrl
extern "C" Q_DECL_EXPORT
void ritual_set_20RequiredPropertyInfo7fileUrl(
    RequiredPropertyInfo *self,
    const QUrl *value) {
  self->fileUrl = *value;
}

//  reads the data member QV4::CompiledData::Location
//      RequiredPropertyInfo::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_20RequiredPropertyInfo8location(
    RequiredPropertyInfo *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      RequiredPropertyInfo::location
extern "C" Q_DECL_EXPORT
void ritual_set_20RequiredPropertyInfo8location(
    RequiredPropertyInfo *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member QList<AliasToRequiredInfo>
//      RequiredPropertyInfo::aliasesToRequired
extern "C" Q_DECL_EXPORT
QList<AliasToRequiredInfo> *ritual_get_20RequiredPropertyInfo17aliasesToRequired(
    RequiredPropertyInfo *self) {
  return &self->aliasesToRequired;
}

//  writes the data member QList<AliasToRequiredInfo>
//      RequiredPropertyInfo::aliasesToRequired
extern "C" Q_DECL_EXPORT
void ritual_set_20RequiredPropertyInfo17aliasesToRequired(
    RequiredPropertyInfo *self,
    const QList<AliasToRequiredInfo> *value) {
  self->aliasesToRequired = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequiredPropertyInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequiredPropertyInfo() {
  return new QMetaType(QMetaType::fromType<RequiredPropertyInfo>());
}
