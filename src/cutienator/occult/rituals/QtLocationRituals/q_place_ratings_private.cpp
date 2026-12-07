//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplaceratings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplaceratings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplaceratings.h>
#include <QtLocation/private/qplaceratings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplaceratings.cpp, line 12, as _ZNK20QPlaceRatingsPrivateeqERKS_
inline bool QPlaceRatingsPrivate::operator==(const QPlaceRatingsPrivate &other) const
{
    return average == other.average && maximum == other.maximum && count == other.count;
}

//  from ../qtlocation/src/location/places/qplaceratings.cpp, line 17, as _ZNK20QPlaceRatingsPrivate7isEmptyEv
inline bool QPlaceRatingsPrivate::isEmpty() const
{
    return count == 0 && average == 0 && maximum == 0;
}
//  -----------------------------------------------------------------------

//  bool QPlaceRatingsPrivate::operator==(const QPlaceRatingsPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPlaceRatingsPrivateeqERKS_(
    const QPlaceRatingsPrivate *self,
    const QPlaceRatingsPrivate *other) {
  return self->operator==(*other);
}

//  bool QPlaceRatingsPrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPlaceRatingsPrivate7isEmptyEv(
    const QPlaceRatingsPrivate *self) {
  return self->isEmpty();
}

//  QPlaceRatingsPrivate::~QPlaceRatingsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceRatingsPrivateD1Ev(QPlaceRatingsPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlaceRatingsPrivate::QPlaceRatingsPrivate()
extern "C" Q_DECL_EXPORT
QPlaceRatingsPrivate *ritual_ZN20QPlaceRatingsPrivateC1Ev() {
  return new QPlaceRatingsPrivate();
}

//  QPlaceRatingsPrivate::QPlaceRatingsPrivate(const QPlaceRatingsPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPlaceRatingsPrivate *ritual_ZN20QPlaceRatingsPrivateC1ERKS_(
    const QPlaceRatingsPrivate *other) {
  return new QPlaceRatingsPrivate(*other);
}

//  reads the data member qreal QPlaceRatingsPrivate::average
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPlaceRatingsPrivate7average(QPlaceRatingsPrivate *self) {
  return self->average;
}

//  writes the data member qreal QPlaceRatingsPrivate::average
extern "C" Q_DECL_EXPORT
void ritual_set_20QPlaceRatingsPrivate7average(
    QPlaceRatingsPrivate *self,
    qreal value) {
  self->average = value;
}

//  reads the data member qreal QPlaceRatingsPrivate::maximum
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QPlaceRatingsPrivate7maximum(QPlaceRatingsPrivate *self) {
  return self->maximum;
}

//  writes the data member qreal QPlaceRatingsPrivate::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_20QPlaceRatingsPrivate7maximum(
    QPlaceRatingsPrivate *self,
    qreal value) {
  self->maximum = value;
}

//  reads the data member int QPlaceRatingsPrivate::count
extern "C" Q_DECL_EXPORT
int ritual_get_20QPlaceRatingsPrivate5count(QPlaceRatingsPrivate *self) {
  return self->count;
}

//  writes the data member int QPlaceRatingsPrivate::count
extern "C" Q_DECL_EXPORT
void ritual_set_20QPlaceRatingsPrivate5count(
    QPlaceRatingsPrivate *self,
    int value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceRatingsPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceRatingsPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceRatingsPrivate>());
}
