//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::MetaAndDataEntries::~MetaAndDataEntries()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate18MetaAndDataEntriesD1Ev(
    QtPrivate::MetaAndDataEntries *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QtPrivate::MetaAndDataEntries::MetaAndDataEntries()
extern "C" Q_DECL_EXPORT
QtPrivate::MetaAndDataEntries *ritual_ZN9QtPrivate18MetaAndDataEntriesC1Ev() {
  return new QtPrivate::MetaAndDataEntries();
}

//  QtPrivate::MetaAndDataEntries::MetaAndDataEntries(const
//      QtPrivate::MetaAndDataEntries &other)
extern "C" Q_DECL_EXPORT
QtPrivate::MetaAndDataEntries *ritual_ZN9QtPrivate18MetaAndDataEntriesC1ERKS0_(
    const QtPrivate::MetaAndDataEntries *other) {
  return new QtPrivate::MetaAndDataEntries(*other);
}

//  reads the data member QList<int> QtPrivate::MetaAndDataEntries::roles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9QtPrivate18MetaAndDataEntries5roles(
    QtPrivate::MetaAndDataEntries *self) {
  return &self->roles;
}

//  writes the data member QList<int> QtPrivate::MetaAndDataEntries::roles
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18MetaAndDataEntries5roles(
    QtPrivate::MetaAndDataEntries *self,
    const QList<int> *value) {
  self->roles = *value;
}

//  reads the data member QSize QtPrivate::MetaAndDataEntries::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_9QtPrivate18MetaAndDataEntries4size(
    QtPrivate::MetaAndDataEntries *self) {
  return &self->size;
}

//  writes the data member QSize QtPrivate::MetaAndDataEntries::size
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18MetaAndDataEntries4size(
    QtPrivate::MetaAndDataEntries *self,
    const QSize *value) {
  self->size = *value;
}
