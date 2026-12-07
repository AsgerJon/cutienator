//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtextstream_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtextstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtextstream.h>
#include <QtCore/private/qtextstream_p.h>
#include <QtCore/qbuffer.h>
#include <QtCore/qfile.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/private/qdebug_p.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/private/qtools_p.h>
#include <locale.h>
#include <QtCore/private/qlocale_p.h>
#include <QtCore/private/qstringconverter_p.h>
#include <stdlib.h>
#include <limits.h>
#include <new>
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

//  from src/corelib/serialization/qtextstream.cpp, line 281, as _ZN18QTextStreamPrivate6Params5resetEv
inline void QTextStreamPrivate::Params::reset()
{
    realNumberPrecision = 6;
    integerBase = 0;
    fieldWidth = 0;
    padChar = u' ';
    fieldAlignment = QTextStream::AlignRight;
    realNumberNotation = QTextStream::SmartNotation;
    numberFlags = { };
}
//  -----------------------------------------------------------------------

//  void QTextStreamPrivate::Params::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextStreamPrivate6Params5resetEv(
    QTextStreamPrivate::Params *self) {
  self->reset();
}

//  QTextStreamPrivate::Params::~Params()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextStreamPrivate6ParamsD1Ev(
    QTextStreamPrivate::Params *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qchar.h>

//  QTextStreamPrivate::Params::Params()
extern "C" Q_DECL_EXPORT
QTextStreamPrivate::Params *ritual_ZN18QTextStreamPrivate6ParamsC1Ev() {
  return new QTextStreamPrivate::Params();
}

//  QTextStreamPrivate::Params::Params(const QTextStreamPrivate::Params
//      &other)
extern "C" Q_DECL_EXPORT
QTextStreamPrivate::Params *ritual_ZN18QTextStreamPrivate6ParamsC1ERKS0_(
    const QTextStreamPrivate::Params *other) {
  return new QTextStreamPrivate::Params(*other);
}

//  reads the data member int QTextStreamPrivate::Params::realNumberPrecision
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextStreamPrivate6Params19realNumberPrecision(
    QTextStreamPrivate::Params *self) {
  return self->realNumberPrecision;
}

//  writes the data member int
//      QTextStreamPrivate::Params::realNumberPrecision
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params19realNumberPrecision(
    QTextStreamPrivate::Params *self,
    int value) {
  self->realNumberPrecision = value;
}

//  reads the data member int QTextStreamPrivate::Params::integerBase
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextStreamPrivate6Params11integerBase(
    QTextStreamPrivate::Params *self) {
  return self->integerBase;
}

//  writes the data member int QTextStreamPrivate::Params::integerBase
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params11integerBase(
    QTextStreamPrivate::Params *self,
    int value) {
  self->integerBase = value;
}

//  reads the data member int QTextStreamPrivate::Params::fieldWidth
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextStreamPrivate6Params10fieldWidth(
    QTextStreamPrivate::Params *self) {
  return self->fieldWidth;
}

//  writes the data member int QTextStreamPrivate::Params::fieldWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params10fieldWidth(
    QTextStreamPrivate::Params *self,
    int value) {
  self->fieldWidth = value;
}

//  reads the data member QChar QTextStreamPrivate::Params::padChar
extern "C" Q_DECL_EXPORT
QChar *ritual_get_18QTextStreamPrivate6Params7padChar(
    QTextStreamPrivate::Params *self) {
  return &self->padChar;
}

//  writes the data member QChar QTextStreamPrivate::Params::padChar
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params7padChar(
    QTextStreamPrivate::Params *self,
    const QChar *value) {
  self->padChar = *value;
}

//  reads the data member QTextStream::FieldAlignment
//      QTextStreamPrivate::Params::fieldAlignment
extern "C" Q_DECL_EXPORT
QTextStream::FieldAlignment ritual_get_18QTextStreamPrivate6Params14fieldAlignment(
    QTextStreamPrivate::Params *self) {
  return self->fieldAlignment;
}

//  writes the data member QTextStream::FieldAlignment
//      QTextStreamPrivate::Params::fieldAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params14fieldAlignment(
    QTextStreamPrivate::Params *self,
    QTextStream::FieldAlignment value) {
  self->fieldAlignment = value;
}

//  reads the data member QTextStream::RealNumberNotation
//      QTextStreamPrivate::Params::realNumberNotation
extern "C" Q_DECL_EXPORT
QTextStream::RealNumberNotation ritual_get_18QTextStreamPrivate6Params18realNumberNotation(
    QTextStreamPrivate::Params *self) {
  return self->realNumberNotation;
}

//  writes the data member QTextStream::RealNumberNotation
//      QTextStreamPrivate::Params::realNumberNotation
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params18realNumberNotation(
    QTextStreamPrivate::Params *self,
    QTextStream::RealNumberNotation value) {
  self->realNumberNotation = value;
}

//  reads the data member QTextStream::NumberFlags
//      QTextStreamPrivate::Params::numberFlags
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextStreamPrivate6Params11numberFlags(
    QTextStreamPrivate::Params *self) {
  return static_cast<int>(self->numberFlags.toInt());
}

//  writes the data member QTextStream::NumberFlags
//      QTextStreamPrivate::Params::numberFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextStreamPrivate6Params11numberFlags(
    QTextStreamPrivate::Params *self,
    int value) {
  self->numberFlags = QFlags<QTextStream::NumberFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextStreamPrivate::Params, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextStreamPrivate_Params() {
  return new QMetaType(QMetaType::fromType<QTextStreamPrivate::Params>());
}
