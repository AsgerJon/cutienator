//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacecontactdetail_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacecontactdetail_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacecontactdetail_p.h>
#include <QtLocation/qplacecontactdetail.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacecontactdetail.cpp, line 12, as _ZNK26QPlaceContactDetailPrivateeqERKS_
inline bool QPlaceContactDetailPrivate::operator== (const QPlaceContactDetailPrivate &other) const
{
    return label == other.label
            && value == other.value;
}
//  -----------------------------------------------------------------------

//  bool QPlaceContactDetailPrivate::operator==(const
//      QPlaceContactDetailPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QPlaceContactDetailPrivateeqERKS_(
    const QPlaceContactDetailPrivate *self,
    const QPlaceContactDetailPrivate *other) {
  return self->operator==(*other);
}

//  QPlaceContactDetailPrivate::~QPlaceContactDetailPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QPlaceContactDetailPrivateD1Ev(
    QPlaceContactDetailPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPlaceContactDetailPrivate::QPlaceContactDetailPrivate()
extern "C" Q_DECL_EXPORT
QPlaceContactDetailPrivate *ritual_ZN26QPlaceContactDetailPrivateC1Ev() {
  return new QPlaceContactDetailPrivate();
}

//  QPlaceContactDetailPrivate::QPlaceContactDetailPrivate(const
//      QPlaceContactDetailPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceContactDetailPrivate *ritual_ZN26QPlaceContactDetailPrivateC1ERKS_(
    const QPlaceContactDetailPrivate *other) {
  return new QPlaceContactDetailPrivate(*other);
}

//  reads the data member QString QPlaceContactDetailPrivate::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QPlaceContactDetailPrivate5label(
    QPlaceContactDetailPrivate *self) {
  return new QString(self->label);
}

//  writes the data member QString QPlaceContactDetailPrivate::label
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceContactDetailPrivate5label(
    QPlaceContactDetailPrivate *self,
    const QString *value) {
  self->label = *value;
}

//  reads the data member QString QPlaceContactDetailPrivate::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QPlaceContactDetailPrivate5value(
    QPlaceContactDetailPrivate *self) {
  return new QString(self->value);
}

//  writes the data member QString QPlaceContactDetailPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceContactDetailPrivate5value(
    QPlaceContactDetailPrivate *self,
    const QString *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceContactDetailPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceContactDetailPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceContactDetailPrivate>());
}
