//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacecategory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qplacecategory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacecategory.h>
#include <QtLocation/private/qplacecategory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacecategory.cpp, line 13, as _ZNK21QPlaceCategoryPrivate7isEmptyEv
inline bool QPlaceCategoryPrivate::isEmpty() const
{
    return  categoryId.isEmpty()
            && name.isEmpty()
            && icon.isEmpty()
            && QLocation::UnspecifiedVisibility == visibility;
}
//  -----------------------------------------------------------------------

//  bool QPlaceCategoryPrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QPlaceCategoryPrivate7isEmptyEv(
    const QPlaceCategoryPrivate *self) {
  return self->isEmpty();
}

//  QPlaceCategoryPrivate::~QPlaceCategoryPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlaceCategoryPrivateD1Ev(QPlaceCategoryPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtLocation/qplaceicon.h>

//  QPlaceCategoryPrivate::QPlaceCategoryPrivate()
extern "C" Q_DECL_EXPORT
QPlaceCategoryPrivate *ritual_ZN21QPlaceCategoryPrivateC1Ev() {
  return new QPlaceCategoryPrivate();
}

//  QPlaceCategoryPrivate::QPlaceCategoryPrivate(const QPlaceCategoryPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPlaceCategoryPrivate *ritual_ZN21QPlaceCategoryPrivateC1ERKS_(
    const QPlaceCategoryPrivate *other) {
  return new QPlaceCategoryPrivate(*other);
}

//  reads the data member QString QPlaceCategoryPrivate::categoryId
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QPlaceCategoryPrivate10categoryId(
    QPlaceCategoryPrivate *self) {
  return new QString(self->categoryId);
}

//  writes the data member QString QPlaceCategoryPrivate::categoryId
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceCategoryPrivate10categoryId(
    QPlaceCategoryPrivate *self,
    const QString *value) {
  self->categoryId = *value;
}

//  reads the data member QString QPlaceCategoryPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QPlaceCategoryPrivate4name(
    QPlaceCategoryPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QPlaceCategoryPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceCategoryPrivate4name(
    QPlaceCategoryPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QLocation::Visibility
//      QPlaceCategoryPrivate::visibility
extern "C" Q_DECL_EXPORT
QLocation::Visibility ritual_get_21QPlaceCategoryPrivate10visibility(
    QPlaceCategoryPrivate *self) {
  return self->visibility;
}

//  writes the data member QLocation::Visibility
//      QPlaceCategoryPrivate::visibility
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceCategoryPrivate10visibility(
    QPlaceCategoryPrivate *self,
    QLocation::Visibility value) {
  self->visibility = value;
}

//  reads the data member QPlaceIcon QPlaceCategoryPrivate::icon
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_get_21QPlaceCategoryPrivate4icon(
    QPlaceCategoryPrivate *self) {
  return &self->icon;
}

//  writes the data member QPlaceIcon QPlaceCategoryPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceCategoryPrivate4icon(
    QPlaceCategoryPrivate *self,
    const QPlaceIcon *value) {
  self->icon = *value;
}
