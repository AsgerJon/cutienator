//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qv4vtable_p.h, Qt 6.12.0, from Qt's source.
//  Kept as it is when the generator runs again.
//  Nothing is written: 'QV4::VTableBase' holds only protected static
//  constexpr data and two friend templates: Qt declares no function of it
//  that is not a template, and Qt does not export it.
//  The compiler refused the generated file because Qt's header does not
//  stand alone ('ReturnedValue' is declared by qv4staticvalue_p.h, which
//  qv4object_p.h brings in before it); the header is included so.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4vtable_p.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QV4::VTableBase::VTableBase()
extern "C" Q_DECL_EXPORT
QV4::VTableBase *ritual_ZN3QV410VTableBaseC1Ev() {
  return new QV4::VTableBase();
}

//  QV4::VTableBase::VTableBase(const QV4::VTableBase &other)
extern "C" Q_DECL_EXPORT
QV4::VTableBase *ritual_ZN3QV410VTableBaseC1ERKS0_(
    const QV4::VTableBase *other) {
  return new QV4::VTableBase(*other);
}

//  QV4::VTableBase::~VTableBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410VTableBaseD1Ev(QV4::VTableBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::VTableBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_VTableBase() {
  return new QMetaType(QMetaType::fromType<QV4::VTableBase>());
}
