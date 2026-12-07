//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  bool
//      QV4::Compiler::Codegen::VolatileMemoryLocations::isVolatile(QStringVi
//      ew name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations10isVolatileE11QStringView(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self,
    const QString *name) {
  return self->isVolatile(QStringView(*name));
}

//  void QV4::Compiler::Codegen::VolatileMemoryLocations::add(QStringView
//      name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations3addE11QStringView(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self,
    const QString *name) {
  self->add(QStringView(*name));
}

//  void QV4::Compiler::Codegen::VolatileMemoryLocations::setAllVolatile()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations14setAllVolatileEv(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self) {
  self->setAllVolatile();
}

//  QV4::Compiler::Codegen::VolatileMemoryLocations::~VolatileMemoryLocations
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsD1Ev(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::Compiler::Codegen::VolatileMemoryLocations::VolatileMemoryLocations(
//      )
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::VolatileMemoryLocations *ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsC1Ev() {
  return new QV4::Compiler::Codegen::VolatileMemoryLocations();
}

//  QV4::Compiler::Codegen::VolatileMemoryLocations::VolatileMemoryLocations(
//      const QV4::Compiler::Codegen::VolatileMemoryLocations &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::VolatileMemoryLocations *ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsC1ERKS2_(
    const QV4::Compiler::Codegen::VolatileMemoryLocations *other) {
  return new QV4::Compiler::Codegen::VolatileMemoryLocations(*other);
}

//  reads the data member bool
//      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen23VolatileMemoryLocations11allVolatile(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self) {
  return self->allVolatile;
}

//  writes the data member bool
//      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen23VolatileMemoryLocations11allVolatile(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self,
    bool value) {
  self->allVolatile = value;
}

//  reads the data member QList<QStringView>
//      QV4::Compiler::Codegen::VolatileMemoryLocations::specificLocations
extern "C" Q_DECL_EXPORT
QList<QStringView> *ritual_get_3QV48Compiler7Codegen23VolatileMemoryLocations17specificLocations(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self) {
  return &self->specificLocations;
}

//  writes the data member QList<QStringView>
//      QV4::Compiler::Codegen::VolatileMemoryLocations::specificLocations
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen23VolatileMemoryLocations17specificLocations(
    QV4::Compiler::Codegen::VolatileMemoryLocations *self,
    const QList<QStringView> *value) {
  self->specificLocations = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::VolatileMemoryLocations, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_VolatileMemoryLocations() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::VolatileMemoryLocations>());
}
