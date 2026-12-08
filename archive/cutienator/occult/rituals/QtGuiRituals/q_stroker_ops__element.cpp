//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstroker_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QStrokerOps::Element::isMoveTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStrokerOps7Element8isMoveToEv(
    const QStrokerOps::Element *self) {
  return self->isMoveTo();
}

//  bool QStrokerOps::Element::isLineTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStrokerOps7Element8isLineToEv(
    const QStrokerOps::Element *self) {
  return self->isLineTo();
}

//  bool QStrokerOps::Element::isCurveTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStrokerOps7Element9isCurveToEv(
    const QStrokerOps::Element *self) {
  return self->isCurveTo();
}

//  qfixed2d QStrokerOps::Element::operator qfixed2d()
extern "C" Q_DECL_EXPORT
qfixed2d *ritual_ZN11QStrokerOps7Elementcv8qfixed2dEv(
    QStrokerOps::Element *self) {
  return new qfixed2d(self->operator qfixed2d());
}

//  QStrokerOps::Element::~Element()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStrokerOps7ElementD1Ev(QStrokerOps::Element *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStrokerOps::Element::Element()
extern "C" Q_DECL_EXPORT
QStrokerOps::Element *ritual_ZN11QStrokerOps7ElementC1Ev() {
  return new QStrokerOps::Element();
}

//  QStrokerOps::Element::Element(const QStrokerOps::Element &other)
extern "C" Q_DECL_EXPORT
QStrokerOps::Element *ritual_ZN11QStrokerOps7ElementC1ERKS0_(
    const QStrokerOps::Element *other) {
  return new QStrokerOps::Element(*other);
}

//  reads the data member QPainterPath::ElementType
//      QStrokerOps::Element::type
extern "C" Q_DECL_EXPORT
QPainterPath::ElementType ritual_get_11QStrokerOps7Element4type(
    QStrokerOps::Element *self) {
  return self->type;
}

//  writes the data member QPainterPath::ElementType
//      QStrokerOps::Element::type
extern "C" Q_DECL_EXPORT
void ritual_set_11QStrokerOps7Element4type(
    QStrokerOps::Element *self,
    QPainterPath::ElementType value) {
  self->type = value;
}

//  reads the data member qfixed QStrokerOps::Element::x
extern "C" Q_DECL_EXPORT
qfixed ritual_get_11QStrokerOps7Element1x(QStrokerOps::Element *self) {
  return self->x;
}

//  writes the data member qfixed QStrokerOps::Element::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QStrokerOps7Element1x(
    QStrokerOps::Element *self,
    qfixed value) {
  self->x = value;
}

//  reads the data member qfixed QStrokerOps::Element::y
extern "C" Q_DECL_EXPORT
qfixed ritual_get_11QStrokerOps7Element1y(QStrokerOps::Element *self) {
  return self->y;
}

//  writes the data member qfixed QStrokerOps::Element::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QStrokerOps7Element1y(
    QStrokerOps::Element *self,
    qfixed value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStrokerOps::Element, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStrokerOps_Element() {
  return new QMetaType(QMetaType::fromType<QStrokerOps::Element>());
}
