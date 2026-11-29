//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  int QV4::CompiledData::String::calculateSize(const QString &str)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData6String13calculateSizeERK7QString(
    const QString *str) {
  return QV4::CompiledData::String::calculateSize(*str);
}

//  QV4::CompiledData::String::~String()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData6StringD1Ev(
    QV4::CompiledData::String *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::String::String()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::String *ritual_ZN3QV412CompiledData6StringC1Ev() {
  return new QV4::CompiledData::String();
}

//  QV4::CompiledData::String::String(const QV4::CompiledData::String &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::String *ritual_ZN3QV412CompiledData6StringC1ERKS1_(
    const QV4::CompiledData::String *other) {
  return new QV4::CompiledData::String(*other);
}
