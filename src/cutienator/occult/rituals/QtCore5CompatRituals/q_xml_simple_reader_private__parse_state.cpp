//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXmlSimpleReaderPrivate::ParseState::ParseState()
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::ParseState *ritual_ZN23QXmlSimpleReaderPrivate10ParseStateC1Ev() {
  return new QXmlSimpleReaderPrivate::ParseState();
}

//  reads the data member int QXmlSimpleReaderPrivate::ParseState::state
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate10ParseState5state(
    QXmlSimpleReaderPrivate::ParseState *self) {
  return self->state;
}

//  writes the data member int QXmlSimpleReaderPrivate::ParseState::state
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10ParseState5state(
    QXmlSimpleReaderPrivate::ParseState *self,
    int value) {
  self->state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlSimpleReaderPrivate::ParseState::~ParseState()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate10ParseStateD1Ev(
    QXmlSimpleReaderPrivate::ParseState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlSimpleReaderPrivate::ParseState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReaderPrivate_ParseState() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReaderPrivate::ParseState>());
}
