//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  QBinaryJsonPrivate::String::String(const char *data)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::String *ritual_ZN18QBinaryJsonPrivate6StringC1EPKc(
    const char *data) {
  return new QBinaryJsonPrivate::String(data);
}

//  uint QBinaryJsonPrivate::String::byteSize() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QBinaryJsonPrivate6String8byteSizeEv(
    const QBinaryJsonPrivate::String *self) {
  return self->byteSize();
}

//  bool QBinaryJsonPrivate::String::isValid(uint maxSize) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate6String7isValidEj(
    const QBinaryJsonPrivate::String *self,
    uint maxSize) {
  return self->isValid(maxSize);
}

//  void QBinaryJsonPrivate::String::copy(char *dest, QStringView str)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate6String4copyEPc11QStringView(
    char *dest,
    const QString *str) {
  QBinaryJsonPrivate::String::copy(dest, QStringView(*str));
}

//  void QBinaryJsonPrivate::String::fillTrailingZeros(Data *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate6String17fillTrailingZerosEPNS0_4DataE(
    QBinaryJsonPrivate::String::Data *data) {
  QBinaryJsonPrivate::String::fillTrailingZeros(data);
}

//  bool QBinaryJsonPrivate::String::operator==(QStringView str) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate6StringeqE11QStringView(
    const QBinaryJsonPrivate::String *self,
    const QString *str) {
  return self->operator==(QStringView(*str));
}

//  bool QBinaryJsonPrivate::String::operator==(const String &str) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate6StringeqERKS0_(
    const QBinaryJsonPrivate::String *self,
    const QBinaryJsonPrivate::String *str) {
  return self->operator==(*str);
}

//  QString QBinaryJsonPrivate::String::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QBinaryJsonPrivate6String8toStringEv(
    const QBinaryJsonPrivate::String *self) {
  return new QString(self->toString());
}

//  QBinaryJsonPrivate::String::~String()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate6StringD1Ev(
    QBinaryJsonPrivate::String *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::String::String(const QBinaryJsonPrivate::String
//      &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::String *ritual_ZN18QBinaryJsonPrivate6StringC1ERKS0_(
    const QBinaryJsonPrivate::String *other) {
  return new QBinaryJsonPrivate::String(*other);
}

//  reads the data member const Data * QBinaryJsonPrivate::String::d
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::String::Data *ritual_get_18QBinaryJsonPrivate6String1d(
    QBinaryJsonPrivate::String *self) {
  return self->d;
}

//  writes the data member const Data * QBinaryJsonPrivate::String::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate6String1d(
    QBinaryJsonPrivate::String *self,
    const QBinaryJsonPrivate::String::Data *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::String, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_String() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::String>());
}
