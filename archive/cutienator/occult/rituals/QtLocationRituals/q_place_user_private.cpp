//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplaceuser_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplaceuser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplaceuser.h>
#include <QtLocation/private/qplaceuser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplaceuser.cpp, line 12, as _ZNK17QPlaceUserPrivateeqERKS_
inline bool QPlaceUserPrivate::operator==(const QPlaceUserPrivate &other) const
{
    return userId == other.userId && name == other.name;
}
//  -----------------------------------------------------------------------

//  bool QPlaceUserPrivate::operator==(const QPlaceUserPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QPlaceUserPrivateeqERKS_(
    const QPlaceUserPrivate *self,
    const QPlaceUserPrivate *other) {
  return self->operator==(*other);
}

//  QPlaceUserPrivate::~QPlaceUserPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPlaceUserPrivateD1Ev(QPlaceUserPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPlaceUserPrivate::QPlaceUserPrivate()
extern "C" Q_DECL_EXPORT
QPlaceUserPrivate *ritual_ZN17QPlaceUserPrivateC1Ev() {
  return new QPlaceUserPrivate();
}

//  QPlaceUserPrivate::QPlaceUserPrivate(const QPlaceUserPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceUserPrivate *ritual_ZN17QPlaceUserPrivateC1ERKS_(
    const QPlaceUserPrivate *other) {
  return new QPlaceUserPrivate(*other);
}

//  reads the data member QString QPlaceUserPrivate::userId
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPlaceUserPrivate6userId(QPlaceUserPrivate *self) {
  return new QString(self->userId);
}

//  writes the data member QString QPlaceUserPrivate::userId
extern "C" Q_DECL_EXPORT
void ritual_set_17QPlaceUserPrivate6userId(
    QPlaceUserPrivate *self,
    const QString *value) {
  self->userId = *value;
}

//  reads the data member QString QPlaceUserPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPlaceUserPrivate4name(QPlaceUserPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QPlaceUserPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_17QPlaceUserPrivate4name(
    QPlaceUserPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceUserPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceUserPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceUserPrivate>());
}
