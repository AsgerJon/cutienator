//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qstringconverter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUtf8BaseTraitsNoAscii::~QUtf8BaseTraitsNoAscii()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QUtf8BaseTraitsNoAsciiD1Ev(QUtf8BaseTraitsNoAscii *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii()
extern "C" Q_DECL_EXPORT
QUtf8BaseTraitsNoAscii *ritual_ZN22QUtf8BaseTraitsNoAsciiC1Ev() {
  return new QUtf8BaseTraitsNoAscii();
}

//  QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii(const
//      QUtf8BaseTraitsNoAscii &other)
extern "C" Q_DECL_EXPORT
QUtf8BaseTraitsNoAscii *ritual_ZN22QUtf8BaseTraitsNoAsciiC1ERKS_(
    const QUtf8BaseTraitsNoAscii *other) {
  return new QUtf8BaseTraitsNoAscii(*other);
}
