//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufpropertyordering.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtProtobuf/qprotobufpropertyordering.h>

//  QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::NonConstTag()
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag *ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering11NonConstTagC1Ev() {
  return new QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::~NonConstTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering11NonConstTagD1Ev(
    QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobufPrivate_QProtobufPropertyOrdering_NonConstTag() {
  return new QMetaType(QMetaType::fromType<QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag>());
}
