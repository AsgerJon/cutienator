//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpainterpath.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>

//  bool QPainterPath::Element::isMoveTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPainterPath7Element8isMoveToEv(
    const QPainterPath::Element *self) {
  return self->isMoveTo();
}

//  bool QPainterPath::Element::isLineTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPainterPath7Element8isLineToEv(
    const QPainterPath::Element *self) {
  return self->isLineTo();
}

//  bool QPainterPath::Element::isCurveTo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPainterPath7Element9isCurveToEv(
    const QPainterPath::Element *self) {
  return self->isCurveTo();
}

//  QPointF QPainterPath::Element::operator QPointF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK12QPainterPath7Elementcv7QPointFEv(
    const QPainterPath::Element *self) {
  return new QPointF(self->operator QPointF());
}

//  bool QPainterPath::Element::operator==(const Element &e) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPainterPath7ElementeqERKS0_(
    const QPainterPath::Element *self,
    const QPainterPath::Element *e) {
  return self->operator==(*e);
}

//  bool QPainterPath::Element::operator!=(const Element &e) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPainterPath7ElementneERKS0_(
    const QPainterPath::Element *self,
    const QPainterPath::Element *e) {
  return self->operator!=(*e);
}

//  QPainterPath::Element::~Element()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPainterPath7ElementD1Ev(QPainterPath::Element *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPainterPath::Element::Element()
extern "C" Q_DECL_EXPORT
QPainterPath::Element *ritual_ZN12QPainterPath7ElementC1Ev() {
  return new QPainterPath::Element();
}

//  QPainterPath::Element::Element(const QPainterPath::Element &other)
extern "C" Q_DECL_EXPORT
QPainterPath::Element *ritual_ZN12QPainterPath7ElementC1ERKS0_(
    const QPainterPath::Element *other) {
  return new QPainterPath::Element(*other);
}

//  reads the data member qreal QPainterPath::Element::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_12QPainterPath7Element1x(QPainterPath::Element *self) {
  return self->x;
}

//  writes the data member qreal QPainterPath::Element::x
extern "C" Q_DECL_EXPORT
void ritual_set_12QPainterPath7Element1x(
    QPainterPath::Element *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QPainterPath::Element::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_12QPainterPath7Element1y(QPainterPath::Element *self) {
  return self->y;
}

//  writes the data member qreal QPainterPath::Element::y
extern "C" Q_DECL_EXPORT
void ritual_set_12QPainterPath7Element1y(
    QPainterPath::Element *self,
    qreal value) {
  self->y = value;
}

//  reads the data member ElementType QPainterPath::Element::type
extern "C" Q_DECL_EXPORT
QPainterPath::ElementType ritual_get_12QPainterPath7Element4type(
    QPainterPath::Element *self) {
  return self->type;
}

//  writes the data member ElementType QPainterPath::Element::type
extern "C" Q_DECL_EXPORT
void ritual_set_12QPainterPath7Element4type(
    QPainterPath::Element *self,
    QPainterPath::ElementType value) {
  self->type = value;
}

//  QList<QPainterPath::Element>::QList()
extern "C" Q_DECL_EXPORT
QList<QPainterPath::Element> *ritual_list_make_QPainterPath__Element() {
  return new QList<QPainterPath::Element>();
}

//  void QList<QPainterPath::Element>::append(const QPainterPath::Element
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPainterPath__Element(
    QList<QPainterPath::Element> *self,
    const QPainterPath::Element *element) {
  self->append(*element);
}

//  qsizetype QList<QPainterPath::Element>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPainterPath__Element(
    const QList<QPainterPath::Element> *self) {
  return self->size();
}

//  const QPainterPath::Element &QList<QPainterPath::Element>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QPainterPath::Element *ritual_list_at_QPainterPath__Element(
    const QList<QPainterPath::Element> *self,
    long long index) {
  return new QPainterPath::Element(self->at(index));
}

//  QList<QPainterPath::Element>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPainterPath__Element(
    QList<QPainterPath::Element> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainterPath::Element, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainterPath_Element() {
  return new QMetaType(QMetaType::fromType<QPainterPath::Element>());
}

//  the QMetaType of QList<QPainterPath::Element>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPainterPath__Element() {
  return new QMetaType(QMetaType::fromType<QList<QPainterPath::Element>>());
}

//  the QMetaSequence of QList<QPainterPath::Element>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPainterPath__Element() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPainterPath::Element>>());
}
