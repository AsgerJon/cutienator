//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacesupplier_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacesupplier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacesupplier.h>
#include <QtLocation/private/qplacesupplier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacesupplier.cpp, line 12, as _ZNK21QPlaceSupplierPrivateeqERKS_
inline bool QPlaceSupplierPrivate::operator==(const QPlaceSupplierPrivate &other) const
{
    return (
            this->name == other.name
            && this->supplierId == other.supplierId
            && this->url == other.url
            && this->icon == other.icon
    );
}

//  from ../qtlocation/src/location/places/qplacesupplier.cpp, line 22, as _ZNK21QPlaceSupplierPrivate7isEmptyEv
inline bool QPlaceSupplierPrivate::isEmpty() const
{
    return (name.isEmpty()
            && supplierId.isEmpty()
            && url.isEmpty()
            && icon.isEmpty()
            );
}
//  -----------------------------------------------------------------------

//  bool QPlaceSupplierPrivate::operator==(const QPlaceSupplierPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QPlaceSupplierPrivateeqERKS_(
    const QPlaceSupplierPrivate *self,
    const QPlaceSupplierPrivate *other) {
  return self->operator==(*other);
}

//  bool QPlaceSupplierPrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QPlaceSupplierPrivate7isEmptyEv(
    const QPlaceSupplierPrivate *self) {
  return self->isEmpty();
}

//  QPlaceSupplierPrivate::~QPlaceSupplierPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlaceSupplierPrivateD1Ev(QPlaceSupplierPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtLocation/qplaceicon.h>

//  QPlaceSupplierPrivate::QPlaceSupplierPrivate()
extern "C" Q_DECL_EXPORT
QPlaceSupplierPrivate *ritual_ZN21QPlaceSupplierPrivateC1Ev() {
  return new QPlaceSupplierPrivate();
}

//  QPlaceSupplierPrivate::QPlaceSupplierPrivate(const QPlaceSupplierPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPlaceSupplierPrivate *ritual_ZN21QPlaceSupplierPrivateC1ERKS_(
    const QPlaceSupplierPrivate *other) {
  return new QPlaceSupplierPrivate(*other);
}

//  reads the data member QString QPlaceSupplierPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QPlaceSupplierPrivate4name(
    QPlaceSupplierPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QPlaceSupplierPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceSupplierPrivate4name(
    QPlaceSupplierPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QPlaceSupplierPrivate::supplierId
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QPlaceSupplierPrivate10supplierId(
    QPlaceSupplierPrivate *self) {
  return new QString(self->supplierId);
}

//  writes the data member QString QPlaceSupplierPrivate::supplierId
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceSupplierPrivate10supplierId(
    QPlaceSupplierPrivate *self,
    const QString *value) {
  self->supplierId = *value;
}

//  reads the data member QUrl QPlaceSupplierPrivate::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QPlaceSupplierPrivate3url(QPlaceSupplierPrivate *self) {
  return &self->url;
}

//  writes the data member QUrl QPlaceSupplierPrivate::url
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceSupplierPrivate3url(
    QPlaceSupplierPrivate *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QPlaceIcon QPlaceSupplierPrivate::icon
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_get_21QPlaceSupplierPrivate4icon(
    QPlaceSupplierPrivate *self) {
  return &self->icon;
}

//  writes the data member QPlaceIcon QPlaceSupplierPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlaceSupplierPrivate4icon(
    QPlaceSupplierPrivate *self,
    const QPlaceIcon *value) {
  self->icon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceSupplierPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceSupplierPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceSupplierPrivate>());
}
