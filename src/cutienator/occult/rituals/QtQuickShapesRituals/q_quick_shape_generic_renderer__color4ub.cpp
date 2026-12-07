//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickShapeGenericRenderer::Color4ub::~Color4ub()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer8Color4ubD1Ev(
    QQuickShapeGenericRenderer::Color4ub *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickShapeGenericRenderer::Color4ub::Color4ub()
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_ZN26QQuickShapeGenericRenderer8Color4ubC1Ev() {
  return new QQuickShapeGenericRenderer::Color4ub();
}

//  QQuickShapeGenericRenderer::Color4ub::Color4ub(const
//      QQuickShapeGenericRenderer::Color4ub &other)
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_ZN26QQuickShapeGenericRenderer8Color4ubC1ERKS0_(
    const QQuickShapeGenericRenderer::Color4ub *other) {
  return new QQuickShapeGenericRenderer::Color4ub(*other);
}

//  reads the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::r
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_26QQuickShapeGenericRenderer8Color4ub1r(
    QQuickShapeGenericRenderer::Color4ub *self) {
  return self->r;
}

//  writes the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::r
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer8Color4ub1r(
    QQuickShapeGenericRenderer::Color4ub *self,
    unsigned char value) {
  self->r = value;
}

//  reads the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::g
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_26QQuickShapeGenericRenderer8Color4ub1g(
    QQuickShapeGenericRenderer::Color4ub *self) {
  return self->g;
}

//  writes the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::g
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer8Color4ub1g(
    QQuickShapeGenericRenderer::Color4ub *self,
    unsigned char value) {
  self->g = value;
}

//  reads the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::b
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_26QQuickShapeGenericRenderer8Color4ub1b(
    QQuickShapeGenericRenderer::Color4ub *self) {
  return self->b;
}

//  writes the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::b
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer8Color4ub1b(
    QQuickShapeGenericRenderer::Color4ub *self,
    unsigned char value) {
  self->b = value;
}

//  reads the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::a
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_26QQuickShapeGenericRenderer8Color4ub1a(
    QQuickShapeGenericRenderer::Color4ub *self) {
  return self->a;
}

//  writes the data member unsigned char
//      QQuickShapeGenericRenderer::Color4ub::a
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer8Color4ub1a(
    QQuickShapeGenericRenderer::Color4ub *self,
    unsigned char value) {
  self->a = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeGenericRenderer::Color4ub, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeGenericRenderer_Color4ub() {
  return new QMetaType(QMetaType::fromType<QQuickShapeGenericRenderer::Color4ub>());
}
