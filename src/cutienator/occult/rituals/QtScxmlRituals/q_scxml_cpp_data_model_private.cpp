//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcppdatamodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/6.12.0/QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/6.12.0/QtScxml/private/qscxmlcppdatamodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/qscxmlevent.h>

//  QScxmlCppDataModelPrivate::QScxmlCppDataModelPrivate()
extern "C" Q_DECL_EXPORT
QScxmlCppDataModelPrivate *ritual_ZN25QScxmlCppDataModelPrivateC1Ev() {
  return new QScxmlCppDataModelPrivate();
}

//  reads the data member QScxmlEvent QScxmlCppDataModelPrivate::event
extern "C" Q_DECL_EXPORT
QScxmlEvent *ritual_get_25QScxmlCppDataModelPrivate5event(
    QScxmlCppDataModelPrivate *self) {
  return &self->event;
}

//  writes the data member QScxmlEvent QScxmlCppDataModelPrivate::event
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlCppDataModelPrivate5event(
    QScxmlCppDataModelPrivate *self,
    const QScxmlEvent *value) {
  self->event = *value;
}
