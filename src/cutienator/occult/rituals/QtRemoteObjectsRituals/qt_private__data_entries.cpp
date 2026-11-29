//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QtPrivate::DataEntries::operator==(const DataEntries &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate11DataEntrieseqERKS0_(
    const QtPrivate::DataEntries *self,
    const QtPrivate::DataEntries *other) {
  return self->operator==(*other);
}

//  bool QtPrivate::DataEntries::operator!=(const DataEntries &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate11DataEntriesneERKS0_(
    const QtPrivate::DataEntries *self,
    const QtPrivate::DataEntries *other) {
  return self->operator!=(*other);
}

//  QtPrivate::DataEntries::~DataEntries()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate11DataEntriesD1Ev(QtPrivate::DataEntries *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QtPrivate::DataEntries::DataEntries()
extern "C" Q_DECL_EXPORT
QtPrivate::DataEntries *ritual_ZN9QtPrivate11DataEntriesC1Ev() {
  return new QtPrivate::DataEntries();
}

//  QtPrivate::DataEntries::DataEntries(const QtPrivate::DataEntries &other)
extern "C" Q_DECL_EXPORT
QtPrivate::DataEntries *ritual_ZN9QtPrivate11DataEntriesC1ERKS0_(
    const QtPrivate::DataEntries *other) {
  return new QtPrivate::DataEntries(*other);
}

//  reads the data member QList<IndexValuePair> QtPrivate::DataEntries::data
extern "C" Q_DECL_EXPORT
QList<QtPrivate::IndexValuePair> *ritual_get_9QtPrivate11DataEntries4data(
    QtPrivate::DataEntries *self) {
  return &self->data;
}

//  writes the data member QList<IndexValuePair> QtPrivate::DataEntries::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate11DataEntries4data(
    QtPrivate::DataEntries *self,
    const QList<QtPrivate::IndexValuePair> *value) {
  self->data = *value;
}
