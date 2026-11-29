//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfileselector_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfileselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFileSelectorSharedData::~QFileSelectorSharedData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSelectorSharedDataD1Ev(QFileSelectorSharedData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QFileSelectorSharedData::QFileSelectorSharedData()
extern "C" Q_DECL_EXPORT
QFileSelectorSharedData *ritual_ZN23QFileSelectorSharedDataC1Ev() {
  return new QFileSelectorSharedData();
}

//  QFileSelectorSharedData::QFileSelectorSharedData(const
//      QFileSelectorSharedData &other)
extern "C" Q_DECL_EXPORT
QFileSelectorSharedData *ritual_ZN23QFileSelectorSharedDataC1ERKS_(
    const QFileSelectorSharedData *other) {
  return new QFileSelectorSharedData(*other);
}

//  reads the data member QStringList
//      QFileSelectorSharedData::staticSelectors
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QFileSelectorSharedData15staticSelectors(
    QFileSelectorSharedData *self) {
  return &self->staticSelectors;
}

//  writes the data member QStringList
//      QFileSelectorSharedData::staticSelectors
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSelectorSharedData15staticSelectors(
    QFileSelectorSharedData *self,
    const QList<QString> *value) {
  self->staticSelectors = *value;
}

//  reads the data member QStringList
//      QFileSelectorSharedData::preloadedStatics
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QFileSelectorSharedData16preloadedStatics(
    QFileSelectorSharedData *self) {
  return &self->preloadedStatics;
}

//  writes the data member QStringList
//      QFileSelectorSharedData::preloadedStatics
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSelectorSharedData16preloadedStatics(
    QFileSelectorSharedData *self,
    const QList<QString> *value) {
  self->preloadedStatics = *value;
}
