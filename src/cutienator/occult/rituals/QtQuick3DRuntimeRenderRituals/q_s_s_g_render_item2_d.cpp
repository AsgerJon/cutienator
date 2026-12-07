//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderitem2d_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderitem2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderItem2D::QSSGRenderItem2D()
extern "C" Q_DECL_EXPORT
QSSGRenderItem2D *ritual_ZN16QSSGRenderItem2DC1Ev() {
  return new QSSGRenderItem2D();
}

//  QSSGRenderItem2D::~QSSGRenderItem2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderItem2DD1Ev(QSSGRenderItem2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSGRootNode * QSSGRenderItem2D::m_rootNode
extern "C" Q_DECL_EXPORT
QSGRootNode *ritual_get_16QSSGRenderItem2D10m_rootNode(
    QSSGRenderItem2D *self) {
  return self->m_rootNode;
}

//  writes the data member QSGRootNode * QSSGRenderItem2D::m_rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderItem2D10m_rootNode(
    QSSGRenderItem2D *self,
    QSGRootNode *value) {
  self->m_rootNode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject>
//      QSSGRenderItem2D::m_frontEndObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_16QSSGRenderItem2D16m_frontEndObject(
    QSSGRenderItem2D *self) {
  return (self->m_frontEndObject).data();
}

//  writes the data member QPointer<QObject>
//      QSSGRenderItem2D::m_frontEndObject
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderItem2D16m_frontEndObject(
    QSSGRenderItem2D *self,
    QObject *value) {
  self->m_frontEndObject = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderItem2D, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderItem2D() {
  return new QMetaType(QMetaType::fromType<QSSGRenderItem2D>());
}
