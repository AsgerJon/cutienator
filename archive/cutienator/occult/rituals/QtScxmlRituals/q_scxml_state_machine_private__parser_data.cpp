//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlstatemachine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/qscxmlerror.h>
#include <QtCore/qlist.h>

//  QScxmlStateMachinePrivate::ParserData::ParserData()
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::ParserData *ritual_ZN25QScxmlStateMachinePrivate10ParserDataC1Ev() {
  return new QScxmlStateMachinePrivate::ParserData();
}

//  reads the data member QList<QScxmlError>
//      QScxmlStateMachinePrivate::ParserData::m_errors
extern "C" Q_DECL_EXPORT
QList<QScxmlError> *ritual_get_25QScxmlStateMachinePrivate10ParserData8m_errors(
    QScxmlStateMachinePrivate::ParserData *self) {
  return &self->m_errors;
}

//  writes the data member QList<QScxmlError>
//      QScxmlStateMachinePrivate::ParserData::m_errors
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate10ParserData8m_errors(
    QScxmlStateMachinePrivate::ParserData *self,
    const QList<QScxmlError> *value) {
  self->m_errors = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachinePrivate::ParserData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachinePrivate_ParserData() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachinePrivate::ParserData>());
}
