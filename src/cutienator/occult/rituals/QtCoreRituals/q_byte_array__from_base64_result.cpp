//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearray.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbytearray.h>

//  void QByteArray::FromBase64Result::swap(QByteArray::FromBase64Result
//      &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray16FromBase64Result4swapERS0_(
    QByteArray::FromBase64Result *self,
    QByteArray::FromBase64Result *other) {
  self->swap(*other);
}

//  bool QByteArray::FromBase64Result::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray16FromBase64ResultcvbEv(
    const QByteArray::FromBase64Result *self) {
  return self->operator bool();
}

//  QByteArray &QByteArray::FromBase64Result::operator*()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNR10QByteArray16FromBase64ResultdeEv(
    QByteArray::FromBase64Result *self) {
  return &(self->operator*());
}

//  const QByteArray &QByteArray::FromBase64Result::operator*() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray16FromBase64ResultdeEv(
    const QByteArray::FromBase64Result *self) {
  return new QByteArray(self->operator*());
}

//  bool operator==(const QByteArray::FromBase64Result &lhs, const
//      QByteArray::FromBase64Result &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN10QByteArray16FromBase64ResultES2_(
    const QByteArray::FromBase64Result *lhs,
    const QByteArray::FromBase64Result *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QByteArray::FromBase64Result &lhs, const
//      QByteArray::FromBase64Result &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN10QByteArray16FromBase64ResultES2_(
    const QByteArray::FromBase64Result *lhs,
    const QByteArray::FromBase64Result *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QByteArray::FromBase64Result::~FromBase64Result()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray16FromBase64ResultD1Ev(
    QByteArray::FromBase64Result *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QByteArray::FromBase64Result::FromBase64Result()
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_ZN10QByteArray16FromBase64ResultC1Ev() {
  return new QByteArray::FromBase64Result();
}

//  QByteArray::FromBase64Result::FromBase64Result(const
//      QByteArray::FromBase64Result &other)
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_ZN10QByteArray16FromBase64ResultC1ERKS0_(
    const QByteArray::FromBase64Result *other) {
  return new QByteArray::FromBase64Result(*other);
}

//  reads the data member QByteArray QByteArray::FromBase64Result::decoded
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10QByteArray16FromBase64Result7decoded(
    QByteArray::FromBase64Result *self) {
  return &self->decoded;
}

//  writes the data member QByteArray QByteArray::FromBase64Result::decoded
extern "C" Q_DECL_EXPORT
void ritual_set_10QByteArray16FromBase64Result7decoded(
    QByteArray::FromBase64Result *self,
    const QByteArray *value) {
  self->decoded = *value;
}

//  reads the data member QByteArray::Base64DecodingStatus
//      QByteArray::FromBase64Result::decodingStatus
extern "C" Q_DECL_EXPORT
QByteArray::Base64DecodingStatus ritual_get_10QByteArray16FromBase64Result14decodingStatus(
    QByteArray::FromBase64Result *self) {
  return self->decodingStatus;
}

//  writes the data member QByteArray::Base64DecodingStatus
//      QByteArray::FromBase64Result::decodingStatus
extern "C" Q_DECL_EXPORT
void ritual_set_10QByteArray16FromBase64Result14decodingStatus(
    QByteArray::FromBase64Result *self,
    QByteArray::Base64DecodingStatus value) {
  self->decodingStatus = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QByteArray::FromBase64Result, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QByteArray_FromBase64Result() {
  return new QMetaType(QMetaType::fromType<QByteArray::FromBase64Result>());
}
