//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirdata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldirdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlQmldirData::PrioritizedImport::PrioritizedImport()
extern "C" Q_DECL_EXPORT
QQmlQmldirData::PrioritizedImport *ritual_ZN14QQmlQmldirData17PrioritizedImportC1Ev() {
  return new QQmlQmldirData::PrioritizedImport();
}

//  reads the data member int QQmlQmldirData::PrioritizedImport::priority
extern "C" Q_DECL_EXPORT
int ritual_get_14QQmlQmldirData17PrioritizedImport8priority(
    QQmlQmldirData::PrioritizedImport *self) {
  return self->priority;
}

//  writes the data member int QQmlQmldirData::PrioritizedImport::priority
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlQmldirData17PrioritizedImport8priority(
    QQmlQmldirData::PrioritizedImport *self,
    int value) {
  self->priority = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlQmldirData::PrioritizedImport::~PrioritizedImport()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlQmldirData17PrioritizedImportD1Ev(
    QQmlQmldirData::PrioritizedImport *self) {
  delete self;
}
