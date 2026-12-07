//  Written by dev_tooling.RitualGenerator from the records of
//  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtXml/qtxmlglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtCore/private/qglobal_p.h>
#include <QtXml/QtXml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtXml/private/qdom_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <qplatformdefs.h>
#include <QtXml/qdom.h>
#include <QtCore/private/qxmlutils_p.h>
#if QT_CONFIG(dom)
#include <QtXml/private/qdom_p.h>
#include <QtXml/private/qdomhelpers_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qbuffer.h>
#include <QtCore/qiodevice.h>
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>
#endif
#include <QtCore/qtextstream.h>
#include <QtCore/qvariant.h>
#include <QtCore/qshareddata.h>
#include <QtCore/qdebug.h>
#include <QtCore/qxmlstream.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <QtCore/private/qstringiterator_p.h>
#include <QtCore/qvarlengtharray.h>
#include <stdio.h>
#include <limits>
#include <memory>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/xml/dom/qdom.cpp, line 325, as _ZN25QDomImplementationPrivate5cloneEv
#if QT_CONFIG(dom)
inline QDomImplementationPrivate* QDomImplementationPrivate::clone()
{
    return new QDomImplementationPrivate;
}
#endif  // QT_CONFIG(dom)
//  -----------------------------------------------------------------------

//  QDomImplementationPrivate::QDomImplementationPrivate()
extern "C" Q_DECL_EXPORT
QDomImplementationPrivate *ritual_ZN25QDomImplementationPrivateC1Ev() {
  return new QDomImplementationPrivate();
}

#if QT_CONFIG(dom)
//  QDomImplementationPrivate *QDomImplementationPrivate::clone()
extern "C" Q_DECL_EXPORT
QDomImplementationPrivate *ritual_ZN25QDomImplementationPrivate5cloneEv(
    QDomImplementationPrivate *self) {
  return self->clone();
}
#endif  // QT_CONFIG(dom)

//  QDomImplementationPrivate::~QDomImplementationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDomImplementationPrivateD1Ev(
    QDomImplementationPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  QDomImplementationPrivate::QDomImplementationPrivate(const
//      QDomImplementationPrivate &other)
extern "C" Q_DECL_EXPORT
QDomImplementationPrivate *ritual_ZN25QDomImplementationPrivateC1ERKS_(
    const QDomImplementationPrivate *other) {
  return new QDomImplementationPrivate(*other);
}

//  reads the data member QAtomicInt QDomImplementationPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QDomImplementationPrivate3ref(
    QDomImplementationPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QDomImplementationPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_25QDomImplementationPrivate3ref(
    QDomImplementationPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomImplementationPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomImplementationPrivate() {
  return new QMetaType(QMetaType::fromType<QDomImplementationPrivate>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
