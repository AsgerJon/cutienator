//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qhashfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qhashfunctions.h>

//  result_type QtPrivate::QHashCombineMixer::operator()(result_type result,
//      result_type hash) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK9QtPrivate17QHashCombineMixerclEmm(
    const QtPrivate::QHashCombineMixer *self,
    unsigned long long result,
    unsigned long long hash) {
  return self->operator()(result, hash);
}

//  QtPrivate::QHashCombineMixer::~QHashCombineMixer()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate17QHashCombineMixerD1Ev(
    QtPrivate::QHashCombineMixer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QHashCombineMixer::QHashCombineMixer()
extern "C" Q_DECL_EXPORT
QtPrivate::QHashCombineMixer *ritual_ZN9QtPrivate17QHashCombineMixerC1Ev() {
  return new QtPrivate::QHashCombineMixer();
}

//  QtPrivate::QHashCombineMixer::QHashCombineMixer(const
//      QtPrivate::QHashCombineMixer &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QHashCombineMixer *ritual_ZN9QtPrivate17QHashCombineMixerC1ERKS0_(
    const QtPrivate::QHashCombineMixer *other) {
  return new QtPrivate::QHashCombineMixer(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QHashCombineMixer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QHashCombineMixer() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QHashCombineMixer>());
}
