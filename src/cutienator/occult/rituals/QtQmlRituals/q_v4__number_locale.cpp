//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4numberobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4numberobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4numberobject_p.h>
#include <QtQml/private/qv4runtime_p.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qmath.h>
#include <QtCore/QDebug>
#include <cassert>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4numberobject.cpp, line 28, as _ZN3QV412NumberLocaleC1Ev
namespace QV4 {
inline NumberLocale::NumberLocale() : QLocale(QLocale::C),
    // -128 means shortest string that can accurately represent the number.
    defaultDoublePrecision(0xffffff80)
{
    setNumberOptions(QLocale::OmitGroupSeparator |
                     QLocale::OmitLeadingZeroInExponent |
                     QLocale::IncludeTrailingZeroesAfterDot);
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::NumberLocale::NumberLocale()
extern "C" Q_DECL_EXPORT
QV4::NumberLocale *ritual_ZN3QV412NumberLocaleC1Ev() {
  return new QV4::NumberLocale();
}

//  QV4::NumberLocale::~NumberLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412NumberLocaleD1Ev(QV4::NumberLocale *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::NumberLocale::NumberLocale(const QV4::NumberLocale &other)
extern "C" Q_DECL_EXPORT
QV4::NumberLocale *ritual_ZN3QV412NumberLocaleC1ERKS0_(
    const QV4::NumberLocale *other) {
  return new QV4::NumberLocale(*other);
}

//  reads the data member const int QV4::NumberLocale::defaultDoublePrecision
extern "C" Q_DECL_EXPORT
int ritual_get_3QV412NumberLocale22defaultDoublePrecision(
    QV4::NumberLocale *self) {
  return self->defaultDoublePrecision;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::NumberLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_NumberLocale() {
  return new QMetaType(QMetaType::fromType<QV4::NumberLocale>());
}
