//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBinaryJsonPrivate::Latin1String::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate12Latin1String4DataD1Ev(
    QBinaryJsonPrivate::Latin1String::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Latin1String::Data::Data()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Latin1String::Data *ritual_ZN18QBinaryJsonPrivate12Latin1String4DataC1Ev() {
  return new QBinaryJsonPrivate::Latin1String::Data();
}

//  QBinaryJsonPrivate::Latin1String::Data::Data(const
//      QBinaryJsonPrivate::Latin1String::Data &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Latin1String::Data *ritual_ZN18QBinaryJsonPrivate12Latin1String4DataC1ERKS1_(
    const QBinaryJsonPrivate::Latin1String::Data *other) {
  return new QBinaryJsonPrivate::Latin1String::Data(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Latin1String::Data, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Latin1String_Data() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Latin1String::Data>());
}
