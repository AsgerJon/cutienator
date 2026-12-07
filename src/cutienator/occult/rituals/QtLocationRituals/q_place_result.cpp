//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplaceresult.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/qplaceresult.h>
#include <QtLocation/qplacesearchresult.h>
#include <QtLocation/qplace.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplaceresult.h>
#include <QtLocation/private/qplaceresult_p.h>
#include <QtCore/qnumeric.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplaceresult.cpp, line 65, as _ZNK12QPlaceResult6d_funcEv
inline const QPlaceResultPrivate *QPlaceResult::d_func() const { return reinterpret_cast<const QPlaceResultPrivate *>(d_ptr.constData()); }
//  -----------------------------------------------------------------------

//  QPlaceResult::QPlaceResult()
extern "C" Q_DECL_EXPORT
QPlaceResult *ritual_ZN12QPlaceResultC1Ev() {
  return new QPlaceResult();
}

#if !(defined(Q_QDOC))
//  QPlaceResult::QPlaceResult(const QPlaceSearchResult &other)
extern "C" Q_DECL_EXPORT
QPlaceResult *ritual_ZN12QPlaceResultC1ERK18QPlaceSearchResult(
    const QPlaceSearchResult *other) {
  return new QPlaceResult(*other);
}
#endif  // !(defined(Q_QDOC))

//  QPlaceResult::~QPlaceResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPlaceResultD1Ev(QPlaceResult *self) {
  delete self;
}

//  qreal QPlaceResult::distance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QPlaceResult8distanceEv(const QPlaceResult *self) {
  return self->distance();
}

//  void QPlaceResult::setDistance(qreal distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPlaceResult11setDistanceEd(
    QPlaceResult *self,
    qreal distance) {
  self->setDistance(distance);
}

//  QPlace QPlaceResult::place() const
extern "C" Q_DECL_EXPORT
QPlace *ritual_ZNK12QPlaceResult5placeEv(const QPlaceResult *self) {
  return new QPlace(self->place());
}

//  void QPlaceResult::setPlace(const QPlace &place)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPlaceResult8setPlaceERK6QPlace(
    QPlaceResult *self,
    const QPlace *place) {
  self->setPlace(*place);
}

//  bool QPlaceResult::isSponsored() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPlaceResult11isSponsoredEv(const QPlaceResult *self) {
  return self->isSponsored();
}

//  void QPlaceResult::setSponsored(bool sponsored)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPlaceResult12setSponsoredEb(
    QPlaceResult *self,
    bool sponsored) {
  self->setSponsored(sponsored);
}

//  const QPlaceResultPrivate *QPlaceResult::d_func() const
extern "C" Q_DECL_EXPORT
const QPlaceResultPrivate *ritual_ZNK12QPlaceResult6d_funcEv(
    const QPlaceResult *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlaceResult::QPlaceResult(const QPlaceResult &other)
extern "C" Q_DECL_EXPORT
QPlaceResult *ritual_ZN12QPlaceResultC1ERKS_(const QPlaceResult *other) {
  return new QPlaceResult(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceResult() {
  return new QMetaType(QMetaType::fromType<QPlaceResult>());
}
