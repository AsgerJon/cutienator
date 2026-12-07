//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandsurface.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtCore/qbytearray.h>

//  QWaylandSurfaceRole::QWaylandSurfaceRole(const QByteArray &n)
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN19QWaylandSurfaceRoleC1ERK10QByteArray(
    const QByteArray *n) {
  return new QWaylandSurfaceRole(*n);
}

//  const QByteArray QWaylandSurfaceRole::name()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN19QWaylandSurfaceRole4nameEv(
    QWaylandSurfaceRole *self) {
  return new QByteArray(self->name());
}

//  QWaylandSurfaceRole::~QWaylandSurfaceRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandSurfaceRoleD1Ev(QWaylandSurfaceRole *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWaylandSurfaceRole::QWaylandSurfaceRole(const QWaylandSurfaceRole
//      &other)
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN19QWaylandSurfaceRoleC1ERKS_(
    const QWaylandSurfaceRole *other) {
  return new QWaylandSurfaceRole(*other);
}

//  reads the data member QByteArray QWaylandSurfaceRole::m_name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QWaylandSurfaceRole6m_name(
    QWaylandSurfaceRole *self) {
  return &self->m_name;
}

//  writes the data member QByteArray QWaylandSurfaceRole::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QWaylandSurfaceRole6m_name(
    QWaylandSurfaceRole *self,
    const QByteArray *value) {
  self->m_name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWaylandSurfaceRole, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandSurfaceRole() {
  return new QMetaType(QMetaType::fromType<QWaylandSurfaceRole>());
}
