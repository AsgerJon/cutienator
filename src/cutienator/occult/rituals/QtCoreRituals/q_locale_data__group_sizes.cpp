//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QLocaleData::GroupSizes::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLocaleData10GroupSizes7isValidEv(
    const QLocaleData::GroupSizes *self) {
  return self->isValid();
}

//  QLocaleData::GroupSizes::~GroupSizes()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData10GroupSizesD1Ev(QLocaleData::GroupSizes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleData::GroupSizes::GroupSizes()
extern "C" Q_DECL_EXPORT
QLocaleData::GroupSizes *ritual_ZN11QLocaleData10GroupSizesC1Ev() {
  return new QLocaleData::GroupSizes();
}

//  QLocaleData::GroupSizes::GroupSizes(const QLocaleData::GroupSizes &other)
extern "C" Q_DECL_EXPORT
QLocaleData::GroupSizes *ritual_ZN11QLocaleData10GroupSizesC1ERKS0_(
    const QLocaleData::GroupSizes *other) {
  return new QLocaleData::GroupSizes(*other);
}

//  reads the data member int QLocaleData::GroupSizes::first
extern "C" Q_DECL_EXPORT
int ritual_get_11QLocaleData10GroupSizes5first(
    QLocaleData::GroupSizes *self) {
  return self->first;
}

//  writes the data member int QLocaleData::GroupSizes::first
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData10GroupSizes5first(
    QLocaleData::GroupSizes *self,
    int value) {
  self->first = value;
}

//  reads the data member int QLocaleData::GroupSizes::higher
extern "C" Q_DECL_EXPORT
int ritual_get_11QLocaleData10GroupSizes6higher(
    QLocaleData::GroupSizes *self) {
  return self->higher;
}

//  writes the data member int QLocaleData::GroupSizes::higher
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData10GroupSizes6higher(
    QLocaleData::GroupSizes *self,
    int value) {
  self->higher = value;
}

//  reads the data member int QLocaleData::GroupSizes::least
extern "C" Q_DECL_EXPORT
int ritual_get_11QLocaleData10GroupSizes5least(
    QLocaleData::GroupSizes *self) {
  return self->least;
}

//  writes the data member int QLocaleData::GroupSizes::least
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData10GroupSizes5least(
    QLocaleData::GroupSizes *self,
    int value) {
  self->least = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData::GroupSizes, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData_GroupSizes() {
  return new QMetaType(QMetaType::fromType<QLocaleData::GroupSizes>());
}
