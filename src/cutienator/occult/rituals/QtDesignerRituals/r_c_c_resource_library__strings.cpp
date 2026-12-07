//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/rcc_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/rcc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/rcc_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qdiriterator.h>
#include <QtCore/qfile.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qlocale.h>
#include <QtCore/qstack.h>
#include <QtCore/qxmlstream.h>
#include <algorithm>
#if QT_CONFIG(zstd)
#  include <zstd.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 424, as _ZN18RCCResourceLibrary7StringsC1Ev
inline RCCResourceLibrary::Strings::Strings() :
   TAG_RCC("RCC"_L1),
   TAG_RESOURCE("qresource"_L1),
   TAG_FILE("file"_L1),
   ATTRIBUTE_LANG("lang"_L1),
   ATTRIBUTE_PREFIX("prefix"_L1),
   ATTRIBUTE_ALIAS("alias"_L1),
   ATTRIBUTE_EMPTY("empty"_L1),
   ATTRIBUTE_THRESHOLD("threshold"_L1),
   ATTRIBUTE_COMPRESS("compress"_L1),
   ATTRIBUTE_COMPRESSALGO(QStringLiteral("compression-algorithm"))
{
}
//  -----------------------------------------------------------------------

//  RCCResourceLibrary::Strings::Strings()
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Strings *ritual_ZN18RCCResourceLibrary7StringsC1Ev() {
  return new RCCResourceLibrary::Strings();
}

//  reads the data member const QString RCCResourceLibrary::Strings::TAG_RCC
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings7TAG_RCC(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->TAG_RCC);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::TAG_RESOURCE
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings12TAG_RESOURCE(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->TAG_RESOURCE);
}

//  reads the data member const QString RCCResourceLibrary::Strings::TAG_FILE
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings8TAG_FILE(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->TAG_FILE);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_LANG
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings14ATTRIBUTE_LANG(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_LANG);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_PREFIX
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings16ATTRIBUTE_PREFIX(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_PREFIX);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_ALIAS
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings15ATTRIBUTE_ALIAS(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_ALIAS);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_EMPTY
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings15ATTRIBUTE_EMPTY(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_EMPTY);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_THRESHOLD
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings19ATTRIBUTE_THRESHOLD(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_THRESHOLD);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESS
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings18ATTRIBUTE_COMPRESS(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_COMPRESS);
}

//  reads the data member const QString
//      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESSALGO
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary7Strings22ATTRIBUTE_COMPRESSALGO(
    RCCResourceLibrary::Strings *self) {
  return new QString(self->ATTRIBUTE_COMPRESSALGO);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  RCCResourceLibrary::Strings::~Strings()
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary7StringsD1Ev(
    RCCResourceLibrary::Strings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RCCResourceLibrary::Strings, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RCCResourceLibrary_Strings() {
  return new QMetaType(QMetaType::fromType<RCCResourceLibrary::Strings>());
}
