//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilationunitmapper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilationunitmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompilationUnitMapper::~CompilationUnitMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV421CompilationUnitMapperD1Ev(
    QV4::CompilationUnitMapper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompilationUnitMapper::CompilationUnitMapper()
extern "C" Q_DECL_EXPORT
QV4::CompilationUnitMapper *ritual_ZN3QV421CompilationUnitMapperC1Ev() {
  return new QV4::CompilationUnitMapper();
}

//  QV4::CompilationUnitMapper::CompilationUnitMapper(const
//      QV4::CompilationUnitMapper &other)
extern "C" Q_DECL_EXPORT
QV4::CompilationUnitMapper *ritual_ZN3QV421CompilationUnitMapperC1ERKS0_(
    const QV4::CompilationUnitMapper *other) {
  return new QV4::CompilationUnitMapper(*other);
}

#if defined(Q_OS_UNIX)
//  reads the data member size_t QV4::CompilationUnitMapper::length
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV421CompilationUnitMapper6length(
    QV4::CompilationUnitMapper *self) {
  return self->length;
}
#endif  // defined(Q_OS_UNIX)

#if defined(Q_OS_UNIX)
//  writes the data member size_t QV4::CompilationUnitMapper::length
extern "C" Q_DECL_EXPORT
void ritual_set_3QV421CompilationUnitMapper6length(
    QV4::CompilationUnitMapper *self,
    size_t value) {
  self->length = value;
}
#endif  // defined(Q_OS_UNIX)

//  reads the data member void * QV4::CompilationUnitMapper::dataPtr
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV421CompilationUnitMapper7dataPtr(
    QV4::CompilationUnitMapper *self) {
  return self->dataPtr;
}

//  writes the data member void * QV4::CompilationUnitMapper::dataPtr
extern "C" Q_DECL_EXPORT
void ritual_set_3QV421CompilationUnitMapper7dataPtr(
    QV4::CompilationUnitMapper *self,
    void *value) {
  self->dataPtr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompilationUnitMapper, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompilationUnitMapper() {
  return new QMetaType(QMetaType::fromType<QV4::CompilationUnitMapper>());
}
