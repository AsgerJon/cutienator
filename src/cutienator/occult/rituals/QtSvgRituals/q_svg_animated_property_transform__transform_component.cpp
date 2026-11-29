//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgAnimatedPropertyTransform::TransformComponent::~TransformComponent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponentD1Ev(
    QSvgAnimatedPropertyTransform::TransformComponent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSvgAnimatedPropertyTransform::TransformComponent::TransformComponent()
extern "C" Q_DECL_EXPORT
QSvgAnimatedPropertyTransform::TransformComponent *ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponentC1Ev() {
  return new QSvgAnimatedPropertyTransform::TransformComponent();
}

//  QSvgAnimatedPropertyTransform::TransformComponent::TransformComponent(con
//      st QSvgAnimatedPropertyTransform::TransformComponent &other)
extern "C" Q_DECL_EXPORT
QSvgAnimatedPropertyTransform::TransformComponent *ritual_ZN29QSvgAnimatedPropertyTransform18TransformComponentC1ERKS0_(
    const QSvgAnimatedPropertyTransform::TransformComponent *other) {
  return new QSvgAnimatedPropertyTransform::TransformComponent(*other);
}

//  reads the data member Type
//      QSvgAnimatedPropertyTransform::TransformComponent::type
extern "C" Q_DECL_EXPORT
QSvgAnimatedPropertyTransform::TransformComponent::Type ritual_get_29QSvgAnimatedPropertyTransform18TransformComponent4type(
    QSvgAnimatedPropertyTransform::TransformComponent *self) {
  return self->type;
}

//  writes the data member Type
//      QSvgAnimatedPropertyTransform::TransformComponent::type
extern "C" Q_DECL_EXPORT
void ritual_set_29QSvgAnimatedPropertyTransform18TransformComponent4type(
    QSvgAnimatedPropertyTransform::TransformComponent *self,
    QSvgAnimatedPropertyTransform::TransformComponent::Type value) {
  self->type = value;
}

//  QList<QSvgAnimatedPropertyTransform::TransformComponent>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgAnimatedPropertyTransform::TransformComponent> *ritual_list_make_QSvgAnimatedPropertyTransform__TransformComponent() {
  return new QList<QSvgAnimatedPropertyTransform::TransformComponent>();
}

//  void
//      QList<QSvgAnimatedPropertyTransform::TransformComponent>::append(cons
//      t QSvgAnimatedPropertyTransform::TransformComponent &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgAnimatedPropertyTransform__TransformComponent(
    QList<QSvgAnimatedPropertyTransform::TransformComponent> *self,
    const QSvgAnimatedPropertyTransform::TransformComponent *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QSvgAnimatedPropertyTransform::TransformComponent>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgAnimatedPropertyTransform__TransformComponent(
    const QList<QSvgAnimatedPropertyTransform::TransformComponent> *self) {
  return self->size();
}

//  const QSvgAnimatedPropertyTransform::TransformComponent
//      &QList<QSvgAnimatedPropertyTransform::TransformComponent>::at(qsizety
//      pe i) const
extern "C" Q_DECL_EXPORT
QSvgAnimatedPropertyTransform::TransformComponent *ritual_list_at_QSvgAnimatedPropertyTransform__TransformComponent(
    const QList<QSvgAnimatedPropertyTransform::TransformComponent> *self,
    long long index) {
  return new QSvgAnimatedPropertyTransform::TransformComponent(self->at(index));
}

//  QList<QSvgAnimatedPropertyTransform::TransformComponent>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgAnimatedPropertyTransform__TransformComponent(
    QList<QSvgAnimatedPropertyTransform::TransformComponent> *self) {
  delete self;
}
