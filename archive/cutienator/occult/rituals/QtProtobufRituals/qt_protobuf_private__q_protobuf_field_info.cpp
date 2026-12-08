//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufpropertyordering.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtProtobuf/qprotobufpropertyordering.h>
#include <QtCore/QUtf8StringView>

//  QtProtobufPrivate::QProtobufFieldInfo::QProtobufFieldInfo(QProtobufProper
//      tyOrdering ord, int ind)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufFieldInfo *ritual_ZN17QtProtobufPrivate18QProtobufFieldInfoC1ENS_25QProtobufPropertyOrderingEi(
    const QtProtobufPrivate::QProtobufPropertyOrdering *ord,
    int ind) {
  return new QtProtobufPrivate::QProtobufFieldInfo(*ord, ind);
}

//  QUtf8StringView QtProtobufPrivate::QProtobufFieldInfo::jsonName() const
extern "C" Q_DECL_EXPORT
QUtf8StringView *ritual_ZNK17QtProtobufPrivate18QProtobufFieldInfo8jsonNameEv(
    const QtProtobufPrivate::QProtobufFieldInfo *self) {
  return new QUtf8StringView(self->jsonName());
}

//  int QtProtobufPrivate::QProtobufFieldInfo::fieldNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QtProtobufPrivate18QProtobufFieldInfo11fieldNumberEv(
    const QtProtobufPrivate::QProtobufFieldInfo *self) {
  return self->fieldNumber();
}

//  int QtProtobufPrivate::QProtobufFieldInfo::propertyIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QtProtobufPrivate18QProtobufFieldInfo13propertyIndexEv(
    const QtProtobufPrivate::QProtobufFieldInfo *self) {
  return self->propertyIndex();
}

//  FieldFlags QtProtobufPrivate::QProtobufFieldInfo::fieldFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QtProtobufPrivate18QProtobufFieldInfo10fieldFlagsEv(
    const QtProtobufPrivate::QProtobufFieldInfo *self) {
  return static_cast<int>(self->fieldFlags().toInt());
}

//  QtProtobufPrivate::QProtobufFieldInfo::~QProtobufFieldInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate18QProtobufFieldInfoD1Ev(
    QtProtobufPrivate::QProtobufFieldInfo *self) {
  delete self;
}

//  a QUtf8StringView a ritual of QtProtobufPrivate::QProtobufFieldInfo gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtProtobufPrivate_QProtobufFieldInfo__QUtf8StringView(
    QUtf8StringView *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtProtobufPrivate::QProtobufFieldInfo::QProtobufFieldInfo(const
//      QtProtobufPrivate::QProtobufFieldInfo &other)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufFieldInfo *ritual_ZN17QtProtobufPrivate18QProtobufFieldInfoC1ERKS0_(
    const QtProtobufPrivate::QProtobufFieldInfo *other) {
  return new QtProtobufPrivate::QProtobufFieldInfo(*other);
}

//  reads the data member const QProtobufPropertyOrdering
//      QtProtobufPrivate::QProtobufFieldInfo::ordering
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufPropertyOrdering *ritual_get_17QtProtobufPrivate18QProtobufFieldInfo8ordering(
    QtProtobufPrivate::QProtobufFieldInfo *self) {
  return new QtProtobufPrivate::QProtobufPropertyOrdering(self->ordering);
}

//  reads the data member const int
//      QtProtobufPrivate::QProtobufFieldInfo::index
extern "C" Q_DECL_EXPORT
int ritual_get_17QtProtobufPrivate18QProtobufFieldInfo5index(
    QtProtobufPrivate::QProtobufFieldInfo *self) {
  return self->index;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtProtobufPrivate::QProtobufFieldInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobufPrivate_QProtobufFieldInfo() {
  return new QMetaType(QMetaType::fromType<QtProtobufPrivate::QProtobufFieldInfo>());
}
