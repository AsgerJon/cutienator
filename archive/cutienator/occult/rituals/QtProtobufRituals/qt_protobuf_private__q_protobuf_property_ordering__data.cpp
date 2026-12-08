//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufpropertyordering.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtProtobuf/qprotobufpropertyordering.h>

//  QtProtobufPrivate::QProtobufPropertyOrdering::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4DataD1Ev(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data()
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufPropertyOrdering::Data *ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4DataC1Ev() {
  return new QtProtobufPrivate::QProtobufPropertyOrdering::Data();
}

//  QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data(const
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data &other)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufPropertyOrdering::Data *ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4DataC1ERKS1_(
    const QtProtobufPrivate::QProtobufPropertyOrdering::Data *other) {
  return new QtProtobufPrivate::QProtobufPropertyOrdering::Data(*other);
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data7version(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->version;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data7version(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->version = value;
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data9numFields(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->numFields;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data9numFields(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->numFields = value;
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fieldNumberOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data17fieldNumberOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->fieldNumberOffset;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fieldNumberOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data17fieldNumberOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->fieldNumberOffset = value;
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::propertyIndexOffs
//      et
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19propertyIndexOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->propertyIndexOffset;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::propertyIndexOffs
//      et
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19propertyIndexOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->propertyIndexOffset = value;
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data11flagsOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->flagsOffset;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data11flagsOffset(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->flagsOffset = value;
}

//  reads the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fullPackageNameSi
//      ze
extern "C" Q_DECL_EXPORT
uint ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19fullPackageNameSize(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self) {
  return self->fullPackageNameSize;
}

//  writes the data member uint
//      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fullPackageNameSi
//      ze
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19fullPackageNameSize(
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *self,
    uint value) {
  self->fullPackageNameSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtProtobufPrivate::QProtobufPropertyOrdering::Data, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobufPrivate_QProtobufPropertyOrdering_Data() {
  return new QMetaType(QMetaType::fromType<QtProtobufPrivate::QProtobufPropertyOrdering::Data>());
}
