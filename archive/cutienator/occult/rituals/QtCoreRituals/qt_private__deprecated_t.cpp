//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtdeprecationmarkers.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if defined(__cplusplus)
#include <QtCore/qtdeprecationmarkers.h>

//  QtPrivate::Deprecated_t::Deprecated_t()
extern "C" Q_DECL_EXPORT
QtPrivate::Deprecated_t *ritual_ZN9QtPrivate12Deprecated_tC1Ev() {
  return new QtPrivate::Deprecated_t();
}

//  QtPrivate::Deprecated_t::~Deprecated_t()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate12Deprecated_tD1Ev(QtPrivate::Deprecated_t *self) {
  delete self;
}

#endif  // defined(__cplusplus)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(__cplusplus)

//  QtPrivate::Deprecated_t::Deprecated_t(const QtPrivate::Deprecated_t
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::Deprecated_t *ritual_ZN9QtPrivate12Deprecated_tC1ERKS0_(
    const QtPrivate::Deprecated_t *other) {
  return new QtPrivate::Deprecated_t(*other);
}

#endif  // defined(__cplusplus)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(__cplusplus)

//  the QMetaType of QtPrivate::Deprecated_t, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_Deprecated_t() {
  return new QMetaType(QMetaType::fromType<QtPrivate::Deprecated_t>());
}

#endif  // defined(__cplusplus)
