//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qjsonwriter_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qjsonwriter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QJsonPrivate::Writer::~Writer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QJsonPrivate6WriterD1Ev(QJsonPrivate::Writer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJsonPrivate::Writer::Writer()
extern "C" Q_DECL_EXPORT
QJsonPrivate::Writer *ritual_ZN12QJsonPrivate6WriterC1Ev() {
  return new QJsonPrivate::Writer();
}

//  QJsonPrivate::Writer::Writer(const QJsonPrivate::Writer &other)
extern "C" Q_DECL_EXPORT
QJsonPrivate::Writer *ritual_ZN12QJsonPrivate6WriterC1ERKS0_(
    const QJsonPrivate::Writer *other) {
  return new QJsonPrivate::Writer(*other);
}
