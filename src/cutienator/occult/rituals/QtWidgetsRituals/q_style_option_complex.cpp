//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionComplex::QStyleOptionComplex(int version, int type)
extern "C" Q_DECL_EXPORT
QStyleOptionComplex *ritual_ZN19QStyleOptionComplexC1Eii(
    int version,
    int type) {
  return new QStyleOptionComplex(version, type);
}

//  QStyleOptionComplex::QStyleOptionComplex(const QStyleOptionComplex
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionComplex *ritual_ZN19QStyleOptionComplexC1ERKS_(
    const QStyleOptionComplex *other) {
  return new QStyleOptionComplex(*other);
}

//  QStyleOptionComplex &QStyleOptionComplex::operator=(const
//      QStyleOptionComplex &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionComplex *ritual_ZN19QStyleOptionComplexaSERKS_(
    QStyleOptionComplex *self,
    const QStyleOptionComplex *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionComplex::~QStyleOptionComplex()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStyleOptionComplexD1Ev(QStyleOptionComplex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStyle::SubControls
//      QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionComplex11subControls(
    QStyleOptionComplex *self) {
  return static_cast<int>(self->subControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionComplex11subControls(
    QStyleOptionComplex *self,
    int value) {
  self->subControls = QFlags<QStyle::SubControl>::fromInt(value);
}

//  reads the data member QStyle::SubControls
//      QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionComplex17activeSubControls(
    QStyleOptionComplex *self) {
  return static_cast<int>(self->activeSubControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionComplex17activeSubControls(
    QStyleOptionComplex *self,
    int value) {
  self->activeSubControls = QFlags<QStyle::SubControl>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionComplex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionComplex() {
  return new QMetaType(QMetaType::fromType<QStyleOptionComplex>());
}
