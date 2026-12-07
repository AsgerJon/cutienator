//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGClipPlane::BoxEdge::~BoxEdge()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGClipPlane7BoxEdgeD1Ev(QSSGClipPlane::BoxEdge *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGClipPlane::BoxEdge::BoxEdge()
extern "C" Q_DECL_EXPORT
QSSGClipPlane::BoxEdge *ritual_ZN13QSSGClipPlane7BoxEdgeC1Ev() {
  return new QSSGClipPlane::BoxEdge();
}

//  QSSGClipPlane::BoxEdge::BoxEdge(const QSSGClipPlane::BoxEdge &other)
extern "C" Q_DECL_EXPORT
QSSGClipPlane::BoxEdge *ritual_ZN13QSSGClipPlane7BoxEdgeC1ERKS0_(
    const QSSGClipPlane::BoxEdge *other) {
  return new QSSGClipPlane::BoxEdge(*other);
}

//  reads the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::lowerEdge
extern "C" Q_DECL_EXPORT
QSSGClipPlane::BoxEdgeFlag ritual_get_13QSSGClipPlane7BoxEdge9lowerEdge(
    QSSGClipPlane::BoxEdge *self) {
  return self->lowerEdge;
}

//  writes the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::lowerEdge
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGClipPlane7BoxEdge9lowerEdge(
    QSSGClipPlane::BoxEdge *self,
    QSSGClipPlane::BoxEdgeFlag value) {
  self->lowerEdge = value;
}

//  reads the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::upperEdge
extern "C" Q_DECL_EXPORT
QSSGClipPlane::BoxEdgeFlag ritual_get_13QSSGClipPlane7BoxEdge9upperEdge(
    QSSGClipPlane::BoxEdge *self) {
  return self->upperEdge;
}

//  writes the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::upperEdge
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGClipPlane7BoxEdge9upperEdge(
    QSSGClipPlane::BoxEdge *self,
    QSSGClipPlane::BoxEdgeFlag value) {
  self->upperEdge = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGClipPlane::BoxEdge, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGClipPlane_BoxEdge() {
  return new QMetaType(QMetaType::fromType<QSSGClipPlane::BoxEdge>());
}
