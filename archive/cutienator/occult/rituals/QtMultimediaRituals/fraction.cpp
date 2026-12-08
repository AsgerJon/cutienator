//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimediautils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Fraction::~Fraction()
extern "C" Q_DECL_EXPORT
void ritual_ZN8FractionD1Ev(Fraction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Fraction::Fraction()
extern "C" Q_DECL_EXPORT
Fraction *ritual_ZN8FractionC1Ev() {
  return new Fraction();
}

//  Fraction::Fraction(const Fraction &other)
extern "C" Q_DECL_EXPORT
Fraction *ritual_ZN8FractionC1ERKS_(const Fraction *other) {
  return new Fraction(*other);
}

//  reads the data member int Fraction::numerator
extern "C" Q_DECL_EXPORT
int ritual_get_8Fraction9numerator(Fraction *self) {
  return self->numerator;
}

//  writes the data member int Fraction::numerator
extern "C" Q_DECL_EXPORT
void ritual_set_8Fraction9numerator(Fraction *self, int value) {
  self->numerator = value;
}

//  reads the data member int Fraction::denominator
extern "C" Q_DECL_EXPORT
int ritual_get_8Fraction11denominator(Fraction *self) {
  return self->denominator;
}

//  writes the data member int Fraction::denominator
extern "C" Q_DECL_EXPORT
void ritual_set_8Fraction11denominator(Fraction *self, int value) {
  self->denominator = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Fraction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Fraction() {
  return new QMetaType(QMetaType::fromType<Fraction>());
}
