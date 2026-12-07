//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/quniquehandle_types_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/quniquehandle_types_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Type QtUniqueHandleTraits::FileDescriptorHandleTraits::invalidValue()
extern "C" Q_DECL_EXPORT
QtUniqueHandleTraits::FileDescriptorHandleTraits::Type ritual_ZN20QtUniqueHandleTraits26FileDescriptorHandleTraits12invalidValueEv() {
  return QtUniqueHandleTraits::FileDescriptorHandleTraits::invalidValue();
}

//  bool QtUniqueHandleTraits::FileDescriptorHandleTraits::close(Type handle)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QtUniqueHandleTraits26FileDescriptorHandleTraits5closeEi(
    QtUniqueHandleTraits::FileDescriptorHandleTraits::Type handle) {
  return QtUniqueHandleTraits::FileDescriptorHandleTraits::close(handle);
}

//  QtUniqueHandleTraits::FileDescriptorHandleTraits::~FileDescriptorHandleTr
//      aits()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QtUniqueHandleTraits26FileDescriptorHandleTraitsD1Ev(
    QtUniqueHandleTraits::FileDescriptorHandleTraits *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtUniqueHandleTraits::FileDescriptorHandleTraits::FileDescriptorHandleTra
//      its()
extern "C" Q_DECL_EXPORT
QtUniqueHandleTraits::FileDescriptorHandleTraits *ritual_ZN20QtUniqueHandleTraits26FileDescriptorHandleTraitsC1Ev() {
  return new QtUniqueHandleTraits::FileDescriptorHandleTraits();
}

//  QtUniqueHandleTraits::FileDescriptorHandleTraits::FileDescriptorHandleTra
//      its(const QtUniqueHandleTraits::FileDescriptorHandleTraits &other)
extern "C" Q_DECL_EXPORT
QtUniqueHandleTraits::FileDescriptorHandleTraits *ritual_ZN20QtUniqueHandleTraits26FileDescriptorHandleTraitsC1ERKS0_(
    const QtUniqueHandleTraits::FileDescriptorHandleTraits *other) {
  return new QtUniqueHandleTraits::FileDescriptorHandleTraits(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtUniqueHandleTraits::FileDescriptorHandleTraits, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtUniqueHandleTraits_FileDescriptorHandleTraits() {
  return new QMetaType(QMetaType::fromType<QtUniqueHandleTraits::FileDescriptorHandleTraits>());
}
