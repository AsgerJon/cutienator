//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmltabledata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/6.12.0/QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/6.12.0/QtScxml/private/qscxmltabledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlInternal::GeneratedTableData::MetaDataInfo::~MetaDataInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoD1Ev(
    QScxmlInternal::GeneratedTableData::MetaDataInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo()
extern "C" Q_DECL_EXPORT
QScxmlInternal::GeneratedTableData::MetaDataInfo *ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoC1Ev() {
  return new QScxmlInternal::GeneratedTableData::MetaDataInfo();
}

//  QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo(const
//      QScxmlInternal::GeneratedTableData::MetaDataInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlInternal::GeneratedTableData::MetaDataInfo *ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoC1ERKS1_(
    const QScxmlInternal::GeneratedTableData::MetaDataInfo *other) {
  return new QScxmlInternal::GeneratedTableData::MetaDataInfo(*other);
}

//  reads the data member QStringList
//      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QScxmlInternal18GeneratedTableData12MetaDataInfo10stateNames(
    QScxmlInternal::GeneratedTableData::MetaDataInfo *self) {
  return &self->stateNames;
}

//  writes the data member QStringList
//      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames
extern "C" Q_DECL_EXPORT
void ritual_set_14QScxmlInternal18GeneratedTableData12MetaDataInfo10stateNames(
    QScxmlInternal::GeneratedTableData::MetaDataInfo *self,
    const QList<QString> *value) {
  self->stateNames = *value;
}
