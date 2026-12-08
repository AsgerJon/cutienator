//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplaceattribute_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplaceattribute_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplaceattribute_p.h>
#include <QtLocation/qplaceattribute.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplaceattribute.cpp, line 12, as _ZNK22QPlaceAttributePrivateeqERKS_
inline bool QPlaceAttributePrivate::operator== (const QPlaceAttributePrivate &other) const
{
    return label == other.label
            && text == other.text;
}

//  from ../qtlocation/src/location/places/qplaceattribute.cpp, line 18, as _ZNK22QPlaceAttributePrivate7isEmptyEv
inline bool QPlaceAttributePrivate::isEmpty() const
{
    return  label.isEmpty()
            && text.isEmpty();
}
//  -----------------------------------------------------------------------

//  bool QPlaceAttributePrivate::operator==(const QPlaceAttributePrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPlaceAttributePrivateeqERKS_(
    const QPlaceAttributePrivate *self,
    const QPlaceAttributePrivate *other) {
  return self->operator==(*other);
}

//  bool QPlaceAttributePrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPlaceAttributePrivate7isEmptyEv(
    const QPlaceAttributePrivate *self) {
  return self->isEmpty();
}

//  QPlaceAttributePrivate::~QPlaceAttributePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlaceAttributePrivateD1Ev(QPlaceAttributePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPlaceAttributePrivate::QPlaceAttributePrivate()
extern "C" Q_DECL_EXPORT
QPlaceAttributePrivate *ritual_ZN22QPlaceAttributePrivateC1Ev() {
  return new QPlaceAttributePrivate();
}

//  QPlaceAttributePrivate::QPlaceAttributePrivate(const
//      QPlaceAttributePrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceAttributePrivate *ritual_ZN22QPlaceAttributePrivateC1ERKS_(
    const QPlaceAttributePrivate *other) {
  return new QPlaceAttributePrivate(*other);
}

//  reads the data member QString QPlaceAttributePrivate::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QPlaceAttributePrivate5label(
    QPlaceAttributePrivate *self) {
  return new QString(self->label);
}

//  writes the data member QString QPlaceAttributePrivate::label
extern "C" Q_DECL_EXPORT
void ritual_set_22QPlaceAttributePrivate5label(
    QPlaceAttributePrivate *self,
    const QString *value) {
  self->label = *value;
}

//  reads the data member QString QPlaceAttributePrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QPlaceAttributePrivate4text(
    QPlaceAttributePrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QPlaceAttributePrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_22QPlaceAttributePrivate4text(
    QPlaceAttributePrivate *self,
    const QString *value) {
  self->text = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceAttributePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceAttributePrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceAttributePrivate>());
}
