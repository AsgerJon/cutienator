//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacecontentrequest_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacecontentrequest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacecontentrequest_p.h>
#include <QtLocation/qplacecontentrequest.h>
#include <QtPositioning/qgeocoordinate.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacecontentrequest.cpp, line 13, as _ZNK27QPlaceContentRequestPrivateeqERKS_
inline bool QPlaceContentRequestPrivate::operator==(const QPlaceContentRequestPrivate &other) const
{
    return contentType == other.contentType
            && limit == other.limit;
}

//  from ../qtlocation/src/location/places/qplacecontentrequest.cpp, line 19, as _ZN27QPlaceContentRequestPrivate5clearEv
inline void QPlaceContentRequestPrivate::clear()
{
    contentType = QPlaceContent::NoType;
    limit = -1;
}
//  -----------------------------------------------------------------------

//  bool QPlaceContentRequestPrivate::operator==(const
//      QPlaceContentRequestPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QPlaceContentRequestPrivateeqERKS_(
    const QPlaceContentRequestPrivate *self,
    const QPlaceContentRequestPrivate *other) {
  return self->operator==(*other);
}

//  void QPlaceContentRequestPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QPlaceContentRequestPrivate5clearEv(
    QPlaceContentRequestPrivate *self) {
  self->clear();
}

//  QPlaceContentRequestPrivate::~QPlaceContentRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QPlaceContentRequestPrivateD1Ev(
    QPlaceContentRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QPlaceContentRequestPrivate::QPlaceContentRequestPrivate()
extern "C" Q_DECL_EXPORT
QPlaceContentRequestPrivate *ritual_ZN27QPlaceContentRequestPrivateC1Ev() {
  return new QPlaceContentRequestPrivate();
}

//  QPlaceContentRequestPrivate::QPlaceContentRequestPrivate(const
//      QPlaceContentRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceContentRequestPrivate *ritual_ZN27QPlaceContentRequestPrivateC1ERKS_(
    const QPlaceContentRequestPrivate *other) {
  return new QPlaceContentRequestPrivate(*other);
}

//  reads the data member QPlaceContent::Type
//      QPlaceContentRequestPrivate::contentType
extern "C" Q_DECL_EXPORT
QPlaceContent::Type ritual_get_27QPlaceContentRequestPrivate11contentType(
    QPlaceContentRequestPrivate *self) {
  return self->contentType;
}

//  writes the data member QPlaceContent::Type
//      QPlaceContentRequestPrivate::contentType
extern "C" Q_DECL_EXPORT
void ritual_set_27QPlaceContentRequestPrivate11contentType(
    QPlaceContentRequestPrivate *self,
    QPlaceContent::Type value) {
  self->contentType = value;
}

//  reads the data member QString QPlaceContentRequestPrivate::placeId
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QPlaceContentRequestPrivate7placeId(
    QPlaceContentRequestPrivate *self) {
  return new QString(self->placeId);
}

//  writes the data member QString QPlaceContentRequestPrivate::placeId
extern "C" Q_DECL_EXPORT
void ritual_set_27QPlaceContentRequestPrivate7placeId(
    QPlaceContentRequestPrivate *self,
    const QString *value) {
  self->placeId = *value;
}

//  reads the data member QVariant
//      QPlaceContentRequestPrivate::contentContext
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_27QPlaceContentRequestPrivate14contentContext(
    QPlaceContentRequestPrivate *self) {
  return &self->contentContext;
}

//  writes the data member QVariant
//      QPlaceContentRequestPrivate::contentContext
extern "C" Q_DECL_EXPORT
void ritual_set_27QPlaceContentRequestPrivate14contentContext(
    QPlaceContentRequestPrivate *self,
    const QVariant *value) {
  self->contentContext = *value;
}

//  reads the data member int QPlaceContentRequestPrivate::limit
extern "C" Q_DECL_EXPORT
int ritual_get_27QPlaceContentRequestPrivate5limit(
    QPlaceContentRequestPrivate *self) {
  return self->limit;
}

//  writes the data member int QPlaceContentRequestPrivate::limit
extern "C" Q_DECL_EXPORT
void ritual_set_27QPlaceContentRequestPrivate5limit(
    QPlaceContentRequestPrivate *self,
    int value) {
  self->limit = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceContentRequestPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceContentRequestPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceContentRequestPrivate>());
}
