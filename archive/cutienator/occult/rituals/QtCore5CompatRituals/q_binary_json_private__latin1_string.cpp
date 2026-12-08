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
#include <QtCore/qlatin1stringview.h>

//  QBinaryJsonPrivate::Latin1String::Latin1String(const char *data)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Latin1String *ritual_ZN18QBinaryJsonPrivate12Latin1StringC1EPKc(
    const char *data) {
  return new QBinaryJsonPrivate::Latin1String(data);
}

//  uint QBinaryJsonPrivate::Latin1String::byteSize() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QBinaryJsonPrivate12Latin1String8byteSizeEv(
    const QBinaryJsonPrivate::Latin1String *self) {
  return self->byteSize();
}

//  bool QBinaryJsonPrivate::Latin1String::isValid(uint maxSize) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate12Latin1String7isValidEj(
    const QBinaryJsonPrivate::Latin1String *self,
    uint maxSize) {
  return self->isValid(maxSize);
}

//  void QBinaryJsonPrivate::Latin1String::copy(char *dest, QStringView src)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate12Latin1String4copyEPc11QStringView(
    char *dest,
    const QString *src) {
  QBinaryJsonPrivate::Latin1String::copy(dest, QStringView(*src));
}

//  QLatin1String QBinaryJsonPrivate::Latin1String::toQLatin1String() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK18QBinaryJsonPrivate12Latin1String15toQLatin1StringEv(
    const QBinaryJsonPrivate::Latin1String *self) {
  return new QLatin1String(self->toQLatin1String());
}

//  QString QBinaryJsonPrivate::Latin1String::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QBinaryJsonPrivate12Latin1String8toStringEv(
    const QBinaryJsonPrivate::Latin1String *self) {
  return new QString(self->toString());
}

//  QBinaryJsonPrivate::Latin1String::~Latin1String()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate12Latin1StringD1Ev(
    QBinaryJsonPrivate::Latin1String *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Latin1String::Latin1String(const
//      QBinaryJsonPrivate::Latin1String &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Latin1String *ritual_ZN18QBinaryJsonPrivate12Latin1StringC1ERKS0_(
    const QBinaryJsonPrivate::Latin1String *other) {
  return new QBinaryJsonPrivate::Latin1String(*other);
}

//  reads the data member const Data * QBinaryJsonPrivate::Latin1String::d
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Latin1String::Data *ritual_get_18QBinaryJsonPrivate12Latin1String1d(
    QBinaryJsonPrivate::Latin1String *self) {
  return self->d;
}

//  writes the data member const Data * QBinaryJsonPrivate::Latin1String::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate12Latin1String1d(
    QBinaryJsonPrivate::Latin1String *self,
    const QBinaryJsonPrivate::Latin1String::Data *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Latin1String, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Latin1String() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Latin1String>());
}
