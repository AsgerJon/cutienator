//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplaceicon_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplaceicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplaceicon.h>
#include <QtLocation/private/qplaceicon_p.h>
#include <QtLocation/qplacemanager.h>
#include <QtLocation/qplacemanagerengine.h>
#include <QtCore/QVariant>
#include <QtQml/QJSValue>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplaceicon.cpp, line 17, as _ZNK17QPlaceIconPrivateeqERKS_
inline bool QPlaceIconPrivate::operator == (const QPlaceIconPrivate &other) const
{
    return manager == other.manager
            && parameters == other.parameters;
}
//  -----------------------------------------------------------------------

//  bool QPlaceIconPrivate::operator==(const QPlaceIconPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QPlaceIconPrivateeqERKS_(
    const QPlaceIconPrivate *self,
    const QPlaceIconPrivate *other) {
  return self->operator==(*other);
}

//  QPlaceIconPrivate::~QPlaceIconPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPlaceIconPrivateD1Ev(QPlaceIconPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QPlaceIconPrivate::QPlaceIconPrivate()
extern "C" Q_DECL_EXPORT
QPlaceIconPrivate *ritual_ZN17QPlaceIconPrivateC1Ev() {
  return new QPlaceIconPrivate();
}

//  QPlaceIconPrivate::QPlaceIconPrivate(const QPlaceIconPrivate &other)
extern "C" Q_DECL_EXPORT
QPlaceIconPrivate *ritual_ZN17QPlaceIconPrivateC1ERKS_(
    const QPlaceIconPrivate *other) {
  return new QPlaceIconPrivate(*other);
}

//  reads the data member QPlaceManager * QPlaceIconPrivate::manager
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_get_17QPlaceIconPrivate7manager(
    QPlaceIconPrivate *self) {
  return self->manager;
}

//  writes the data member QPlaceManager * QPlaceIconPrivate::manager
extern "C" Q_DECL_EXPORT
void ritual_set_17QPlaceIconPrivate7manager(
    QPlaceIconPrivate *self,
    QPlaceManager *value) {
  self->manager = value;
}

//  reads the data member QVariantMap QPlaceIconPrivate::parameters
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_17QPlaceIconPrivate10parameters(
    QPlaceIconPrivate *self) {
  return &self->parameters;
}

//  writes the data member QVariantMap QPlaceIconPrivate::parameters
extern "C" Q_DECL_EXPORT
void ritual_set_17QPlaceIconPrivate10parameters(
    QPlaceIconPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->parameters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceIconPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceIconPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceIconPrivate>());
}
