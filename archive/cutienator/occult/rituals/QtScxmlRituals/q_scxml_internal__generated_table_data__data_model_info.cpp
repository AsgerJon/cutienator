//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmltabledata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmltabledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlInternal::GeneratedTableData::DataModelInfo::~DataModelInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfoD1Ev(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlInternal::GeneratedTableData::DataModelInfo::DataModelInfo()
extern "C" Q_DECL_EXPORT
QScxmlInternal::GeneratedTableData::DataModelInfo *ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfoC1Ev() {
  return new QScxmlInternal::GeneratedTableData::DataModelInfo();
}

//  QScxmlInternal::GeneratedTableData::DataModelInfo::DataModelInfo(const
//      QScxmlInternal::GeneratedTableData::DataModelInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlInternal::GeneratedTableData::DataModelInfo *ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfoC1ERKS1_(
    const QScxmlInternal::GeneratedTableData::DataModelInfo *other) {
  return new QScxmlInternal::GeneratedTableData::DataModelInfo(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::stringEvaluators
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo16stringEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self) {
  return &self->stringEvaluators;
}

//  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::stringEvaluators
extern "C" Q_DECL_EXPORT
void ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo16stringEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self,
    const QHash<int, QString> *value) {
  self->stringEvaluators = *value;
}

//  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::boolEvaluators
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo14boolEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self) {
  return &self->boolEvaluators;
}

//  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::boolEvaluators
extern "C" Q_DECL_EXPORT
void ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo14boolEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self,
    const QHash<int, QString> *value) {
  self->boolEvaluators = *value;
}

//  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::variantEvaluators
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo17variantEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self) {
  return &self->variantEvaluators;
}

//  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::variantEvaluators
extern "C" Q_DECL_EXPORT
void ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo17variantEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self,
    const QHash<int, QString> *value) {
  self->variantEvaluators = *value;
}

//  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::voidEvaluators
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo14voidEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self) {
  return &self->voidEvaluators;
}

//  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
//      QString>
//      QScxmlInternal::GeneratedTableData::DataModelInfo::voidEvaluators
extern "C" Q_DECL_EXPORT
void ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo14voidEvaluators(
    QScxmlInternal::GeneratedTableData::DataModelInfo *self,
    const QHash<int, QString> *value) {
  self->voidEvaluators = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlInternal::GeneratedTableData::DataModelInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlInternal_GeneratedTableData_DataModelInfo() {
  return new QMetaType(QMetaType::fromType<QScxmlInternal::GeneratedTableData::DataModelInfo>());
}
