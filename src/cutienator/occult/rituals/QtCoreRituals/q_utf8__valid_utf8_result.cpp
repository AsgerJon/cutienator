//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qstringconverter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUtf8::ValidUtf8Result::~ValidUtf8Result()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QUtf815ValidUtf8ResultD1Ev(QUtf8::ValidUtf8Result *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUtf8::ValidUtf8Result::ValidUtf8Result()
extern "C" Q_DECL_EXPORT
QUtf8::ValidUtf8Result *ritual_ZN5QUtf815ValidUtf8ResultC1Ev() {
  return new QUtf8::ValidUtf8Result();
}

//  QUtf8::ValidUtf8Result::ValidUtf8Result(const QUtf8::ValidUtf8Result
//      &other)
extern "C" Q_DECL_EXPORT
QUtf8::ValidUtf8Result *ritual_ZN5QUtf815ValidUtf8ResultC1ERKS0_(
    const QUtf8::ValidUtf8Result *other) {
  return new QUtf8::ValidUtf8Result(*other);
}

//  reads the data member bool QUtf8::ValidUtf8Result::isValidUtf8
extern "C" Q_DECL_EXPORT
bool ritual_get_5QUtf815ValidUtf8Result11isValidUtf8(
    QUtf8::ValidUtf8Result *self) {
  return self->isValidUtf8;
}

//  writes the data member bool QUtf8::ValidUtf8Result::isValidUtf8
extern "C" Q_DECL_EXPORT
void ritual_set_5QUtf815ValidUtf8Result11isValidUtf8(
    QUtf8::ValidUtf8Result *self,
    bool value) {
  self->isValidUtf8 = value;
}

//  reads the data member bool QUtf8::ValidUtf8Result::isValidAscii
extern "C" Q_DECL_EXPORT
bool ritual_get_5QUtf815ValidUtf8Result12isValidAscii(
    QUtf8::ValidUtf8Result *self) {
  return self->isValidAscii;
}

//  writes the data member bool QUtf8::ValidUtf8Result::isValidAscii
extern "C" Q_DECL_EXPORT
void ritual_set_5QUtf815ValidUtf8Result12isValidAscii(
    QUtf8::ValidUtf8Result *self,
    bool value) {
  self->isValidAscii = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUtf8::ValidUtf8Result, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUtf8_ValidUtf8Result() {
  return new QMetaType(QMetaType::fromType<QUtf8::ValidUtf8Result>());
}
