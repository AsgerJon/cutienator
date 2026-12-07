//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcompare_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qflags.h>

//  QtPrivate::CompareAgainstLiteralZero::~CompareAgainstLiteralZero()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate25CompareAgainstLiteralZeroD1Ev(
    QtPrivate::CompareAgainstLiteralZero *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::CompareAgainstLiteralZero::CompareAgainstLiteralZero(const
//      QtPrivate::CompareAgainstLiteralZero &other)
extern "C" Q_DECL_EXPORT
QtPrivate::CompareAgainstLiteralZero *ritual_ZN9QtPrivate25CompareAgainstLiteralZeroC1ERKS0_(
    const QtPrivate::CompareAgainstLiteralZero *other) {
  return new QtPrivate::CompareAgainstLiteralZero(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::CompareAgainstLiteralZero, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_CompareAgainstLiteralZero() {
  return new QMetaType(QMetaType::fromType<QtPrivate::CompareAgainstLiteralZero>());
}
