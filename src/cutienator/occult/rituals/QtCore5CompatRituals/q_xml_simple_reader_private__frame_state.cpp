//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXmlSimpleReaderPrivate::FrameState::FrameState()
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::FrameState *ritual_ZN23QXmlSimpleReaderPrivate10FrameStateC1Ev() {
  return new QXmlSimpleReaderPrivate::FrameState();
}

//  reads the data member FrameType
//      QXmlSimpleReaderPrivate::FrameState::frame
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::FrameType ritual_get_23QXmlSimpleReaderPrivate10FrameState5frame(
    QXmlSimpleReaderPrivate::FrameState *self) {
  return self->frame;
}

//  writes the data member FrameType
//      QXmlSimpleReaderPrivate::FrameState::frame
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10FrameState5frame(
    QXmlSimpleReaderPrivate::FrameState *self,
    QXmlSimpleReaderPrivate::FrameType value) {
  self->frame = value;
}

//  reads the data member int QXmlSimpleReaderPrivate::FrameState::state
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate10FrameState5state(
    QXmlSimpleReaderPrivate::FrameState *self) {
  return self->state;
}

//  writes the data member int QXmlSimpleReaderPrivate::FrameState::state
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10FrameState5state(
    QXmlSimpleReaderPrivate::FrameState *self,
    int value) {
  self->state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlSimpleReaderPrivate::FrameState::~FrameState()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate10FrameStateD1Ev(
    QXmlSimpleReaderPrivate::FrameState *self) {
  delete self;
}
